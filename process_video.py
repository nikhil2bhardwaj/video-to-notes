#!/usr/bin/env python3
"""YouTube-to-Notes pipeline for GitHub Actions.

Two-stage workflow:
1. Downloads the 1080p MP4 video and English SRT subtitles, deduplicates rolling
   auto-captions, and sends the timestamped transcript to the LLM first to
   synthesize textbook-quality study notes with [SCREENSHOT: HH:MM:SS] markers.
2. Extracts PNG frames (+1.5s offset) only for the timestamps selected in the
   notes, deduplicates near-identical frames via center-crop perceptual hashing,
   replaces markers with Markdown image links, deletes the temporary video, and
   builds styled HTML pages + index.html.
"""

from __future__ import annotations

import html
import os
import re
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

import imagehash
from openai import OpenAI
from PIL import Image

FRAME_OFFSET_SECONDS = 1.5
PHASH_THRESHOLD = 8
DEFAULT_LLM_BASE_URL = os.getenv("LLM_BASE_URL")
DEFAULT_LLM_MODEL = os.getenv("LLM_BASE_MODEL")

SCREENSHOT_MARKER_RE = re.compile(
    r"\[SCREENSHOT:\s*(\d{1,2}:\d{2}(?::\d{2})?)\]",
    re.IGNORECASE,
)


@dataclass
class CaptionEntry:
    start_seconds: float
    timestamp_label: str
    text: str


def slugify(text: str) -> str:
    """Convert a video title into a filesystem-safe slug."""
    slug = text.lower().strip()
    slug = re.sub(r"[^a-z0-9]+", "-", slug)
    slug = re.sub(r"-{2,}", "-", slug).strip("-")
    return slug or "youtube-video"


def format_timestamp(seconds: float) -> str:
    """Format seconds as HH:MM:SS or MM:SS."""
    total = max(0, int(seconds))
    hrs, rem = divmod(total, 3600)
    mins, secs = divmod(rem, 60)
    if hrs > 0:
        return f"{hrs:02d}:{mins:02d}:{secs:02d}"
    return f"{mins:02d}:{secs:02d}"


def format_filename_ts(seconds: float) -> str:
    """Format seconds as HH-MM-SS for filenames."""
    total = max(0, int(seconds))
    hrs, rem = divmod(total, 3600)
    mins, secs = divmod(rem, 60)
    return f"{hrs:02d}-{mins:02d}-{secs:02d}"


def parse_srt_timestamp(ts: str) -> float:
    """Parse an SRT timestamp (HH:MM:SS,mmm) into seconds."""
    match = re.match(r"(\d+):(\d{2}):(\d{2})[,.](\d{3})", ts.strip())
    if not match:
        return 0.0
    hours, mins, secs, millis = map(int, match.groups())
    return hours * 3600 + mins * 60 + secs + millis / 1000.0


def parse_marker_timestamp(ts: str) -> float:
    """Parse MM:SS or HH:MM:SS from a [SCREENSHOT: ...] marker into seconds."""
    parts = [int(p) for p in ts.strip().split(":")]
    if len(parts) == 2:
        mins, secs = parts
        return float(mins * 60 + secs)
    if len(parts) == 3:
        hours, mins, secs = parts
        return float(hours * 3600 + mins * 60 + secs)
    return 0.0


def run_cmd(cmd: list[str], capture: bool = False) -> subprocess.CompletedProcess[str]:
    """Run a subprocess command and print stdout/stderr on failure."""
    try:
        return subprocess.run(
            cmd,
            check=True,
            text=True,
            capture_output=capture,
        )
    except subprocess.CalledProcessError as e:
        if e.stdout:
            print("STDOUT:\n", e.stdout)
        if e.stderr:
            print("STDERR:\n", e.stderr)
        raise


def get_video_title(youtube_url: str, cookies_file: Path | None) -> str:
    """Fetch the video title using yt-dlp without downloading the video."""
    cmd = [
        "yt-dlp",
        "--no-playlist",
        "--skip-download",
        "--remote-components",
        "ejs:github",
        "--get-title",
    ]
    if cookies_file:
        cmd.extend(["--cookies", str(cookies_file)])
    cmd.append(youtube_url)
    result = run_cmd(cmd, capture=True)
    title = result.stdout.strip().splitlines()[0] if result.stdout.strip() else ""
    return title or "YouTube Video"


def download_video_and_subs(
    youtube_url: str,
    temp_dir: Path,
    cookies_file: Path | None,
) -> tuple[Path, Path | None]:
    """Download 1080p MP4 video and English SRT subtitles into temp_dir."""
    output_template = str(temp_dir / "video.%(ext)s")
    cmd = [
        "yt-dlp",
        "--no-playlist",
        "--remote-components",
        "ejs:github",
        "-f",
        "bestvideo[height<=1080][ext=mp4]/bestvideo[height<=1080]/best[height<=1080][ext=mp4]/best[height<=1080]",
        "--sleep-requests",
        "1.5",
        "--sleep-subtitles",
        "5",
        "--write-subs",
        "--write-auto-subs",
        "--sub-langs",
        "en",
        "--convert-subs",
        "srt",
        "-o",
        output_template,
    ]
    if cookies_file:
        cmd.extend(["--cookies", str(cookies_file)])
    cmd.append(youtube_url)

    run_cmd(cmd)

    mp4_files = list(temp_dir.glob("video*.mp4"))
    if not mp4_files:
        video_candidates = [
            p for p in temp_dir.iterdir()
            if p.suffix.lower() in {".mp4", ".mkv", ".webm"}
        ]
        if not video_candidates:
            raise FileNotFoundError("yt-dlp did not produce a video file.")
        video_path = video_candidates[0]
    else:
        video_path = mp4_files[0]

    srt_files = sorted(temp_dir.glob("*.srt"))
    srt_path = srt_files[0] if srt_files else None
    return video_path, srt_path


def parse_and_dedupe_srt(srt_path: Path) -> list[CaptionEntry]:
    """Parse an SRT file and deduplicate rolling YouTube auto-caption lines."""
    raw = srt_path.read_text(encoding="utf-8", errors="replace")
    blocks = re.split(r"\r?\n\r?\n+", raw.strip())

    entries: list[CaptionEntry] = []
    recent_lines: list[str] = []

    for block in blocks:
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        if len(lines) < 2:
            continue

        ts_idx = 1 if "-->" in lines[1] else 0
        if "-->" not in lines[ts_idx]:
            continue

        start_str = lines[ts_idx].split("-->")[0].strip()
        start_seconds = parse_srt_timestamp(start_str)

        text_lines = lines[ts_idx + 1 :]
        cleaned_lines: list[str] = []
        for line in text_lines:
            clean = re.sub(r"<[^>]+>", "", line)
            clean = re.sub(r"\s+", " ", clean).strip()
            if not clean:
                continue
            if recent_lines and (clean == recent_lines[-1] or clean in recent_lines[-3:]):
                continue
            cleaned_lines.append(clean)
            recent_lines.append(clean)
            if len(recent_lines) > 10:
                recent_lines.pop(0)

        if not cleaned_lines:
            continue

        joined = " ".join(cleaned_lines)
        if entries and entries[-1].text == joined:
            continue

        entries.append(
            CaptionEntry(
                start_seconds=start_seconds,
                timestamp_label=format_timestamp(start_seconds),
                text=joined,
            )
        )

    return entries


def write_raw_markdown(
    title: str,
    youtube_url: str,
    entries: list[CaptionEntry],
    raw_md_path: Path,
) -> str:
    """Write <video_slug>_raw.md with deduplicated timestamped transcript."""
    lines = [
        f"# {title}",
        "",
        f"Source: {youtube_url}",
        "",
    ]
    for entry in entries:
        lines.append(f"[{entry.timestamp_label}] {entry.text}")
    content = "\n".join(lines).strip() + "\n"
    raw_md_path.write_text(content, encoding="utf-8")
    return content


def merge_captions_into_paragraphs(
    entries: list[CaptionEntry],
    window_seconds: float = 35.0,
) -> list[CaptionEntry]:
    """Merge consecutive short captions into ~35s paragraphs to cut timestamp token overhead."""
    if not entries:
        return []

    merged: list[CaptionEntry] = []
    group_start = entries[0].start_seconds
    group_label = entries[0].timestamp_label
    group_texts: list[str] = [entries[0].text]

    for entry in entries[1:]:
        if entry.start_seconds - group_start < window_seconds:
            group_texts.append(entry.text)
        else:
            merged.append(
                CaptionEntry(
                    start_seconds=group_start,
                    timestamp_label=group_label,
                    text=" ".join(group_texts),
                )
            )
            group_start = entry.start_seconds
            group_label = entry.timestamp_label
            group_texts = [entry.text]

    merged.append(
        CaptionEntry(
            start_seconds=group_start,
            timestamp_label=group_label,
            text=" ".join(group_texts),
        )
    )
    return merged


def build_transcript_chunks(
    entries: list[CaptionEntry],
    max_chars: int = 9000,
    paragraph_window_seconds: float = 35.0,
) -> list[str]:
    """Merge captions into paragraphs and group them into character-bounded chunks."""
    paragraphs = merge_captions_into_paragraphs(
        entries, window_seconds=paragraph_window_seconds
    )
    chunks: list[str] = []
    current_lines: list[str] = []
    current_len = 0

    for entry in paragraphs:
        line = f"[{entry.timestamp_label}] {entry.text}"
        line_len = len(line) + (1 if current_lines else 0)
        if current_lines and current_len + line_len > max_chars:
            chunks.append("\n".join(current_lines))
            current_lines = [line]
            current_len = len(line)
        else:
            current_lines.append(line)
            current_len += line_len

    if current_lines:
        chunks.append("\n".join(current_lines))
    return chunks


def generate_notes_with_markers(
    title: str,
    youtube_url: str,
    entries: list[CaptionEntry],
    api_key: str,
) -> str:
    """Stage 1: Send SRT transcript to LLM to create study notes with [SCREENSHOT: TS] markers."""
    base_url = os.getenv("LLM_BASE_URL", DEFAULT_LLM_BASE_URL)
    model_name = os.getenv("LLM_MODEL", DEFAULT_LLM_MODEL)
    client = OpenAI(api_key=api_key.strip(), base_url=base_url)

    chunks = build_transcript_chunks(entries, max_chars=9000)
    total_chunks = len(chunks)
    polished_parts: list[str] = []
    min_request_interval = 8.0
    last_request_start: float | None = None

    system_prompt = (
        "You are an expert financial educator and textbook author. "
        "Your job is to analyze spoken YouTube course transcripts and write crisp, "
        "comprehensive, study-material-grade Markdown notes."
    )

    for idx, chunk in enumerate(chunks, start=1):
        prompt = (
            f"Course Title: {title}\n"
            f"Part {idx} of {total_chunks}\n\n"
            "Analyze the timestamped transcript below and write **high-quality, textbook-grade study notes**.\n\n"
            "STRICT QUALITY & FORMATTING RULES:\n"
            "1. **Synthesize, do NOT transcribe:** Remove all conversational filler "
            "(\"so basically\", \"as you can see\", \"okay\", \"right\", \"let's move on\"), "
            "repetition, and `[MM:SS]` line prefixes.\n"
            "2. **Structure clearly:** Organize ideas under `## Topic Heading` and `### Subtopic` "
            "headings. Use **bold** key terms with clear definitions, numbered rules/steps, concise "
            "bullet points, Markdown comparison tables, and `> **Key Rule:** ...` callouts.\n"
            "3. **Actionable trading breakdown:** For any setup, pattern, or mistake discussed, "
            "clearly separate Concept, Identification Criteria, Execution (Entry / Stop Loss / Target), "
            "and Common Traps.\n"
            "4. **Select key visual moments:** Only where the speaker is demonstrating a new chart, "
            "diagram, or real market example that a student needs to see, insert a marker on its own "
            "line in this EXACT format:\n"
            "   `[SCREENSHOT: MM:SS]` (or `[SCREENSHOT: HH:MM:SS]` if >= 1 hour)\n"
            "   Include roughly 3 to 6 well-chosen `[SCREENSHOT: ...]` markers in this part, using "
            "the exact timestamps from the transcript where the visual is shown.\n"
            "5. Do NOT output the main `# Course Title` H1 heading—start directly with `##` sections.\n\n"
            "TIMESTAMPED TRANSCRIPT:\n\n"
            f"{chunk}"
        )

        max_attempts = 5
        for attempt in range(max_attempts):
            if last_request_start is not None:
                elapsed = time.monotonic() - last_request_start
                if elapsed < min_request_interval:
                    time.sleep(min_request_interval - elapsed)
            last_request_start = time.monotonic()

            try:
                response = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": prompt},
                    ],
                )
                content = (response.choices[0].message.content or "").strip()
                if not content:
                    raise RuntimeError("LLM returned empty content.")
                polished_parts.append(content)
                break
            except Exception as e:
                print(f"LLM ERROR (chunk {idx}/{total_chunks}, attempt {attempt + 1}): {e}")
                if attempt == max_attempts - 1:
                    raise
                backoff = min(60, 15 * (2**attempt))
                time.sleep(backoff)

    header = f"# {title}\n\nSource: {youtube_url}"
    return header + "\n\n" + "\n\n".join(polished_parts) + "\n"


def center_crop_phash(image_path: Path) -> imagehash.ImageHash:
    """Compute perceptual hash of the center crop, ignoring corner webcams."""
    with Image.open(image_path) as img:
        width, height = img.size
        left = int(width * 0.15)
        top = int(height * 0.10)
        right = int(width * 0.85)
        bottom = int(height * 0.90)
        cropped = img.crop((left, top, right, bottom))
        return imagehash.phash(cropped)


def extract_frame_at(video_path: Path, capture_ts: float, out_path: Path) -> bool:
    """Capture a single JPEG frame at capture_ts using ffmpeg (-ss before -i)."""
    cmd = [
        "ffmpeg",
        "-y",
        "-loglevel",
        "error",
        "-ss",
        f"{max(0.0, capture_ts):.3f}",
        "-i",
        str(video_path),
        "-frames:v",
        "1",
        "-q:v",
        "4",
        str(out_path),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode == 0 and out_path.exists()


def populate_screenshots_from_markers(
    notes_with_markers: str,
    video_path: Path,
    video_slug: str,
    temp_dir: Path,
) -> tuple[str, int]:
    """Stage 2: Extract frames for each [SCREENSHOT: TS] marker and replace with image links."""
    screenshots_dir = Path("screenshots") / video_slug
    screenshots_dir.mkdir(parents=True, exist_ok=True)

    temp_frame = temp_dir / "probe_frame.jpg"
    last_hash: imagehash.ImageHash | None = None
    saved_count = 0

    def replace_marker(match: re.Match[str]) -> str:
        nonlocal last_hash, saved_count
        raw_ts = match.group(1).strip()
        base_seconds = parse_marker_timestamp(raw_ts)
        capture_ts = max(0.0, base_seconds + FRAME_OFFSET_SECONDS)

        ok = extract_frame_at(video_path, capture_ts, temp_frame)
        if not ok and base_seconds > 0:
            ok = extract_frame_at(video_path, base_seconds, temp_frame)
        if not ok:
            return ""

        current_hash = center_crop_phash(temp_frame)
        if last_hash is not None and (current_hash - last_hash) <= PHASH_THRESHOLD:
            temp_frame.unlink(missing_ok=True)
            return ""

        saved_count += 1
        last_hash = current_hash
        frame_name = f"frame_{saved_count:04d}_{format_filename_ts(capture_ts)}.jpg"
        dest_path = screenshots_dir / frame_name
        temp_frame.replace(dest_path)
        return f"![Chart at {raw_ts}](screenshots/{video_slug}/{frame_name})"

    final_notes = SCREENSHOT_MARKER_RE.sub(replace_marker, notes_with_markers)
    # Collapse any triple+ blank lines left behind if a duplicate marker was dropped
    final_notes = re.sub(r"\n{3,}", "\n\n", final_notes).strip() + "\n"
    return final_notes, saved_count


def inline_markdown_to_html(text: str) -> str:
    """Convert inline Markdown (images, links, code, bold, italic) to HTML."""
    placeholders: list[str] = []

    def stash(html_fragment: str) -> str:
        token = f"\x00MD{len(placeholders)}\x00"
        placeholders.append(html_fragment)
        return token

    def repl_code(match: re.Match[str]) -> str:
        return stash(f"<code>{html.escape(match.group(1))}</code>")

    text = re.sub(r"`([^`]+)`", repl_code, text)

    def repl_img(match: re.Match[str]) -> str:
        alt = html.escape(match.group(1), quote=True)
        src = html.escape(match.group(2), quote=True)
        return stash(
            f'<figure><img src="{src}" alt="{alt}" loading="lazy">'
            f"<figcaption>{alt}</figcaption></figure>"
        )

    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", repl_img, text)

    def repl_link(match: re.Match[str]) -> str:
        label = html.escape(match.group(1))
        url = html.escape(match.group(2), quote=True)
        return stash(f'<a href="{url}">{label}</a>')

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, text)

    text = html.escape(text)

    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"__(.+?)__", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", text)

    for idx, fragment in enumerate(placeholders):
        text = text.replace(f"\x00MD{idx}\x00", fragment)

    return text


def is_table_separator(line: str) -> bool:
    """Check if a markdown line is a table divider like | --- | :---: |."""
    stripped = line.strip().strip("|")
    if not stripped:
        return False
    cells = [c.strip() for c in stripped.split("|")]
    return all(bool(re.match(r"^:?-{3,}:?$", c)) for c in cells)


def parse_table_row(line: str) -> list[str]:
    """Split a markdown table row into cell strings."""
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def markdown_to_html_body(md_text: str) -> str:
    """Convert Markdown text (including tables, lists, callouts, code) into HTML."""
    lines = md_text.splitlines()
    out: list[str] = []
    in_code_block = False
    code_lines: list[str] = []
    list_type: str | None = None
    paragraph_lines: list[str] = []
    i = 0

    def flush_paragraph() -> None:
        nonlocal paragraph_lines
        if paragraph_lines:
            joined = " ".join(paragraph_lines)
            out.append(f"<p>{inline_markdown_to_html(joined)}</p>")
            paragraph_lines = []

    def close_list() -> None:
        nonlocal list_type
        if list_type:
            out.append(f"</{list_type}>")
            list_type = None

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            flush_paragraph()
            close_list()
            if not in_code_block:
                in_code_block = True
                code_lines = []
            else:
                in_code_block = False
                code_html = html.escape("\n".join(code_lines))
                out.append(f"<pre><code>{code_html}</code></pre>")
            i += 1
            continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        if not stripped:
            flush_paragraph()
            close_list()
            i += 1
            continue

        if (
            "|" in stripped
            and i + 1 < len(lines)
            and is_table_separator(lines[i + 1])
        ):
            flush_paragraph()
            close_list()
            headers = parse_table_row(stripped)
            out.append("<table><thead><tr>")
            for h_cell in headers:
                out.append(f"<th>{inline_markdown_to_html(h_cell)}</th>")
            out.append("</tr></thead><tbody>")
            i += 2
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                row_cells = parse_table_row(lines[i])
                out.append("<tr>")
                for idx_c in range(len(headers)):
                    val = row_cells[idx_c] if idx_c < len(row_cells) else ""
                    out.append(f"<td>{inline_markdown_to_html(val)}</td>")
                out.append("</tr>")
                i += 1
            out.append("</tbody></table>")
            continue

        if re.match(r"^[-*_]{3,}$", stripped):
            flush_paragraph()
            close_list()
            out.append("<hr>")
            i += 1
            continue

        heading_match = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if heading_match:
            flush_paragraph()
            close_list()
            level = len(heading_match.group(1))
            content = inline_markdown_to_html(heading_match.group(2))
            out.append(f"<h{level}>{content}</h{level}>")
            i += 1
            continue

        if stripped.startswith(">"):
            flush_paragraph()
            close_list()
            quote_lines: list[str] = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(
                f"<blockquote><p>{inline_markdown_to_html(' '.join(quote_lines))}</p></blockquote>"
            )
            continue

        ul_match = re.match(r"^[-*+]\s+(.*)$", stripped)
        if ul_match:
            flush_paragraph()
            if list_type != "ul":
                close_list()
                list_type = "ul"
                out.append("<ul>")
            out.append(f"<li>{inline_markdown_to_html(ul_match.group(1))}</li>")
            i += 1
            continue

        ol_match = re.match(r"^\d+\.\s+(.*)$", stripped)
        if ol_match:
            flush_paragraph()
            if list_type != "ol":
                close_list()
                list_type = "ol"
                out.append("<ol>")
            out.append(f"<li>{inline_markdown_to_html(ol_match.group(1))}</li>")
            i += 1
            continue

        if re.match(r"^!\[[^\]]*\]\([^)]+\)$", stripped):
            flush_paragraph()
            close_list()
            out.append(inline_markdown_to_html(stripped))
            i += 1
            continue

        close_list()
        paragraph_lines.append(stripped)
        i += 1

    flush_paragraph()
    close_list()
    if in_code_block and code_lines:
        out.append(f"<pre><code>{html.escape(chr(10).join(code_lines))}</code></pre>")

    return "\n".join(out)


PAGE_CSS = """
:root {
  --bg: #0f172a;
  --surface: #1e293b;
  --surface-alt: #162032;
  --text: #e2e8f0;
  --muted: #94a3b8;
  --accent: #38bdf8;
  --border: #334155;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.7;
}
header {
  background: var(--surface);
  border-bottom: 1px solid var(--border);
  padding: 1rem 1.5rem;
}
nav {
  max-width: 960px;
  margin: 0 auto;
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem 1.25rem;
  align-items: center;
}
nav a {
  color: var(--accent);
  text-decoration: none;
  font-weight: 500;
}
nav a:hover { text-decoration: underline; }
main {
  max-width: 960px;
  margin: 2rem auto;
  padding: 0 1.5rem 4rem;
}
h1, h2, h3, h4 {
  color: #f8fafc;
  line-height: 1.3;
  margin-top: 2rem;
}
h1 { font-size: 2rem; border-bottom: 1px solid var(--border); padding-bottom: 0.5rem; }
h2 { font-size: 1.5rem; border-bottom: 1px solid var(--border); padding-bottom: 0.35rem; }
h3 { font-size: 1.2rem; color: var(--accent); }
a { color: var(--accent); }
ul, ol { padding-left: 1.5rem; }
li { margin: 0.35rem 0; }
hr { border: none; border-top: 1px solid var(--border); margin: 2rem 0; }
figure {
  margin: 1.5rem 0;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 0.75rem;
}
figure img {
  display: block;
  max-width: 100%;
  height: auto;
  border-radius: 6px;
}
figcaption {
  margin-top: 0.5rem;
  font-size: 0.85rem;
  color: var(--muted);
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 1.5rem 0;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  overflow: hidden;
}
th, td {
  padding: 0.7rem 0.9rem;
  text-align: left;
  border-bottom: 1px solid var(--border);
}
th {
  background: var(--surface-alt);
  color: #f8fafc;
  font-weight: 600;
}
code {
  background: var(--surface);
  padding: 0.15rem 0.4rem;
  border-radius: 4px;
  font-size: 0.9em;
}
pre {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 1rem;
  border-radius: 8px;
  overflow-x: auto;
}
pre code { background: none; padding: 0; }
blockquote {
  margin: 1.25rem 0;
  padding: 0.6rem 1rem;
  border-left: 4px solid var(--accent);
  background: var(--surface);
  border-radius: 0 6px 6px 0;
}
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 1rem;
  margin-top: 1.5rem;
}
.card {
  display: block;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 1.25rem;
  text-decoration: none;
  color: var(--text);
  transition: border-color 0.15s ease, transform 0.15s ease;
}
.card:hover {
  border-color: var(--accent);
  transform: translateY(-2px);
}
.card h2 {
  margin: 0 0 0.4rem;
  font-size: 1.15rem;
  color: var(--accent);
  border: none;
  padding: 0;
}
.card p {
  margin: 0;
  color: var(--muted);
  font-size: 0.9rem;
}
""".strip()


def extract_title_from_markdown(md_text: str, fallback_slug: str) -> str:
    """Return the first H1 heading from markdown or a title-cased slug."""
    for line in md_text.splitlines():
        match = re.match(r"^#\s+(.+)$", line.strip())
        if match:
            return match.group(1).strip()
    return fallback_slug.replace("-", " ").title()


def render_html_page(title: str, body_html: str, nav_links: list[tuple[str, str]]) -> str:
    """Wrap body HTML in a full styled HTML5 document."""
    nav_items = ['<a href="index.html">All Notes</a>']
    for href, label in nav_links:
        nav_items.append(
            f'<a href="{html.escape(href, quote=True)}">{html.escape(label)}</a>'
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <style>
{PAGE_CSS}
  </style>
</head>
<body>
  <header>
    <nav>
      {" ".join(nav_items)}
    </nav>
  </header>
  <main>
    {body_html}
  </main>
</body>
</html>
"""


def build_site() -> None:
    """Convert all *_notes.md files into HTML pages and rebuild index.html."""
    notes_files = sorted(Path(".").glob("*_notes.md"))
    pages: list[tuple[str, str, str]] = []

    for notes_path in notes_files:
        slug = notes_path.name[: -len("_notes.md")]
        md_text = notes_path.read_text(encoding="utf-8")
        title = extract_title_from_markdown(md_text, slug)
        pages.append((f"{slug}.html", title, md_text))

    nav_links = [(href, title) for href, title, _ in pages]

    for html_filename, title, md_text in pages:
        body_html = markdown_to_html_body(md_text)
        full_html = render_html_page(title, body_html, nav_links)
        Path(html_filename).write_text(full_html, encoding="utf-8")

    cards_html = []
    for html_filename, title, _ in pages:
        cards_html.append(
            f'<a class="card" href="{html.escape(html_filename, quote=True)}">'
            f"<h2>{html.escape(title)}</h2>"
            f"<p>Open illustrated study notes &rarr;</p>"
            f"</a>"
        )

    index_body = (
        "<h1>YouTube Study Notes</h1>"
        f"<p>Processed videos: {len(pages)}</p>"
        f'<div class="card-grid">{"".join(cards_html)}</div>'
    )
    index_html = render_html_page("YouTube Study Notes", index_body, nav_links)
    Path("index.html").write_text(index_html, encoding="utf-8")


def parse_youtube_urls(raw_input: str) -> list[str]:
    """Split a string of one or more YouTube URLs separated by spaces, commas, or newlines."""
    tokens = re.split(r"[\s,]+", raw_input.strip())
    urls: list[str] = []
    seen: set[str] = set()
    for token in tokens:
        url = token.strip().strip("\"'")
        if url and url not in seen:
            seen.add(url)
            urls.append(url)
    return urls


def process_single_video(youtube_url: str, api_key: str, cookies_env: str) -> None:
    """Download, analyze, extract targeted screenshots, and save notes for one video."""
    with tempfile.TemporaryDirectory() as tmp:
        temp_dir = Path(tmp)
        cookies_file: Path | None = None
        if cookies_env:
            cookies_file = temp_dir / "cookies.txt"
            cookies_file.write_text(cookies_env, encoding="utf-8")

        print(f"Fetching video metadata for: {youtube_url}")
        title = get_video_title(youtube_url, cookies_file)
        video_slug = slugify(title)
        print(f"Video title: {title} (slug: {video_slug})")

        print("Downloading video and English SRT subtitles...")
        video_path, srt_path = download_video_and_subs(youtube_url, temp_dir, cookies_file)

        if not srt_path or not srt_path.exists():
            raise FileNotFoundError("No English SRT subtitle file was downloaded.")

        print(f"Parsing and deduplicating subtitles from {srt_path.name}...")
        entries = parse_and_dedupe_srt(srt_path)
        print(f"Deduplicated caption entries: {len(entries)}")

        raw_md_path = Path(f"{video_slug}_raw.md")
        write_raw_markdown(title, youtube_url, entries, raw_md_path)
        print(f"Saved raw transcript markdown to {raw_md_path}")

        model_name = os.getenv("LLM_MODEL", DEFAULT_LLM_MODEL)
        print(f"Stage 1: Analyzing transcript & writing notes via {model_name}...")
        notes_with_markers = generate_notes_with_markers(title, youtube_url, entries, api_key)

        print("Stage 2: Extracting screenshots for selected timestamps...")
        try:
            final_notes, saved_count = populate_screenshots_from_markers(
                notes_with_markers, video_path, video_slug, temp_dir
            )
        finally:
            video_path.unlink(missing_ok=True)
            print("Deleted temporary video file.")

        print(f"Saved {saved_count} targeted screenshots.")

        notes_md_path = Path(f"{video_slug}_notes.md")
        notes_md_path.write_text(final_notes, encoding="utf-8")
        print(f"Saved structured study notes to {notes_md_path}")


def main() -> int:
    raw_input = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else os.environ.get("YOUTUBE_URL", "")
    urls = parse_youtube_urls(raw_input)
    if not urls:
        print("Error: YouTube URL(s) must be provided as an argument or YOUTUBE_URL env var.", file=sys.stderr)
        return 1

    api_key = (os.getenv("LLM_API_KEY") or os.getenv("GEMINI_API_KEY") or "").strip()
    if not api_key:
        raise RuntimeError("Missing LLM_API_KEY environment variable")

    cookies_env = os.environ.get("YOUTUBE_COOKIES", "").strip()

    failures: list[tuple[str, Exception]] = []
    for idx, url in enumerate(urls, start=1):
        print(f"\n=== Processing video {idx}/{len(urls)}: {url} ===")
        try:
            process_single_video(url, api_key, cookies_env)
        except Exception as exc:
            print(f"ERROR processing {url}: {exc}", file=sys.stderr)
            failures.append((url, exc))

    succeeded = len(urls) - len(failures)
    if succeeded > 0:
        print("\nConverting *_notes.md files to HTML and rebuilding index.html...")
        build_site()

    if failures:
        print(f"\nCompleted with {len(failures)} failure(s) out of {len(urls)} video(s):", file=sys.stderr)
        for url, exc in failures:
            print(f"  - {url}: {exc}", file=sys.stderr)
        return 1 if succeeded == 0 else 0

    print("Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
