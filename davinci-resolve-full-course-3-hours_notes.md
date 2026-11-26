# DaVinci Resolve Full Course (3+ Hours)

Source: https://youtu.be/MheQ2Ww7EMQ

## Course Overview & Structure

This 4-hour course covers DaVinci Resolve **Fusion** motion design, organized into three progressive tiers:

1. **In-Depth Animations** – Real, high-quality motion graphics reverse-engineered from YouTube videos that have millions of views. Each is built step-by-step and designed for multiple use cases.
2. **Step-by-Step Video Lessons** – Originally produced for a paid community; released in full here.
3. **Advanced Fusion Lessons** – The most technically demanding exercises, placed at the end of the video.

> **Key Rule:** All project assets (media files, sound effects, preset nodes like *Quick Bevel* and *Letter Zoom In*) are linked in the video description. Download them **before** following along so every node you add maps to a file you actually have.

---

## Project 1 – Animated Animal Stage Scene

### Reference & Objective

The first animation is modelled on a viral reference video (5.4 M views) that shows stylised animals standing on a raised "stage" against a layered blue background. The goal is to recreate that look entirely inside Fusion using procedural node stacks.

![Chart at 00:58](screenshots/davinci-resolve-full-course-3-hours/frame_0001_00-00-59.png)

### 1. Scene Setup – Fusion Composition

| Step | Action |
|------|--------|
| 1 | **Effects → Fusion Composition** (drag onto the timeline) |
| 2 | Open the **Fusion** page; drag a **Background** node → connect to **MediaOut** |
| 3 | Set the background colour to a mid-blue and **darken** it slightly (lower the RGB values) |
| 4 | Drag the **newspaper** image from the asset pack → connect its output to the MediaIn path |
| 5 | `Shift + Space` → **Transform** → scale the newspaper up to fill the frame |
| 6 | `Shift + Space` → search "VI" → add a **Vignette** node to soften the edges |

> **Key Rule:** In Fusion, any node you add via `Shift + Space` can be inserted *between* two existing connections. Always identify which upstream/downstream port you are plugging into before searching.

### 2. Layered Background (Blue Hue + Depth)

To create a multi-layer "atmosphere" behind the stage:

1. **Second Background node** → connect to the MediaIn chain → lower its **Alpha** value. This creates a semi-transparent blue wash over the newspaper, unifying the colour palette.
2. **Third Background node** (a brighter, cleaner blue) → connect *above* the newspaper layer → add a **Transform** to shift it downward in the frame.
3. Add a second **Vignette** on this layer and increase **Softness** so the edge fades gradually rather than clipping.

![Chart at 01:40](screenshots/davinci-resolve-full-course-3-hours/frame_0002_00-01-41.png)

The result: a two-tone blue field with a soft vignette at top and bottom, giving the scene a painted-backdrop depth.

### 3. Building the "Stage" (Raised Platform)

The stage is a flat polygon that sits *in front* of the background but *behind* the animals.

#### Concept
Use a **Polygon** node to draw the platform shape, then add pseudo-3D depth with a **Quick Bevel** and a **Drop Shadow**.

#### Execution Steps

1. `Shift + Space` → **Background** → set colour to **dark blue** (matches the stage).
2. `Shift + Space` → **Polygon** → click around the viewport to draw a closed shape (irregular quadrilateral / trapezoid) that reads as a top-down platform.
3. `Shift + Space` → **Merge** → duplicate the Background + Polygon pair and connect both into the Merge. This lets you edit the shape and the fill independently.
4. `Shift + Space` → **Transform** → drag the stage upward in the frame and **scale it down** to the correct perspective.
5. Fine-tune: select the Background (change its colour for contrast), then select the Polygon and adjust its vertices so the outline hugs the desired shape.

![Chart at 02:04](screenshots/davinci-resolve-full-course-3-hours/frame_0003_00-02-05.png)

#### Adding Depth – Quick Bevel + Drop Shadow

| Effect | What It Does | Key Parameters |
|--------|-------------|----------------|
| **Quick Bevel** (custom preset node) | Simulates a lit 3D edge on the polygon | Lower **Spread** and **Light Power** for a subtle bevel; raise them for a chunkier look |
| **Drop Shadow** | Casts a soft shadow beneath the stage, grounding it | Decrease **Drop Distance**, increase **Blur**, reduce **Strength** for a natural, diffused shadow |

![Chart at 02:52](screenshots/davinci-resolve-full-course-3-hours/frame_0004_00-02-53.png)

> **Key Rule:** The Quick Bevel preset is **not** a built-in Fusion node—it ships in the course asset pack. If your node graph shows no "Quick Bevel" in the `Shift + Space` search, import it from the downloaded folder first.

### 4. Text Animation – "Duck" (Letter Zoom In)

1. `Shift + Space` → search **Letter Zoom In** (also from the asset pack; the stock **Text** node works identically if you prefer).
2. Type the word **"duck"** in the Text input.
3. Colour: a **neon yellow-green** (shift the hue toward yellow for better contrast against the blue background).
4. `Shift + Space` → **Transform** → scale the text down and position it over the stage.

![Chart at 03:22](screenshots/davinci-resolve-full-course-3-hours/frame_0005_00-03-23.png)

> **Key Rule:** When using custom preset nodes (Quick Bevel, Letter Zoom In, etc.), the preset is a *group* of standard Fusion nodes bundled together. You can still open the group and tweak individual parameters—just double-click the group node to enter its interior.

---

## Common Traps & Tips

- **Node ordering matters.** If you insert a Vignette *before* the Transform, the soft-edge crop will scale with the image instead of staying screen-fixed. Always place screen-space effects (Vignette, Lens Flare) **after** all geometric transforms.
- **Alpha vs. colour for layering.** Lowering a Background node's Alpha gives a *multiplicative* colour wash; simply choosing a lighter RGB value gives an *additive* one. For subtle hue shifts over a photo, use Alpha.
- **Polygon vertex count.** A 4-vertex polygon is easier to bevel and shadow than a 12-vertex blob. Keep the stage shape simple; complexity shows up as artifacts at the bevel edges.
- **Asset-pack dependency.** Every "magic" node in this course (Quick Bevel, Letter Zoom In, pre-made text animations) is a **user preset**, not a stock tool. Without the download, you will not see them in the node search bar.

---

## Quick Reference – Node Palette Used in This Project

| Node | Shortcut / Search | Purpose |
|------|-------------------|---------|
| Background | `Shift+Space` → "Background" | Solid colour / alpha layer |
| Transform | `Shift+Space` → "Transform" | Scale, position, rotate |
| Vignette | `Shift+Space` → "VI" | Edge darkening / softening |
| Polygon | `Shift+Space` → "Polygon" | Freehand closed shape |
| Merge | `Shift+Space` → "Merge" | Composite two layers |
| Quick Bevel | Custom preset | Pseudo-3D edge lighting |
| Drop Shadow | `Shift+Space` → "Drop Shadow" | Cast shadow beneath an object |
| Letter Zoom In | Custom preset | Per-letter scale-in text animation |
| Text | `Shift+Space` → "Text" | Standard text (fallback) |

> **Key Rule:** If you lose your place in the node graph, trace the chain from **MediaOut** backwards. The rightmost node is the final composite; every node to its left is an upstream contributor. Colour-code complex branches with the node's right-click → "Label" to keep yourself oriented.

## Text Write-On Animation (Typewriter Effect)

### Concept

The **write-on animation** (also called a *typewriter effect*) makes text characters appear sequentially over time, simulating typing. In DaVinci Resolve (via Fusion or the page-level spline), you achieve this by keyframing the text reveal so the first portion of the string is visible early, while the rest stays hidden until later keyframes are reached.

### Steps

1. Place a text element on the timeline. Press **Play** from the first frame to confirm the write-out motion looks correct.
2. **Copy** the animated text (`⌘ + C`), move to the next slot, and **paste** it back into the timeline while holding **Shift** (this pastes it at the cursor position rather than replacing).
3. Select the **Transform** modifier on the pasted copy and drag the position so the text aligns with the next character/word on screen.
4. Change the text content (e.g., "dog", "T-Rex").
5. Open the **Spline** view for the text. Identify the frame where the *previous* write-on finishes.
6. On the current text layer, select all characters, then hold **Option** and **drag** the keyframe to that target frame. This offsets the start of the write-on so the two strings appear **staggered** rather than simultaneously.

> **Key Rule:** Always stagger secondary write-on elements to *begin* exactly when the prior element *finishes*. This creates a continuous, rhythmic reading flow.

![Chart at 03:49](screenshots/davinci-resolve-full-course-3-hours/frame_0006_00-03-50.png)

![Chart at 04:16](screenshots/davinci-resolve-full-course-3-hours/frame_0007_00-04-17.png)

---

## Pivoting Image Assets for Foot-Anchored Scaling

### Concept

When a character or object (duck, dog, T-Rex) needs to **scale in from the ground**, the default center pivot causes the image to grow/shrink from its geometric middle—making it look like it floats. By re-anchoring the pivot to the **feet**, the element scales upward from the ground, producing a natural "pop-in" or "landing" motion.

### Steps (Repeat for Each Asset)

1. Drag the image from the asset pack onto the timeline at the desired in-point.
2. Add a **Transform** modifier.
3. Scale the image down to its final size.
4. **Drag the Y-pivot handle** down until it aligns with the character's feet.
5. Use the **Y-position** value to shift the image back up so the feet sit on the ground line.

> **Key Rule:** Set the pivot *before* you keyframe the scale. Because the transform now scales around the feet, any subsequent scale animation will appear to grow **upward from the ground**, not from the center.

![Chart at 05:01](screenshots/davinci-resolve-full-course-3-hours/frame_0008_00-05-02.png)

---

## Quick Bevel – 3-D Sticker Look

### Concept

A **Quick Bevel** (added via `Shift + Space` → search "bevel") creates a subtle extruded edge around the asset, mimicking a 3-D sticker or badge. The **Spread** parameter controls the outline thickness; lowering it tightens the edge for a cleaner look.

### Steps

1. Select the target layer → `Shift + Space` → type **Bevel**.
2. Zoom in on the asset and **drag the Spread value downward** until the outline is visible but not heavy.
3. **Copy** the bevel node, paste it onto the next asset (holding Shift to place on the timeline), and repeat for each element.

![Chart at 05:41](screenshots/davinci-resolve-full-course-3-hours/frame_0009_00-05-42.png)

---

## Bounce-In Scale Animation (Keyframed)

### Concept

A **bounce-in** animation makes an element pop in with a slight overshoot and settle—giving it energetic, "springy" motion. It is built from a short sequence of scale keyframes: *small → overshoot-large → slightly-under → final size*.

### Keyframe Timing (10 / 9 / 8-frame rhythm)

| Frame Offset | Action | Scale |
|:---:|:---|:---|
| 0 | Element invisible (at chosen start frame) | 0 % |
| +10 | Overshoot | > final size (e.g., 120 %) |
| +19 (10 + 9) | Undershoot | < final size (e.g., 90 %) |
| +27 (19 + 8) | Settle | Final size (100 %) |

### Execution Steps

1. Go to the frame where the element should appear. Size it to **0 %** and **keyframe**.
2. Advance **10 frames** → size **above** final → keyframe.
3. Advance **9 frames** → size **below** final → keyframe.
4. Advance **8 frames** → size to **final** → keyframe.
5. Open the **Spline**, box-select all keyframes, and press **S** (smooth/ease).
6. In **Settings**, toggle **Motion Blur** ON.

> **Key Rule:** The alternating overshoot/undershoot pattern (10 → 9 → 8) mimics a physical spring. Without motion blur, fast scale changes look "jumpy"; enabling it adds realism.

### Staggering Multiple Elements

- **Duck:** starts at frame 1
- **Dog:** starts at ≈ frame 15
- **T-Rex:** starts at ≈ frame 30

Each uses the identical 10-9-8 keyframe recipe, offset by the gap between their text write-ons.

![Chart at 06:27](screenshots/davinci-resolve-full-course-3-hours/frame_0010_00-06-28.png)

![Chart at 06:54](screenshots/davinci-resolve-full-course-3-hours/frame_0011_00-06-55.png)

---

## Secondary Bouncy Text ("Super Bouncy" Preset)

### Concept

After all characters have popped in, a final **label text** (e.g., "K9-T43") animates in using a **Super Bouncy** preset (`Shift + Space` → "Super Bouncy down"). This preset bakes in a high-amplitude spring curve, making the text "drop" into place with extra energy.

### Steps

1. `Shift + Space` → search **Super Bouncy Down** → connect at the desired start frame.
2. Type the label, set **font** (e.g., San Francisco Pro, Bold) and **color** (green-yellow accent).
3. Add a **Transform**; scale down and reposition.
4. In the Spline, box-select all keyframes and press **S** to smooth.
5. Ensure the write-on / reveal does **not** begin until *all* character bounces are complete (≈ frame 45 in this example).

![Chart at 07:25](screenshots/davinci-resolve-full-course-3-hours/frame_0012_00-07-26.png)

---

## Common Traps & Quick Fixes

| Trap | Symptom | Fix |
|---|---|---|
| Forgetting to re-anchor the pivot | Character appears to grow from mid-body, floating off the ground | Drag Y-pivot to the feet *before* keyframing scale |
| Pasting without holding Shift | New clip overwrites the existing timeline slot instead of inserting after it | Always hold **Shift** when pasting to timeline |
| No motion blur on fast scale | Bounce looks stiff / "digital" | Enable **Motion Blur** in Settings after keyframing |
| All elements bounce simultaneously | Scene feels flat, no rhythm | Stagger start frames (e.g., 1 → 15 → 30) so each pops in just after the prior settles |
| Text write-on starts too early | Viewer reads the word before the character appears | Offset the write-on start to the frame *after* the character's bounce completes |

## Animated Text Write-Out Effect

### Setting Up the Text Layer

1. Add a **text node** in the Fusion tab and type the desired sentence.
2. Apply a **drop shadow** via `Shift + Space` → *Drop Shadow* for depth.
3. Use **Transform** to scale the text down and reposition it beneath the primary visual element.
4. Choose a clean display font (e.g., *San Francisco Pro Display*) and reduce **line spacing** for tight, readable multi-line blocks.

> **Key Rule:** Always set the text's *final* size and position **before** keyframing the animation. Changing transform values after keyframes are placed will distort the motion path.

### Keyframing the Write-Out

The "write-out" effect simulates text being typed on screen by animating the text's horizontal extent:

1. Scrub to the frame where the text should **begin** writing (e.g., frame 65, after other elements have bounced in).
2. Select the text node → keyframe **Right** at its full width.
3. Scrub ~half a second forward → keyframe **Right** again.
4. Jump back to the first keyframe (click the arrow) and **drag the Right value all the way to the left edge** (width ≈ 0).

The result: the text appears to "type" from left to right over the chosen duration.

![Chart at 08:48](screenshots/davinci-resolve-full-course-3-hours/frame_0013_00-08-49.png)

---

## Animated Polygon Line (Arrow / Pointer)

### Creating the Line Shape

1. Drag a **Background** node into the composition; set fill to **white**.
2. `Shift + Space` → add a **Polygon** tool.
3. Right-click the polygon → **Remove Polygon Line Tool** (this strips the default shape, leaving only editable points).
4. Click **three times** to create a simple 3-point path.
5. Select the **middle point** and increase its **roundness** for a smooth curve.
6. Increase **Border Width** so the line is visible; set fill to *none*.
7. Drag the outer points to adjust curvature and position.

![Chart at 09:12](screenshots/davinci-resolve-full-course-3-hours/frame_0014_00-09-13.png)

### Keyframing the Line Reveal

1. Move to the frame where the line should **start drawing** (e.g., frame 56).
2. Keyframe **Length** at 0 (line invisible).
3. Scrub to the frame where the line should be **fully drawn** → keyframe **Length** at 100 %.
4. In **Settings**, enable **Motion Blur** and drag **Shutter Angle** high for a pronounced smear during fast movement.

> **Key Rule:** A *Length* keyframe animates how much of the path is drawn. Pair it with motion blur so the "pen tip" streaks naturally.

![Chart at 09:37](screenshots/davinci-resolve-full-course-3-hours/frame_0015_00-09-38.png)

---

## Two-Stage Camera (Transform) Animation

The goal: the camera **zooms in** on the subject, holds while elements pop in, then **zooms back out** for the final framing.

### Stage 1 – Zoom In + Reframe

1. `Shift + Space` → add a **Transform** node after all element nodes.
2. On the **first frame**, zoom the view in fully (e.g., 2×). Keyframe **Size**, **Center X**, **Center Y**.
3. Scrub to the frame where all elements have finished animating in (≈ frame 45).
4. Set **Size = 1.0**, **Center X = 0.5**, **Center Y = 0.5** (default 100 % view).

![Chart at 10:07](screenshots/davinci-resolve-full-course-3-hours/frame_0016_00-10-08.png)

### Smoothing the Spline

1. Open the **Spline** editor for the Transform node.
2. Drag a **selection box** over all keyframes → press **S** to apply a smooth (ease-in/ease-out) spline.
3. Optionally **offset** the intermediate spline handles slightly to make the start faster and the end slower.
4. Enable **Motion Blur** in Settings.

### Stage 2 – Zoom Out (Second Transform)

1. `Shift + Space` → add a **second Transform** node.
2. Keyframe its **Size** and **Center X/Y** at the frame where Stage 1 ends.
3. Scrub near the **end of the clip** → zoom back in and reposition the camera to the final framing.
4. Select all keyframes in the spline → **S** → enable **Motion Blur**.

![Chart at 10:45](screenshots/davinci-resolve-full-course-3-hours/frame_0017_00-10-46.png)

### Spline Smoothing Cheat-Sheet

| Action | Shortcut / Method |
|---|---|
| Smooth all selected keys | Box-select → **S** |
| Ease-in / ease-out individual key | Drag spline handle outward |
| Fast start, slow end | Nudge the first intermediate handle closer to the first key |
| Linear (no ease) | Right-click key → *Linear* |

---

## Playback Cache & Smooth Preview

When the timeline bar shows **red**, the clip is being decoded in real time and playback stutters.

1. Go to **Playback** menu → **Render Cache** → **User**.
2. A red line appears under the clip; as Resolve renders the cache it turns **blue**.
3. Blue = the cached proxy is in use → smooth playback.

> **Key Rule:** Apply the cache **after** adding heavy nodes (prism blur, multiple transforms, motion blur) so the cache bakes in all effects.

![Chart at 11:29](screenshots/davinci-resolve-full-course-3-hours/frame_0018_00-11-30.png)

---

## Color-Page Finishing Pass

After the Fusion animation is complete, a quick Color-page pass elevates the "premium" look:

1. **Saturation:** Raise the primary saturation node slightly (≈ +10–15) for a punchier image.
2. **Prism Blur (edge glow):**
   - Search **Prism Blur** in the Effects panel → drag onto the clip.
   - Set **Blur** to its **minimum** (keeps the image mostly sharp).
   - Set **Vignette** to **maximum** (concentrates the effect at the edges).
   - Lower **Abbreviation Strength** and **Distance** for a subtle, soft color fringing.

![Chart at 11:45](screenshots/davinci-resolve-full-course-3-hours/frame_0019_00-11-46.png)

3. **Optional extra movement:** Return to the Fusion tab and add a final **Transform** keyframe (e.g., a slow 5 % drift over the last few frames) to keep the composition feeling alive.

---

## Common Traps & Fixes

| Mistake | Fix |
|---|---|
| Text "jumps" instead of writing smoothly | Ensure the *left* edge of the text box is locked; animate **Right** only, not **Left**. |
| Polygon line has a visible hard corner | Increase **roundness** on intermediate points; avoid 90° angles. |
| Camera zoom feels "robotic" | Apply the **S** spline shortcut to *every* keyframe group; check the spline editor for flat segments. |
| Motion blur looks like a smear rather than a streak | Lower the **Shutter Angle** (start around 180°); 360°+ is extremely aggressive. |
| Playback stutters only after adding Prism Blur | Enable **Render Cache → User** and wait for the blue bar before judging the effect. |
| Two Transform nodes fight each other | Keep each Transform responsible for **one directional move** (in vs. out); verify order in the node graph. |

## Adding Subtle Camera Shake to Animations

When finishing a Fusion composition, a small amount of **camera shake** prevents the frame from feeling completely static. The technique is to apply the shake to the entire composition so that all animated elements wobble together as one unit.

**Procedure:**

1. Open the **Camera Shake** effect (or equivalent node) on the top-level transform of your composition.
2. Reduce the **Speed** parameter far down (low value).
3. Reduce the **Overall Strength** parameter far down (low value).
4. Play back the timeline – as elements animate out, the composition carries a gentle, handheld-style wobble.

> **Key Rule:** Keep both Speed and Strength low. The goal is a *subtle* organic feel, not a visible jitter. If the viewer can clearly "see" the shake, dial it back.

![Chart at 12:08](screenshots/davinci-resolve-full-course-3-hours/frame_0020_00-12-09.png)

---

## Practical Motion-Graphic Example: Profile Picture + Name Slide-In

This segment reproduces a title card animation that appeared in a popular YouTube edit (1.1 M views). The goal: a circular profile image slides in from the side, and the channel name pops in beneath it with a bouncy scale.

### 1. Building the Base Composition

| Step | Action | Purpose |
|------|--------|---------|
| 1 | Drag in a **Black Background** node | Solid backdrop |
| 2 | Drag in a **Texture Background** (from asset pack) and connect to the black background's output | Adds visual depth so the frame isn't flat |
| 3 | Add a **Color Corrector** (`Shift + Space`) and drag the **Hue** slider toward purple | Matches the creator's brand colour; any hue works |
| 4 | Drag in a second **Background** node, connect it downstream, and lower its **Alpha** | Softens the texture so it doesn't overpower the image |

![Chart at 13:45](screenshots/davinci-resolve-full-course-3-hours/frame_0021_00-13-46.png)

### 2. Circular Profile Image with Bevel

1. Drag in your **profile image** (any still) and connect it into the node chain.
2. Select the **Circle Mask** node and increase its **Width** until the image is no longer clipped. Copy that numeric value and paste it into the **Height** field to maintain a perfect circle.
3. `Shift + Space` → **Quick Bevel**. Pull **Spread** down and **Light Power** down to create a soft, rounded edge highlight rather than a harsh metallic look.

> **Key Rule:** Matching Width = Height on the Circle Mask guarantees a true circle. Mismatched values produce an ellipse.

![Chart at 14:09](screenshots/davinci-resolve-full-course-3-hours/frame_0022_00-14-10.png)

### 3. Slide-In Transform Animation

1. Add a **Transform** node after the bevel.
2. Drag the image off-screen to the side (set a large **Center X** offset).
3. On **Frame 1**, keyframe **Center X** and **Angle** (e.g., −15°).
4. On **Frame 20**, drag the image to its final on-screen position and set **Angle = 0**.

**Spline shaping (the "fast start, fast end" feel):**

1. Open the **Spline Editor**.
2. Select the keyframe box and press **S** (selects the spline).
3. Drag the left tangent handle **up** → the animation *starts fast*.
4. Drag the right tangent handle **down** → the animation *ends fast* (snaps into place).

![Chart at 14:47](screenshots/davinci-resolve-full-course-3-hours/frame_0023_00-14-48.png)

### 4. Motion Blur

- In **Settings** (the Fusion settings panel), enable **Motion Blur**.
- Slightly increase the **Shutter Angle** (e.g., 120° → 180°) for a more cinematic smear on fast-moving elements.

![Chart at 14:55](screenshots/davinci-resolve-full-course-3-hours/frame_0024_00-14-56.png)

---

## Bouncy Text Pop-In (Scale Keyframe Technique)

Used for the channel/creator name that appears just as the profile picture arrives on screen.

### Setup

1. Add a **Text** node (default font → switch to *San Francisco Pro Display* or any bold sans-serif).
2. Connect it into the composition and type the name.
3. Add a **Transform** to reposition the text below the image.
4. `Shift + Space` → **Quick Bevel**; pull **Spread** and **Light Power** low for a subtle 3-D edge.
5. Slightly lighten the text colour (e.g., light grey instead of pure white) so the bevel edges "pop" more against the purple background.

### Bouncy Scale Keyframe Sequence

The bounce is achieved by **three (or more) size keyframes** that overshoot the final size:

| Keyframe | Frame Offset | Size | Intent |
|----------|-------------|------|--------|
| 1 | 0 (or a few frames before target) | **0 %** (fully collapsed) | Text invisible / tiny |
| 2 | +10 frames | **> 100 %** (overshoot, e.g. 120 %) | Text pops larger than final size |
| 3 | +6–7 frames after #2 | Slightly smaller (e.g. 95 %) | First settle |
| 4 | +8 frames after #3 | Final size (100 %) | Resting position |

> **Key Rule:** The overshoot (keyframe 2) must be *larger* than the final size. This creates the illusion of elastic bounce. Without it, the text simply "grows" in.

After keyframing:

- Enable **Motion Blur** in Settings.
- Increase **Shutter Angle** a touch so the fast scale change reads as a smooth pop rather than a hard cut.

![Chart at 15:42](screenshots/davinci-resolve-full-course-3-hours/frame_0025_00-15-43.png)

---

## Common Traps & Fixes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| Circle Mask Width ≠ Height | Elliptical crop | Copy the Width value into Height |
| Spline tangents not adjusted | Linear, robotic slide | Select spline (S), pull left handle up, right handle down |
| Bevel Spread too high | Harsh, plastic-looking edge | Pull Spread and Light Power down |
| Bounce overshoot too small | Text looks like it just "grows" | Make keyframe 2 at least 15–25 % larger than final size |
| Motion Blur left at default 0° | Fast animations look jittery/stuttered | Raise Shutter Angle to 120–180° |
| Alpha not reduced on texture layer | Texture competes with the image | Lower Background node Alpha until the texture is a subtle wash |

---

## Quick Reference: Node Chain for This Title Card

```
Black BG → Texture BG (Color Corrector → Hue: Purple)
                        ↘ Alpha-reduced Background
Profile Image → Circle Mask (W=H) → Quick Bevel → Transform (animated)
Text Node → Quick Bevel → Transform (bouncy scale)
                    ↘ Merge (over) into main chain
                    ↘ Motion Blur (Settings panel)
```

All nodes are connected on the **Fusion** page; the entire stack is rendered as a single **Fusion Composition** clip on the Edit timeline.

## Spline-Based Text Pop-In Animation

### Concept
A **spline** is a smooth curve editor in Fusion's keyframe graph that lets you replace linear interpolation between keyframes with an eased (accelerating/decelerating) motion curve. Pressing **S** on the spline editor converts selected keyframes from linear to a spline (eased) interpolation, producing a "bouncy" or natural-feeling pop-in.

### Execution Steps
1. Build your text node chain: **Text → Text Bevel → (optional Merge) → Output**.
2. Select all keyframes in the spline editor and press **S** to apply a spline curve.
3. The result: elements **pop in** with a slight overshoot rather than sliding in linearly.
4. To animate a second text word, copy the entire chain, paste it, reconnect the merge to the green output, change the text, then **hold Option (⌥) and drag the keyframes a few frames to the right** to stagger the timing.

> **Key Rule:** Staggering keyframes by even 3–5 frames between repeated elements makes multi-word titles feel intentional rather than mechanical.

### Duplicating & Offset Workflow
- **⌘Copy / ⌘V** the full node group.
- Reconnect the merge output to the green (final) output.
- Change the text string.
- In the spline editor: select all keyframes → **hold Option** → drag the cluster a few frames right.

![Chart at 16:25](screenshots/davinci-resolve-full-course-3-hours/frame_0026_00-16-26.png)

---

## Glow Effect for Text Elements

### Concept
A **Glow** node adds a soft luminous halo around bright pixels. It is inserted via **Shift + Space** and placed *after* the text/bevel in the chain so the glow wraps the final composited shape.

### Execution
1. Drag the node chain out to create room.
2. **Shift + Space** → insert **Glow**.
3. **Hold Shift** and drag the glow node back into position.
4. Increase **Glow Size** substantially (drag the slider up) for a visible halo.
5. Optionally lower the **Alpha** on the background node so the glow reads against a darker backdrop.

![Chart at 16:39](screenshots/davinci-resolve-full-course-3-hours/frame_0027_00-16-40.png)

> **Key Rule:** Place Glow *after* bevel/merge in the chain; if placed before, the glow only affects the flat text fill, not the extruded 3D edges.

---

## Text "Write On" Animation with Alpha Fade

### Concept
**Write On** is a parameter on the Text node that progressively reveals the string from left to right (or along the glyph path). Keyframing it from **0 → 100 %** over ~9–10 frames creates a "typing" or "drawing" effect. Pairing it with an **Alpha fade-in** on a background plate makes the reveal smoother and less abrupt.

### Execution Steps
1. Select the Text node; set **Write On = 0** at the start frame (≈ frame 40, after the pop-in animations complete).
2. Move ~9–10 frames forward; set **Write On = 100**.
3. Add a **Background** node, connect it *before* the text in the chain.
4. At frame 40: set **Alpha = 0** (fully transparent) and keyframe.
5. 9 frames later: set **Alpha = 1** (fully opaque) and keyframe.
6. Result: the text writes out *while* the background fades in simultaneously.

![Chart at 17:21](screenshots/davinci-resolve-full-course-3-hours/frame_0028_00-17-22.png)

> **Key Rule:** The alpha fade duration should match the write-on duration (≈ 9–10 frames at 24 fps ≈ 0.4 s). If they differ, the text appears to "float" before its plate settles.

---

## Profile-Picture Widget (Mask + Bevel + Bounce-In)

### Construction
| Step | Node / Action | Purpose |
|---|---|---|
| 1 | Add **Merge** to the bevel output | Composites the circular plate over the text |
| 2 | Add **Background** (purple) → connect to Merge input 2 | Placeholder / fill behind mask |
| 3 | Add **Rectangle Mask** | Defines the visible region |
| 4 | Use **Color Picker** on the background to sample the exact profile-image colour | Ensures the plate matches the surrounding design |
| 5 | Shrink rectangle, increase **Corner Radius** to ~50 % | Creates a circular/cropped shape |
| 6 | Add **Quick Bevel**; lower **Spread** and **Light Power** | Subtle 3D edge |
| 7 | Add **Transform** node; position beside the text | Placement |
| 8 | Add a second **Merge** after the bevel; connect a new **Text** node ("Subs") | Label under the avatar |
| 9 | Set font (e.g., *San Francisco Pro Display*), size down | Typography |

### Bounce-In Size Animation
1. On the **Transform** node controlling the widget, go to frame 40.
2. Keyframe **Size = 0**.
3. +10 frames → **Size = 110 %** (overshoot).
4. +9 frames → **Size = 95 %** (settle).
5. +2–3 frames → **Size = 100 %** (final).
6. The multi-step keyframe sequence (0 → 110 → 95 → 100) creates a natural **bounce**.

![Chart at 18:56](screenshots/davinci-resolve-full-course-3-hours/frame_0029_00-18-57.png)

> **Key Rule:** A two-overshoot bounce (large → small → final) reads more "spring-like" than a single overshoot. Three or more steps feel overly bouncy in a clean UI context.

---

## Slide-Up Transform & Synchronising Multiple Elements

### Concept
A **slide-up** is a position keyframe on the Transform node: start the element below its final Y position, then move it up over 15–20 frames. Applying the same spline (**S**) gives an eased entrance.

### Execution
1. Select the widget's Transform; at frame 40, drag **Center Y** down; keyframe.
2. +15–20 frames: drag **Center Y** to its final value; keyframe.
3. Open the spline, press **S**, then drag the later keyframe upward for a decelerating ease-out.
4. **Synchronise sibling elements:**
   - Add two additional **Transform** nodes (one for each text widget).
   - Keyframe their **Center X/Y** at frame 40 (start low).
   - At frame ≈ 56, drag them up to their final positions.
   - Apply **S** on the spline for each.
5. Copy one Transform node, paste it onto the second text ("Zane Hoyer" label), adjust the final-frame Y offset so it lands in the correct row.

![Chart at 19:52](screenshots/davinci-resolve-full-course-3-hours/frame_0030_00-19-53.png)

> **Key Rule:** When multiple elements slide up simultaneously, vary the *starting* Y offsets slightly (e.g., 20 px vs 35 px) so the motion has depth rather than looking like a rigid block.

---

## Copy–Paste Workflow for Repeating Widget Groups

### Process
1. Select the **entire first widget group** (text, bevel, merge, mask, transform nodes).
2. **⌘Copy**.
3. Drag the original group out of the way.
4. **⌘V** to paste the duplicate in the same coordinate space.
5. **Hold Shift** while dragging the paste'd merge node to reposition it beside the first.
6. Edit the text string, adjust colours, and fine-tune keyframe timings as needed.

> **Key Rule:** Always paste *before* repositioning. Dragging the original out of the way first prevents node-link confusion and keeps the graph readable.

---

## Quick-Reference Cheat Sheet

| Technique | Shortcut / Node | Frames (24 fps) |
|---|---|---|
| Spline ease on keyframes | Select all → **S** | n/a |
| Stagger second element | **Option + drag** keyframe cluster | +3–5 frames |
| Insert Glow | **Shift + Space** → Glow | n/a |
| Write On reveal | Text > Write On 0→100 | 9–10 |
| Alpha fade-in | Background > Alpha 0→1 | 9–10 |
| Bounce size | Transform > Size 0→110→95→100 | 10 + 9 + 3 |
| Slide-up | Transform > Center Y | 15–20 |
| Duplicate widget group | **⌘C / ⌘V** + Shift-drag | n/a |

## Staggering Text Widget Animations in Fusion

### Concept: Sequential Entrance with Spline Keyframe Shifts

When multiple animated widgets (text + background) need to appear one after another on the timeline, you **stagger** their spline keyframes so each group starts at a later frame.

**Procedure for shifting a widget group to a later frame:**

1. Navigate to the target frame (e.g., frame 65).
2. Select the widget's **Transform** node → open the **Spline** editor.
3. Drag a selection box over all existing keyframes in that spline.
4. Hold **Option** (⌥) and drag the selected keyframes to the target frame.
5. Repeat for every sub-element: text spline, background fade spline, and the outer transform spline.

> **Key Rule:** Every sub-animation within a compound widget (transform, text, background fade) must be shifted together; leaving one behind causes that element to pop in at its original frame instead of the staggered one.

### Concept: Animating a Widget Out of the Way

Once the second widget has finished its entrance, it must slide off-screen before the third widget enters, keeping the composition clean.

**Execution steps:**

1. At the frame where the next widget begins (e.g., frame 65), keyframe the **Center X / Y** of the current widget's Transform.
2. Advance ~20 frames (e.g., to frame 85) and drag the widget to an off-screen position.
3. In the spline, press **S** to select both keyframes and drag the second keyframe to shape the slide path.
4. Open **Settings → Motion Blur** and enable it so the sliding element gets a directional blur streak.

![Chart at 21:21](screenshots/davinci-resolve-full-course-3-hours/frame_0031_00-21-22.png)

### Concept: Duplicating a Widget for a Third Entrance

| Step | Action |
|------|--------|
| 1 | Copy the fully-built widget group (Ctrl/Cmd + C). |
| 2 | Paste (Ctrl/Cmd + V) while holding **Shift** so the node snaps into the timeline. |
| 3 | Reconnect the two **Quick Bevel** wires to the new text and background nodes. |
| 4 | Shift all spline keyframes to the new start frame (e.g., frame 85) using the Option-drag method. |
| 5 | Update the text content for the new widget. |

![Chart at 22:00](screenshots/davinci-resolve-full-course-3-hours/frame_0032_00-22-01.png)

### Concept: Continuous Number-Counting Effect via Expression

To make a numeric label roll from a start value to an end value during its entrance:

1. Select the text node, **right-click → Expression**.
2. Paste the counting-expression code (provided in the course description).
3. Edit the two parameters:
   - **First number** (start): e.g., `90000`
   - **Second number** (end): e.g., `99000`
4. Delete the default **prefix** text and type `$` so the currency symbol leads the rolling number.
5. Delete the default **postfix** text.
6. Click **Apply**; the number now interpolates frame-by-frame during the animation.

> **Key Rule:** The expression drives the *value* change; the Transform keyframes you added earlier control *when* the widget is visible. Both must align in timing for the counter to read correctly.

### Concept: Final Slide-Out with Eased Spline

The last widget also needs to exit before the sequence ends:

1. At frame 85 (its entrance frame), keyframe Center X / Y.
2. At ~frame 100, drag the widget to its off-screen exit position.
3. In the spline, select the second keyframe, press **S**, and drag it to create a **fast-start** curve (eased-in at the beginning of the slide).
4. Enable **Motion Blur** in the Transform settings.

### Common Traps

- **Forgetting to shift the background-fade spline.** The fade-in/out is on a separate spline from the text transform; if not moved, the background appears on the wrong frame.
- **Not enabling Motion Blur on slide-out keyframes.** Without it the exit looks like a hard cut rather than a smooth slide.
- **Using the same frame offset for all three widgets.** Each successive widget should start after the previous one has fully slid out, otherwise elements overlap on screen.
- **Leaving the default "pre" / "post" prefix text in the expression.** These strings render literally before and after the number; delete them and substitute your own symbol (e.g., `$`).

## Animating Widget Entrances with Transform Zoom

### Keyframing a Progressive Zoom-Out

When multiple text/graphic widgets slide into frame simultaneously, a **progressive zoom-out** on the composition keeps the viewport from overflowing as new elements appear.

1. Select the parent group containing the sliding widgets.
2. Press **Shift + Space** → add a **Transform** node; hold **Shift** and drag it into the node stack.
3. Move to the frame where the first widget begins sliding up (≈ frame 65) and **keyframe the Size** value, then drag the size larger.
4. At ≈ frame 85, keyframe a further zoom-out.
5. At ≈ frame 105, keyframe one additional zoom-out step.
6. Open the **spline editor** and smooth all keyframes so the zoom decelerates naturally.

> **Key Rule:** Always smooth the spline curve after placing multiple size keyframes. A linear step between frames makes the zoom feel jerky; a smoothed spline gives a gentle, cinematic ease.

![Chart at 00:24:24](screenshots/davinci-resolve-full-course-3-hours/frame_0033_00-24-25.png)

### Scaling the Background Layer

To prevent the animated widgets from looking "stuck on top of a flat backdrop," scale the **background** element independently:

- Add a **Transform** node to the background clip and increase its **Size** value so it fills a larger portion of the frame.
- Repeat on the second background layer if multiple backdrops are stacked.

![Chart at 00:25:04](screenshots/davinci-resolve-full-course-3-hours/frame_0034_00-25-05.png)

### Profile-Picture Zoom-In Effect

A short **zoom-to-normal** on the avatar/profile circle adds depth to the first few seconds of the intro:

1. On the Transform node controlling the profile image, set **Size** to a large value (fully zoomed in) on **frame 0**.
2. At ≈ frame 20 (when the picture "lands"), keyframe **Size = 1** (100 %).
3. Smooth the spline between the two keyframes.
4. Drag the lower control handle of the spline downward to create a **fast initial deceleration**, making the zoom feel punchy but settling quickly.

> **Key Rule:** Pair the profile-picture zoom with the widget slide-up timing so both settle around frame 20. If the zoom finishes before the widgets arrive, the composition feels disjointed.

---

## Connecting Widgets with Animated Polygons

### Drawing the Polygon Path

1. On the parent group, press **Shift + Space** → add a **Polygon** node.
2. Click three times in the viewer to lay out a path that threads through all three widget positions.
3. Increase **Border Width** slightly for visibility.
4. Select individual control points and nudge them to route the line around the widgets cleanly.

### Thinning the Line with Erode / Dilate

A raw polygon border is too thick for a clean "connection wire" look:

| Step | Action |
|------|--------|
| 1 | **Shift + Space** → add an **Erode / Dilate** node after the Polygon. |
| 2 | Drag the polygon into the erode/dilate node, holding **Shift** to keep the connection. |
| 3 | **Uncheck** the "use alpha" box (top of the node). |
| 4 | Drag the lower threshold down until the line is very thin. |
| 5 | Drag the upper threshold up slightly to keep the visible portion a touch thicker. |

![Chart at 00:26:07](screenshots/davinci-resolve-full-course-3-hours/frame_0035_00-26-08.png)

### Keyframing the Connection Reveal

To make each line "draw itself" from widget to widget:

1. Select the polygon node. Move to the frame where the first connection should **start** (≈ frame 90). Drag **Length** to 0 and keyframe.
2. Move to the frame where the connection should be **complete** (≈ frame 130). Drag **Length** to its maximum and keyframe.
3. If a stray keyframe appears on the wrong frame, right-click it in the spline editor and choose **Un-keyframe**.
4. Repeat on the remaining two polygons. For symmetry, you can **copy-paste** the keyframed polygon and reposition via Transform (use **Flip** in Transform to mirror the path for the opposite side).

### Duplicating Connections with Merge Nodes

- Add a **Merge** node, **Copy** the existing polygon + erode/dilate chain, **Paste** it into the merge, and connect.
- For the second connection, add another Merge, paste the same chain, and attach a **Transform** with a horizontal **Flip** so the line mirrors to the other side.
- Delete any redundant middle node in the chain if it duplicates a segment.

![Chart at 00:27:12](screenshots/davinci-resolve-full-course-3-hours/frame_0036_00-27-13.png)

> **Key Rule:** After wiring all three polygon connections through separate merge branches, scrub the entire timeline. If any line looks wobbly, go back to the **Transform spline** for that polygon and re-smooth the keyframes.

---

## Starting a New Fusion Composition (Text Layer)

To add a standalone text element outside the widget group:

1. In the **Edit** timeline, go to **Effects** and drag a **Fusion Composition** clip onto the track.
2. Open the **Fusion** tab. Drag a **Background** node and connect it to the **Media Out**. Leave the background black for now.
3. Press **Shift + Space** → add a **Merge** node.
4. Drag a **Text** node and connect it onto the Merge node's top input.
5. Type the desired text in the Text node's inspector.

![Chart at 00:27:48](screenshots/davinci-resolve-full-course-3-hours/frame_0037_00-27-49.png)

This sets up a clean two-layer composition (background + text) ready for further transforms, keyframes, or additional Fusion nodes in subsequent sections.

## Gradient Background Setup in Fusion

### Connecting the Text Node
- Ensure the **Text node** is connected to the **Green Output** before proceeding.
- Navigate to **Shading → Gradient** and click twice to expose four gradient color stops.

### Configuring the Gradient Colors
1. **Stop 1 (top):** Deep blue
2. **Stop 2:** Lighter, softer blue
3. **Stop 3:** Slight light orange
4. **Stop 4 (bottom):** Darker orange

> ![Chart at 28:20](screenshots/davinci-resolve-full-course-3-hours/frame_0038_00-28-21.png)

- After placing the four color stops, fine-tune each by dragging the color swatches to the exact hue/saturation desired.

### Creating a Diagonal Gradient
- Open **Mapping → Level → Line**.
- **Rotate the Mapping Angle** to tilt the gradient from a vertical to a diagonal orientation.

> ![Chart at 28:53](screenshots/davinci-resolve-full-course-3-hours/frame_0039_00-28-54.png)

> **Key Rule:** The Mapping Angle determines the axis along which the four gradient stops are interpolated. Rotating it by ~45° produces a corner-to-corner diagonal sweep.

---

## Animating Text with the Transform Node

### Adding the Transform
- With the text node selected, press **Shift + Space** and search for a **Transform node**. Connect it in the node graph.

### Bounce Effect (Keyframe Sequence)
1. **Frame 1:** Drag the text fully off-screen downward. Keyframe **X Position** and **Y Position**.
2. **Frame ~17:** Drag the text to the vertical center of the frame.
3. **Frame ~10:** Drag the text slightly *above* center. This overshoot creates the **bounce** feel.
4. **Frame 1 (same pass):** Keyframe the **Angle** parameter.
5. **Frame ~15:** Rotate the angle back to **0°**. The text spins into place.
6. **Frame ~20:** Re-keyframe X/Y.
7. **~10 frames later:** Drag the text downward so it falls off-screen.

> ![Chart at 29:20](screenshots/davinci-resolve-full-course-3-hours/frame_0040_00-29-21.png)

Result: text rises with a bounce, settles, then drops.

### Motion Blur on the Text
- Select the **Settings** tab of the Transform node.
- Enable **Motion Blur** and set **Sample Count to 4**.

### Size Keyframing for Scale Emphasis
- On the same Transform node, keyframe the **Size** parameter:
  - At the peak of the bounce (text at highest point), **increase** the size.
  - On the final falling frame, **decrease** the size.
- Effect: the text appears to grow as it rises and shrink as it falls, adding a sense of perspective.

> 

---

## Animated B-Spline Line (Drawing Stroke Effect)

### Creating the Spline Path
1. Select the **Merge** node, press **Shift + Space**, and add a second **Merge** node.
2. Press **Shift + Space** again and search for a **B-Spline** node. Connect it to the new Merge.
3. On **Frame 1**, click and drag in the viewer to plot the spline points (e.g., start top, curve through the middle, end bottom). This defines the **path** the line will trace.

> 

### Controlling the Stroke
- **Uncheck "Solid"** on the B-Spline so the shape becomes an open stroke rather than a filled shape.
- Increase **Border Width** to the desired line thickness.

### Keyframing the Reveal
1. **Frame 1 (or start of clip):** Set **Position** (the 0–1 progress parameter) to **0**. Keyframe it.
2. **~25 frames later:** Set **Position** to **1**. Keyframe it.
3. Go to the **Length** parameter and reduce it so the visible portion of the stroke is shorter than the full path.

> 

The line now draws itself along the spline path over the timed interval.

### Smoothing the Stroke
- Open **Settings** on the B-Spline node.
- Enable **Motion Blur** with the following values:

| Parameter | Value |
|-----------|-------|
| Quality | ~10 |
| Shutter | 1400 |
| Sample Spread | 2.5 |

> ![Chart at 31:01](screenshots/davinci-resolve-full-course-3-hours/frame_0041_00-31-02.png)

> **Key Rule:** A high shutter value (1400) combined with moderate sample spread produces a soft, pencil-like motion trail that hides the discrete keyframe steps, making the drawing motion appear fluid.

---

## Background Color Transition (White Fade-In)

### Node Setup
1. Select the Merge node, add **another Merge node** via Shift + Space.
2. Drag in a **Background** node and connect it to this Merge.
3. Set the background color to **white**.

### Alpha Keyframing
1. Drag the **Alpha** of the white background to **0** (fully transparent).
2. At the exact frame the text begins its falling motion, **keyframe Alpha = 0**.
3. ~10 frames later, **keyframe Alpha = 1** (fully opaque white).

> ![Chart at 31:53](screenshots/davinci-resolve-full-course-3-hours/frame_0042_00-31-54.png)

> **Key Rule:** Timing the white fade to the *start* of the text drop (not the end) makes the background transition feel like a natural "reset" rather than a separate cut.

---

## Layering Additional Images (Drop-Down)

- At roughly **Frame 22** (after the text has settled and the background has transitioned):
  1. Select the current Merge node → **Shift + Space** → add a new **Merge**.
  2. Drag in the first image asset and connect it to the new Merge.
  3. Repeat for each additional image, layering them so they drop in sequence.

- Each image should receive its own **Transform** node with position keyframes to control its individual drop timing, creating a staggered reveal.

> **Key Rule:** Stagger image drops by 4–8 frames each to avoid all assets appearing simultaneously; the offset keeps the composite visually dynamic and readable.

## Animating Emoji Drop-In Elements (Transform + Spline)

### Concept
This section demonstrates how to build a **sequential drop-in animation** for three emoji images (created externally in Canva using `emojis.sh` assets) inside DaVinci Resolve's Fusion page. Each emoji drops from above the frame, decelerates into center, and the three animations are staggered by **2 frames** for a cascading effect. A subtle **drop shadow** and **motion blur** add depth.

### Step-by-Step Execution

1. **Import & Connect**
   - Open the emoji image in the Media panel.
   - Drag it into the Fusion timeline and connect it to the **green output** (Merge or directly to Output).
   - All images are provided in the course's asset pack.

2. **Add a Transform Node**
   - Select the image node → **Shift + Space** → add a **Transform** node.
   - Size the image down to the desired display scale.
   - Drag the node into position on the composition.

   `![Chart at 32:29](screenshots/davinci-resolve-full-course-3-hours/frame_0043_00-32-30.png)`

3. **Keyframe the XY Position (Drop-In)**
   - Move to **frame 22** (the start of the visible animation window).
   - With the cursor over the **X / Y position** field, press the keyframe button to create the first keyframe (element sits above the frame).
   - Advance roughly **20 frames**.
   - Keyframe again and drag Y to **0.5** (vertical center of the frame).
   - The element now drops from above into the middle of the frame over ~20 frames.

   `![Chart at 32:37](screenshots/davinci-resolve-full-course-3-hours/frame_0044_00-32-38.png)`

4. **Shape the Easing in the Spline Editor**
   - Open the **Spline** tab (bottom of the timeline panel).
   - Click the Transform node's spline, select a **box** over the keyframes, press **S** to activate spline-editing mode.
   - Drag the upper control handle **upward** so the curve starts **fast** and ends **slow** (ease-out feel).

   `![Chart at 32:52](screenshots/davinci-resolve-full-course-3-hours/frame_0045_00-32-53.png)`

5. **Add Motion Blur**
   - Select the Transform node → **Settings** tab.
   - Check **Motion Blur** and set the value to approximately **4** for a natural trailing blur during the drop.

   ``

6. **Add a Subtle Drop Shadow**
   - Select the **Media In** node (the image source) → **Shift + Space** → add a **Drop Shadow** node.
   - Key settings:
     - **Drop Distance** → low (just a few pixels).
     - **Shadow Strength** → very low (subtle).
     - **Blur** → increase slightly for softness.
   - Result: a faint shadow beneath the floating emoji, giving it depth without looking heavy.

   ``

### Staggering the Sequence (2-Frame Offset)

To animate the second and third emojis with a **cascading effect**, the instructor uses a copy-paste workflow:

| Step | Action | Detail |
|------|--------|--------|
| 1 | Select the entire node group (image + Transform + Shadow + Spline) | — |
| 2 | **Ctrl / Cmd + C** → **Ctrl / Cmd + V** | Pastes a duplicate into the Fusion tree |
| 3 | Hold **Shift** and drag the new group into the timeline | Places it alongside the first |
| 4 | On the **second** Transform node, go to the **end keyframe** (frame 40) and shift **X** to **2.5** (right of center) | Positions the emoji in its column |
| 5 | Go to the **first keyframe** and set **X back to 0.5** (center) | Ensures the drop starts from the same horizontal origin |
| 6 | **Swap the image**: delete the old Media In, drag in the second emoji, reconnect | — |
| 7 | In the **Spline** panel, uncheck the last Transform's spline, select the new Transform 2 spline, box-select the keyframes, and **drag them 2 frames to the right** | Creates the 2-frame stagger |

   `![Chart at 34:18](screenshots/davinci-resolve-full-course-3-hours/frame_0046_00-34-19.png)`

> **Key Rule:** When offsetting animations via the Spline panel, **uncheck the previous transform's spline** before selecting the new one. Otherwise the old spline stays active and the shift will move both sets of keyframes simultaneously.

Repeat the identical process for the **third** emoji (shift X to the third column position, paste the same X value into the first keyframe, swap the image, offset the spline by another 2 frames).

### Animating "Available" Badge Buttons

After the three emojis are in place, a series of small **rounded-rectangle badges** (labeled "DJ Available", etc.) are animated to pop out from behind the top of each emoji column.

1. **Reposition the emoji group**
   - Select all three Transform nodes and **drag them right** so the badges will sit behind them.

2. **Add a Merge Node for the Badge Layer**
   - Select the existing Merge node → **Shift + Space** → insert a **new Merge node** above it.

3. **Create the Badge Shape**
   - Drag a **Background** node into the composition.
   - Connect it to the new Merge node.
   - In the Background node's settings, increase **Corner Radius**, **Width**, and **Height** to form a rounded pill shape.

4. **Add a Transform to the Badge**
   - Select the Background node → **Shift + Space** → add a **Transform** node.
   - Drag the badge **behind** (below in the merge stack) the first emoji so it peeks out.
   - Adjust the **Width** slightly narrower than the emoji for a clean look.

5. **Match the Color**
   - Select the Background node → use the **Color Picker** to sample the exact same color as the emoji's accent.

6. **Keyframe the Fade-In**
   - Because the badge is always present in the tree, it must be **keyframed in**:
     - Move to **frame 37** → keyframe the **Color** (or opacity via a Color Corrector).
     - Advance **1 frame** → keyframe again with full opacity.
     - Return to the **first frame** of the sequence and set the color to **transparent / black** (or opacity 0).
   - The badge now fades in in sync with the corresponding emoji drop.

   `![Chart at 36:13](screenshots/davinci-resolve-full-course-3-hours/frame_0047_00-36-14.png)`

### Common Traps & Tips

- **Spline selection conflict:** Forgetting to uncheck the previous transform's spline before editing the next one will shift keyframes on the wrong animation.
- **X-axis consistency:** When pasting a new Transform, always copy the **final X value** and paste it into the **first keyframe's X**. If you forget, the emoji will slide horizontally instead of dropping straight down.
- **2-frame offset timing:** Counting frames manually is easy to miscount. Use the Spline panel's box-select-and-drag method: highlight the existing spline, then physically drag it exactly **2 tick marks** right. The visual grid makes the offset obvious.
- **Motion blur value:** A value of **4** is a starting point; if the drop speed is very fast you may need to push it to **6–8**. Too high and the emoji smears past recognizability.
- **Drop shadow subtlety:** Keep **strength very low** and **blur moderate**. A harsh shadow on a floating emoji looks artificial; a whisper of shadow grounds it.

### Quick-Reference Node Stack (per Emoji Column)

```
Output
 └── Merge (final)
      ├── Merge (badge layer)
      │    ├── Badge (Background → Transform)
      │    └── Emoji (Media In → Drop Shadow → Transform → Spline)
      └── (repeat for columns 2 & 3)
```

> **Key Rule:** Build one column completely (image + shadow + transform + spline + offset), then **copy the entire sub-graph** and swap only the image and X-offset. This guarantees identical easing and timing across all three emojis.

## Animating Text & UI Elements in the Fusion Page

### Placing a Transform Node for Position Animation

To animate a background shape (or button) vertically on screen:

1. **Drag the element** down the timeline to where it appears in the sequence.
2. **Add a Transform node** and position it in the node tree so it sits *behind* the relevant input.
3. Navigate to the first frame where the element is visible (≈ frame 37–38) and **keyframe Center X and Center Y** on the Transform node.
4. Jump to the target end frame (≈ frame 62) and **keyframe again**.
5. Go to the midpoint (≈ frame 50) and **drag the Center Y value** to shift the element up or down, producing a rise-and-fall motion.

> **Key Rule:** Always set your keyframes at the *start*, *midpoint*, and *end* of the movement so the spline has enough control points to shape the curve.

### Shaping the Motion with Spline Handles

The default linear keyframes produce a "short" or flat-looking bounce. To create a **fast-up → hold → fast-down** curve:

1. Open the **Spline page** (F5).
2. **Unselect every node** except the specific Transform node controlling the button (e.g., *Transform 3*). This isolates its curve so you don't accidentally edit unrelated splines.
3. Select all its keyframe points and press **S** to enter spline-edit mode.
4. **Drag the points outward** slightly to give the curve more room.
5. **Twist the tangent handles**:
   - Middle keyframe: twist handles so the curve flattens (the "hold" region).
   - Start keyframe: twist so the incoming slope is steep (fast rise).
   - End keyframe: twist so the outgoing slope is steep (fast drop).
6. Nudge the middle point **up** a few pixels and the outer points **down** to exaggerate the contrast.

The result: the element snaps up quickly, lingers briefly, then drops quickly.

### Adding Animated Text via Merge + Elastic Follower

To make a text label ride the same animation without re-keying:

1. **Select the Background node**, press **Shift + Space**, and add a **Merge node**.
2. Add a **Transform node** and connect it *into* the Merge input.
3. Press **Shift + Space** again, search for **PJT**, and add an **Elastic Follower** effect.
4. Connect the Elastic Follower's **yellow output** into the Transform node. Everything fed into that Transform now inherits the keyframed motion.
5. **Size the text down** to fit the button area and type the label (e.g., *"Available"*).
6. The text will animate from frame 1 by default. To delay it:
   - Open the Spline page.
   - Uncheck *Transform 3* (the button's spline) so only the text's spline (*Text 1* / *Transform 3_1*) is visible.
   - **Drag a selection box** over all the text keyframes and **shift the entire group** to frame 40.

> **Key Rule:** Connecting an effect (or any node) *into* a Transform that already has keyframes causes the effect to follow the same positional path. You do not need to re-key the text.

![Chart at 38:30](screenshots/davinci-resolve-full-course-3-hours/frame_0048_00-38-31.png)

### Staggering Multiple Elements with Copy-Paste

Once the first animated pair (button + text) is working, duplicate the pattern for additional elements:

| Step | Action |
|------|--------|
| 1 | Drag existing nodes aside to make room on the timeline. |
| 2 | **Copy** the node group (Transform + Merge + Elastic Follower + Background). |
| 3 | **Paste** while holding **Shift** to snap onto the timeline at the next slot. |
| 4 | Select the new Transform node; at the **midpoint frame**, drag **Center X to 0.5** (or the X value of the second image). Copy that value. |
| 5 | Paste the value at the **start** and **end** keyframes of Center X so the element tracks horizontally. |
| 6 | **Change the color**: select the new Background node → **Color** tab → use the **Color Picker** to match the target swatch. |
| 7. **Stagger the timing**: in the Spline page, uncheck all splines except the new pair (*Text 1_1*, *Transform 3_1*). Drag their keyframes so the start lands around the **halfway point** of the first animation (≈ frame 40), creating a 1 → 2 → 3 cascade. |
| 8. **Repeat for a third element**: copy the second group, paste with Shift, set Center X to the third image's position, change the color, and offset its spline start one step later. |

![Chart at 39:43](screenshots/davinci-resolve-full-course-3-hours/frame_0049_00-39-44.png)

### Quick-Reference Checklist

- **Isolate splines** – Uncheck every Transform/Text spline except the one you are editing; this prevents accidental shifts to other elements.
- **Copy-paste with Shift** – Snaps the pasted nodes to a clean position on the node graph.
- **Center X = 0.5** – A useful default when the target images are arranged side-by-side on a 1080p timeline; it places the element horizontally centered.
- **Stagger by ~half the duration** – For a 3-element cascade, offset each element's keyframe block by roughly ½ of the total animation length so they overlap but don't collide.
- **Color per element** – Always re-pick the Background color after pasting; the copied node retains the original swatch.

> **Key Rule:** If the animation feels "flat," the problem is almost always the **spline shape**, not the keyframe positions. Go to the Spline page and reshape the tangent handles before adding more keyframes.

## Spline Node Selection & Element Staging

### Selecting the Correct Transform Node for Animation

Before animating a group of elements (e.g., three dropping buttons), you must isolate the correct **spline keyframes** so only the intended animation is affected.

1. Select the **Transform** node governing the group.
2. Open the **Spline** editor (the keyframe lane at the bottom of the Fusion timeline).
3. **Uncheck** all keyframes you do *not* want to move (the last two previously added keyframes plus the background keyframes).
4. The remaining active keyframes represent only the elements you intend to reposition.
5. **Zoom out** on the spline, **box-select** all remaining keyframes, then **drag** them to the new start frame.

> **Key Rule:** Always uncheck unrelated keyframes in the Spline editor before moving a group. Dragging an unchecked keyframe has no effect, but an accidentally checked one will shift the entire animation.

### Staging the Widget Entrance Frame

The widget (background panel) must appear **behind** the dropping buttons and **exactly when** the third button reaches centre frame.

- Determine the trigger frame by watching the button animation: the widget enters at the frame where button 3 is centred → **Frame 85**.
- The widget's opacity (alpha) animates from 0 → 1 over approximately **10 frames** (85 → 95).

---

## Building the Widget Background Panel

### Layering with Merge Nodes

Because the widget must sit *behind* the buttons, it is inserted via a **new Merge node** placed below the existing stack:

1. Select the current top merge node.
2. Press **Shift + Space** → choose **Merge** (a new merge is added *above* the selection).
3. Drag in a **Background** node and connect it to the new merge.

### Styling the Panel

| Parameter | Setting / Action |
|---|---|
| Shape | Box (default background) |
| Corner radius | Increased for a rounded-rectangle look |
| Height / Width | Slightly enlarged to frame the buttons |
| Fill | **Gradient** – four shades of grey (dark → light) |
| Position | Add a **Transform** node below; nudge the panel down a small distance |

### Keyframing the Fade-In

1. With the background selected, go to **Frame 85**.
2. **Keyframe all position values** (this locks the start position).
3. Advance **~10 frames** (to frame 95) and keyframe positions again.
4. Return to **Frame 85**: drag the **alpha (opacity) output** of every node to **0**.
5. At **Frame 95**: the alpha is already at **1** (fully visible).

Result: the panel fades in smoothly over 10 frames, fully opaque by frame 95.

![Chart at 41:22](screenshots/davinci-resolve-full-course-3-hours/frame_0050_00-41-23.png)

---

## Adding the Call-to-Action Button

### Construction Steps

1. Select the widget merge node → **Shift + Space** → **Merge** (new layer on top).
2. Drag in a second **Background** node; set its colour to **blue**.
3. On the background's rectangle shape:
   - Increase **corner radius**
   - Reduce **width** and **height** substantially (pill-shaped button)
4. Add a **Transform** node and nudge the button down to centre it within the panel.

### Scaling Animation (Pop-In)

1. Go to **Frame 85** (same frame the widget begins fading in).
2. On the button's Transform node, **keyframe the size** and drag both scale values to **0** (invisible).
3. Advance **~10 frames**; **keyframe size** back to **100 %** (full size).

> **Key Rule:** The button's scale keyframes must align with the widget's fade-in frames so the button "pops" into view as the panel becomes opaque.

---

## Spline Easing – Fast Start, Slow End

After the pop-in keyframes are in place, the default linear interpolation makes the button snap in too abruptly.

1. Open the **Spline** editor.
2. **Uncheck** every keyframe lane except **Transform 6** (the button's scale).
3. **Box-select** the two button keyframes.
4. Press **S** (shortcut to select the keyframes on the spline lane).
5. **Drag the upper keyframe upward** on the spline, creating an **ease-out curve**:
   - The animation accelerates quickly at the start (fast).
   - It decelerates as it approaches full size (slow / smooth landing).

This is the standard **cubic / spline ease-out** curve used for most UI pop-in animations.

---

## Text Animation with an Elastic Follower

### Adding the Text

1. Select the topmost merge node → **Shift + Space** → **Merge**.
2. Drag in a **PJ T Elastic Follower** node (a preset text-effect node in Fusion) and connect it to the merge.
3. Press **Shift + Space** → add a **Transform** node; **scale down** the text to fit the button area.
4. In the text node, type e.g. **"Book Now!"**.
5. Apply typography settings:
   - Font: **Apple** family
   - Weight: **Semi-Bold**
   - Size: reduced slightly
6. Use the Transform node to **position** the text where it should rest (centred on the button).

### Timing the Text Entry

The text should begin its elastic wobble **exactly when the button starts to appear** (frame 85 region).

1. In the **Spline** editor, **uncheck Transform 6** (the button's scale lane) so only the text's elastic keyframes remain visible.
2. **Box-select** the text keyframes and **drag** them to the target start frame.
3. The elastic follower now animates in sync with the button's pop-in.

---

## Placing an Adjustment Clip on the Edit Timeline

After the Fusion composition is assembled, the final polish step happens back on the **Edit** page:

1. Switch to the **Edit** tab.
2. Open the **Effects** panel (top-left) → drag an **Adjustment Clip** over the relevant portion of the timeline (from the frame where the "Hello" greeting reaches its target).
3. The adjustment clip carries timeline-level colour / LUT / grade changes across all underlying clips in that range.

> **Key Rule:** An adjustment clip is a *null* layer. It carries no footage of its own; every node you attach to it (Colour, Light Dome, etc.) affects all clips beneath it simultaneously. Use it for scene-wide grading rather than per-clip tweaks.

![Chart at 44:25](screenshots/davinci-resolve-full-course-3-hours/frame_0051_00-44-26.png)

---

## Quick-Reference: Fusion Node Stack for This Widget Sequence

```
Merge (top – text)
 ├─ PJ T Elastic Follower  →  Transform (scale / position)
 ├─ Background (blue button)  →  Transform (scale keyframes + position)
Merge (widget layer)
 └─ Background (grey gradient panel)  →  Transform (position + alpha keyframes)
Merge (button drop group)
 ├─ Transform (spline – three dropping buttons)
 └─ [three button shapes]
Background (main scene background)
```

### Common Traps

| Mistake | Symptom | Fix |
|---|---|---|
| Forgetting to uncheck unrelated keyframes in Spline | Moving one element shifts the entire scene | Always tick/uncheck lanes before box-selecting |
| Widget placed *above* buttons in merge stack | Buttons hidden behind the panel | Insert the widget merge *below* the button merge in the stack |
| Alpha keyframed at frame 1 instead of frame 85 | Panel visible from the start of the comp | Confirm the current playhead frame before setting each keyframe |
| Linear spline on the button pop-in | Button snaps in with no smoothness | Apply the S-select + upward drag to create an ease-out curve |
| Elastic follower keyframes misaligned | Text bounces before or after the button appears | Drag the text's spline keyframes to match the button's scale start frame |

## Keyframing a Zoom Animation on Text

### Concept

To create a "breathe" effect on a text element, you keyframe the **Zoom** parameter at specific points in the timeline, then apply easing to smooth the transitions between keyframes.

### Execution Steps

1. **Set the starting keyframe** – Place the playhead at the frame where the text begins to appear. Open the **Zoom** parameter and set it to approximately **1.5** (slightly zoomed in).
2. **Keyframe the peak** – A few frames later (when the text is fully visible), keyframe the zoom back to **1.0** (neutral).
3. **Add a second zoom-in pulse** – A few more frames later, keyframe the zoom up again (e.g., to ~1.2) to create a second "pop."
4. **Return to neutral** – A couple of frames after the second pulse, keyframe the zoom back to **1.0**.
5. **Apply easing** – Open the **Keyframes** tab, select the keyframe dropdown, drag a box around all the keyframes you just created, and choose **Ease In / Ease Out**. This replaces the linear (robotic) interpolation with a smooth, natural-looking motion curve.

> **Key Rule:** Always apply *Ease In / Out* after placing your keyframes. Without it, zoom transitions snap abruptly and look unnatural.

![Chart at 44:36](screenshots/davinci-resolve-full-course-3-hours/frame_0052_00-44-37.png)

---

## Creating a Fusion Composition for Animated Widgets

### Setting Up the Node Graph

1. **Add a Fusion Composition clip** – Go to **Effects** → drag a *Fusion Composition* onto the timeline.
2. **Open the Fusion tab** and build the base graph:
   - Add a **Background** node and connect it to **Media Out**.
   - Turn down the **Alpha** on that Background node so it doesn't fully obscure the underlying footage.
3. **Add a second layer:**
   - Press **Shift + Space** → add a **Merge** node.
   - Add another **Background** node for the widget body.

### Styling the Widget Body

- Select the second Background node → switch its fill to a **Gradient** (a lighter grey on one end, a darker grey/black on the other).
- Increase the **Corner Radius** for rounded edges.
- Reduce the **Width** so the shape is a vertical rectangle (widget-like).
- Lower the **Alpha** on the darker-grey side of the gradient to make it semi-transparent.

![Chart at 45:55](screenshots/davinci-resolve-full-course-3-hours/frame_0053_00-45-56.png)

### Adding Depth: Transform + Drop Shadow

1. **Shift + Space** → add a **Transform** node between the Background and the Merge.
2. **Shift + Space** → add a **Drop Shadow** node.
   - Turn down **Strength** and turn up **Blur** for a soft, subtle shadow.
3. Use the Transform node to **scale the widget down** so it fits the composition.

![Chart at 46:12](screenshots/davinci-resolve-full-course-3-hours/frame_0054_00-46-13.png)

### Keyframing the Height (Squish / Pop Animation)

1. Select the rectangle node and open the **Spline / Keyframes** editor.
2. **Keyframe the Height** parameter in four beats:
   - Frame A – set height to a low value (widget is "flat").
   - ~7–8 frames later – increase height **past** the target (overshoot).
   - ~7–8 frames later – bring height **below** the target (undershoot, e.g., 0.5).
   - A couple of frames later – settle back to **0.5** (final square proportion).
3. In the **Spline** view, smooth the last keyframe's curve so the final settle looks gentle rather than abrupt.

> **Key Rule:** The overshoot-and-undershoot pattern (small → big → small → settle) mimics a springy, organic "pop" that reads far better than a linear grow.

![Chart at 46:49](screenshots/davinci-resolve-full-course-3-hours/frame_0055_00-46-50.png)

---

## Duplicating Widgets in the Timeline

1. Select the finished widget node group → **Cmd/Ctrl + C** (copy) → **Cmd/Ctrl + V** (paste) while holding **Shift**.
2. Drag the pasted instance to the desired position in the composition.
3. Repeat to create a **three-widget row**, spacing them evenly for breathing room.

![Chart at 47:26](screenshots/davinci-resolve-full-course-3-hours/frame_0056_00-47-27.png)

---

## Clipping Mask: Hiding Overflow with a Corner-Gradient Mask

### Concept

A **clipping mask** built from a Background node with a *Four-Corner Gradient* alpha map causes any content fed into the Merge to **fade out at the widget's edges**, preventing elements from visually spilling outside the rounded rectangle.

### Setup

1. Select the widget's Background node and **turn Alpha back to full**.
2. Set the fill to a **Four-Corner Gradient** (colour choice is irrelevant; only the alpha matters).
3. Wire the nodes:
   - Background (gradient) → **Blue input** of a new **Merge** node.
   - Widget content (e.g., a music-note icon) → **Green input** of that Merge.
   - The Merge output feeds the rest of the composition.

### Execution

- Add a **Transform** node on the content layer and **scale it down** so it sits inside the widget.
- Any new element you add: connect its output to the **Blue input** of the merge. The corner-gradient alpha will automatically clip it at the rectangle's boundary.

### Staggering the Widgets' Entry

To make the three widgets appear one after another:

1. In the **Spline** editor, select the middle widget's keyframe track.
2. Move **all** of its keyframes **3 frames later** than the first widget.
3. Do the same for the third widget, adding **another 3-frame offset** on top.

> **Key Rule:** Stagger by a small, consistent interval (3–4 frames) so the cascade reads as a single choreographed sequence rather than three separate clips.

---

## Quick Reference: Node Wiring Summary

| Node | Role in the Graph |
|---|---|
| Background #1 | Full-bleed backdrop (alpha lowered) |
| Background #2 (gradient, rounded) | Widget body |
| Drop Shadow | Soft shadow behind the widget |
| Transform | Scales / positions the widget or its contents |
| Merge (Green) | Composites widget content *over* the body |
| Merge (Blue) | Receives the corner-gradient mask for clipping |
| Background #3 (4-corner gradient) | Alpha mask that clips content at edges |

![Chart at 48:04](screenshots/davinci-resolve-full-course-3-hours/frame_0057_00-48-05.png)

## Building an Animated Music-Player Widget in Fusion

### Color Keyframing & Alpha Fading

The widget's color transitions are built by **keyframing** multiple color values at fixed intervals and then lowering the **Alpha Output** at the first keyframe so the element fades in.

**Procedure:**

1. Select the color node and drag copies so each is spaced **3 frames** apart on the timeline.
2. Move to the background (frame 1), step forward 3 frames, and **keyframe all color parameters**.
3. Step another 3 frames and keyframe the colors again.
4. Return to the **first keyframe** and drag every **Alpha Output** value down (toward 0) so the element starts transparent and fades in.

> **Key Rule:** Alpha outputs must be aligned across all keyframes at the same level; misaligned alphas produce unwanted color tinting in the composite.

---

### Merge-Node Hierarchy & Masking

Each visual layer of the widget is composited through a chain of **Merge nodes**. A **Rectangle Mask** is connected to the **blue (mask) input** of the merge so that the image is clipped to a defined rectangular area.

**Connection logic:**

| Input | Node / Control | Purpose |
|---|---|---|
| Merge – Image (top) | Background / Album cover / Button graphic | Main visible layer |
| Merge – Background (bottom) | Next layer down | Fallback when top has transparency |
| Merge – Mask (blue) | Rectangle Mask output | Clips the top layer to a shape |
| Transform (between source & merge) | Size / Position controls | Scales and offsets the layer |

**Steps for adding a masked layer:**

1. `Shift + Space` → add a **Merge** node.
2. Drag in the image (e.g., album cover), connect it to the merge's image input.
3. Add a **Transform** node between the image and the merge; scale the image down to fit.
4. Select the **Rectangle Mask** output and drag it to the merge's **blue (mask) input**. The image now appears clipped; if it disappears entirely, the mask region does not overlap the image—reposition via the Transform node.

![Chart at 49:39](screenshots/davinci-resolve-full-course-3-hours/frame_0058_00-49-40.png)

**Corner-radius & sizing tweaks on the mask:**

- Drag the **corner radius** to its maximum value for a fully rounded rectangle.
- Reduce **width** and **height** to create a pill-shaped button outline.
- Add a **Transform** node to the background layer to reposition it near the bottom of the widget.
- Set the background color to **white**; lower all alpha outputs and verify they are **evenly aligned**.

---

### Grouped Button Assembly (Merged Transform)

To make a button's graphic and its label move as a single unit, the speaker uses an **intermediate merge node** rather than connecting the label directly to the outer merge.

> **Key Rule:** Connect child elements (icon + text) to a **dedicated merge**, then apply one **Transform** node to that merge. Any move/scale of the parent transform propagates to every child inside the group.

**Steps:**

1. Select the background (white pill shape) → `Shift + Space` → add a **Merge**.
2. Connect the **play-button graphic** into that merge, add a **Transform**, and scale it down.
3. The reason this merge sits *inside* the background (rather than at the top level) is so the button graphic and its label are **both children of the same Transform**, keeping them locked together.

---

### Text Nodes & Font Styling

Two text elements are added:

| Text | Font | Weight | Role |
|---|---|---|---|
| "Play" | San Francisco Pro Display | Semi-Bold | Button label |
| "Fake Love" | San Francisco Pro Display | Medium | Song title |

**Setup for each text element:**

1. `Shift + Space` → search **PJT** (or **Text**) → add a **Text** node.
2. Type the desired string in the text field.
3. Change the font and weight in the text node's inspector.
4. Add a **Transform** node; scale the text down and position it via the 2D XY controls.
5. Connect the **Rectangle Mask** output to the merge's **blue input** so the text is clipped to the widget's shape.

![Chart at 51:15](screenshots/davinci-resolve-full-course-3-hours/frame_0059_00-51-16.png)

---

### Delaying Text Appearance via Spline Edit

To make the "Play" label appear later than the other elements:

1. Go to **frame 6** (1-2-3-1-2-3 frames ahead of the start).
2. Open the **Spline editor** and **uncheck all parameter tracks** except the text's XY position.
3. Select the keyframe handle and **drag it to frame 6**.
4. The text now fades/slides in at frame 6 instead of frame 0.

---

### Animate-All Keyframe Pass (XY Position)

The final animation sweep moves the **Apple Music logo** horizontally across the widget:

1. Go to **frame 3**; select the first **Transform** node (the logo).
2. **Keyframe the XY Position** (click the stop-watch or right-click → Keyframe).
3. Drag the **X value** to the starting offset.
4. Advance to the frame where the first sub-animation peaks; drag X toward the **center**.
5. Advance to the frame where the second sub-animation ends; drag X back to the **end position**.
6. The logo now travels left → center → right in sync with the underlying color pulses.

![Chart at 52:34](screenshots/davinci-resolve-full-course-3-hours/frame_0060_00-52-35.png)

---

### Quick-Reference Node Stack (Bottom → Top)

```
Background (white, low alpha)
  └─ Merge #1
       ├─ Image: Background
       └─ Mask:  Rectangle Mask (full widget clip)

Merge #2
  ├─ Image: Album Cover → Transform (scaled)
  ├─ Background: (from Merge #1)
  └─ Mask:  Rectangle Mask (button region)

Merge #3  (button group – one Transform controls both)
  ├─ Image: Play-button graphic → Transform
  ├─ Background: (from Merge #2)
  └─ Mask:  Rectangle Mask

Merge #4
  ├─ Image: "Fake Love" text → Transform
  ├─ Background: (from Merge #3)
  └─ Mask:  Rectangle Mask

Merge #5
  ├─ Image: "Play" text → Transform  (starts at frame 6)
  └─ Background: (from Merge #4)
```

> **Common Trap:** If a newly connected image "disappears" after plugging the mask, the mask's rectangular region does not overlap the image's current Transform position. Nudge the Transform's XY until the two intersect.

> **Common Trap:** Misaligned alpha outputs across keyframes tint the composite with a uniform color. Always line up alpha values at every keyframe before rendering.

## Motion Blur on Animated Widgets

### Enabling Motion Blur
Motion blur adds a streaking effect to fast-moving objects, making animations feel physically grounded rather than "stepped."

**Procedure:**
1. Select the animated node (e.g., a Transform node controlling a widget).
2. Open **Select → Settings** (or right-click the node).
3. Tick **Motion Blur** and raise the **Quality** slider to a higher value for a cleaner streak.
4. Repeat for every animated element in the composition.

> **Key Rule:** Apply motion blur to *all* nodes that have position or rotation keyframes. Forgetting one creates a visual inconsistency where only some elements streak during fast movement.

![Chart at 53:16](screenshots/davinci-resolve-full-course-3-hours/frame_0061_00-53-17.png)

---

## Bounce / Elastic Position Animation via Keyframes

### Concept
A "bounce" animation mimics a physical object dropping and rebounding. In Fusion you build it by keyframing **X/Y Position** on a Transform node at multiple points, following the widget's own motion so the counter-element appears to react.

### Identification Criteria – What You're Animating
- The **Transform node** that controls the widget's on-screen position.
- The **source widget** (e.g., a bar graph, a floating panel) that is already animating independently.

### Execution – Step-by-Step Keyframing

| Frame(s) | Action | Purpose |
|----------|--------|---------|
| Frame 1 | Drag element to its **highest** point; keyframe X/Y | Starting offset |
| Frame ~7 | Drag element **down** to lowest point; keyframe | First "drop" |
| Frame ~7 (next) | Drag element **up** again; keyframe | Bounce peak |
| Frame ~14 | Drag element **down** fully; keyframe | Final settle |

The timing is matched to the *source widget's* animation so the two stay in sync.

### Smoothing with Spline Editing
A hard, linear keyframe sequence can look "harsh." Fix it with the **Spline Editor**:

1. Select the offending Transform node (e.g., *Transform 3*).
2. Open the **Spline** panel; uncheck every track except the one you're editing.
3. Identify the keyframe that creates the sharp angle.
4. Press **S** to open the spline for that specific transform.
5. Go to the first frame, open **Controls → keyframe X/Y Position**, and re-drag positions to introduce a gentle ease-in/ease-out curve.

> **Key Rule:** Always verify in the Spline panel *which* transform you are editing—multi-node setups (Transform, Transform 2, Transform 3) are easy to cross-wire.

---

## Final Settle & Re-entry Animation

After the bounce, the element should **exit** and **re-enter** for a polished loop:

1. Go to the **last frame** of the sequence.
2. Select the final Transform node → Controls → keyframe X/Y.
3. Drag the element **out of frame** (off-screen).
4. Move to the **highest point** of the source animation.
5. Drag the element in from a slightly **past** position, stepping a few frames ahead to create an overshoot.
6. Set the final keyframe where the element **should rest**.

Result: everything drops in, bounces, exits, and re-enters cleanly.

---

## Elastic Follower Text Effect (PGT / PJT)

### Concept
Fusion's built-in **Elastic Follower** (searchable as **PGT** for text or **PJT** for image/geometry) attaches a springy, elastic motion to a text or shape layer, giving it a "wobbly" follow-through feel.

### Setup Steps
1. **Shift + Space** → add a **Merge** node.
2. **Shift + Space** → search **PGT** (or **PJT**) → add **Elastic Follower** → connect into the Merge.
3. Add a **Transform** node downstream so the result is visible in the viewport; size it down.
4. With the text selected, type your string (e.g., *"Create New"*).
5. Choose a typeface (e.g., **San Francisco Pro Display – Regular**) and adjust size.
6. For a second element: add another **Merge**, drag a **Plus** node into it, connect, add a Transform, size and reposition.

### Twist / Rotate-in Animation on the Follower
1. On **Frame 1**, size the element **small** and **rotate the angle** to a non-zero value.
2. Keyframe **Angle** and **Size** simultaneously.
3. A few frames later, set **Angle → 0°** and **Scale → full size**.

This produces a quick "snap-open" reveal.

![Chart at 56:24](screenshots/davinci-resolve-full-course-3-hours/frame_0062_00-56-25.png)

---

## Four-Corner Gradient Background & Timing Its Appearance

### Applying the Gradient
1. Select the **Background** node for the widget.
2. Change its type to **Four-Corner Gradient**.
3. Pick four related colours (e.g., four shades of blue plus one accent tone).

### Hiding It Until a Specific Frame
To delay the background's entrance:

1. Go to the frame where the background should **first appear** (e.g., Frame 6).
2. Select the Background node → **keyframe all position/opacity parameters** at that frame.
3. Step **three frames** later → keyframe the same parameters again (new values).
4. Return to the **first keyframe** and drag the positions **down** (off-screen or fully transparent).

> **Key Rule:** Keyframing the *first visible frame* rather than Frame 1 gives you a hard "pop-in" at the chosen moment. Adjusting the two keyframes together controls the speed of the transition.

---

## Connecting Additional Elastic Followers to a Second Widget

1. Select the target widget's **Merge** node.
2. **Shift + Space** → add another **Merge**.
3. **Shift + Space** → search **PJT** → add **Elastic Follower** → connect to the new Merge.
4. Type the desired text (e.g., *"Sleep"*) and style it.
5. Repeat the twist-in keyframe pattern from the first widget if a springy reveal is wanted.

---

## Quick Reference – Node Palette Shortcuts

| Shortcut / Search | Node | Use Here |
|---|---|---|
| **Shift + Space** | Open node palette | Add Merge, Transform, Follower, etc. |
| Search **PGT** | Elastic Follower (text) | Springy text follow-through |
| Search **PJT** | Elastic Follower (shape/image) | Springy shape follow-through |
| **S** (in Spline panel) | Open spline for selected transform | Smooth keyframe curves |

## Compositing an Animated UI Button Sequence (Fusion)

This segment demonstrates a complete **Fusion compositing** workflow for building an animated interface: a text label, a decorative jitter animation, a mouse cursor that "clicks," and a background button that expands to push all UI elements outward. Every element is layered and timed using **transform nodes**, **merge nodes**, and **keyframed properties**.

### Layer Architecture (Merge Stack)

The scene is built as a vertical merge stack (top = frontmost layer):

| Layer (top → bottom) | Source Node | Purpose |
|---|---|---|
| Mouse cursor | Merge + Transform | Animated click over the button |
| Jitter animation (jitter.com) | Merge + Transform | Decorative motion behind text |
| Text label ("text_1_2") | Text → Transform | The headline that scales in |
| Background rectangle | Rectangle node | The button/card that expands |

> **Key Rule:** In Fusion, **Shift + Space** opens the *Add Node* context menu at the current selection. Always insert a **Merge node** between layers so each element can be independently re-ordered or disabled without breaking the chain.

### Isolating a Single Spline Key

1. Select the **Text** node → open the **Spline** tab.
2. Uncheck every key group except the one you need (here: `text_1_2`).
3. Select all remaining keys and **drag** them to the desired start frame so the text animation does not begin until the later part of the timeline.

### Keyframing the Mouse-Cursor "Click"

The cursor is a still PNG brought in via a Merge node, positioned with a **Transform node**. The click illusion is built from three keyframe clusters:

1. **Position (Center XY):** At frame 25 (when surrounding animations slow), keyframe the cursor at its "rest" position. ~15 frames later, keyframe a new position slightly up-and-left and reduce scale to suggest the cursor is lifting off.
2. **Angle (Rotation):**
   - 5 frames before the position key → keyframe angle back (tilt "into" the button).
   - 10 frames later → keyframe angle the opposite way (tilt "out").
   - 5 more frames → keyframe a third rotation to complete the click.
3. **Center XY (final lift):** 10 frames after the rotation set, keyframe the cursor dragging downward.

> **Key Rule:** Enable **Motion Blur** on the Transform node (Transform → Settings → *Motion Blur*) for any element whose position or rotation is keyframed; it sells the sense of physical movement and prevents the cursor from looking "stamped."

![Chart at 58:55](screenshots/davinci-resolve-full-course-3-hours/frame_0063_00-58-56.png)

### Animating the Button Expansion

The background is a **Rectangle node** whose **Width**, **Height**, and **Corner Radius** are all keyframed:

1. **Frame 6:** Drag Width to a minimum (button is "closed").
2. **~Frame 20:** Keyframe Width, Height, and Corner Radius at their fully-expanded values.

This creates a smooth grow-from-small-to-large motion. While the background expands, every foreground element (text, jitter clip, cursor) must be keyframed to **fly outward** so the expanded card doesn't cover them.

### Pushing Elements Out During Expansion

For each foreground Transform node, the pattern is identical:

1. Go to the frame where the background **starts** expanding.
2. Keyframe **Center XY** at the element's current position.
3. Move ~10–15 frames forward and keyframe a new Center XY offset outward (left, right, up, or down).
4. Confirm **Motion Blur** is enabled on that Transform.

Apply this to the text group, the jitter clip, and the mouse cursor individually so each element travels in a different direction, creating a natural "scatter" effect.

![Chart at 01:00:05](screenshots/davinci-resolve-full-course-3-hours/frame_0064_01-00-06.png)

### Font & Asset Preparation Notes

- The text is set to **San Francisco Pro Display** for a clean, modern UI look.
- The jitter animation is a pre-rendered clip sourced from **Jitter.com**, imported as a MediaIn node and layered via Merge.
- The mouse cursor is a separate still image with its own Transform chain.

### Timing Checklist for the Full Sequence

| Frame (approx.) | Event |
|---|---|
| 6 | Background Width at minimum; jitter/text animation begins |
| ~20 | Background fully expanded; cursor click sequence starts |
| ~35–45 | Cursor position + angle keyframes complete the "click" |
| ~50+ | All foreground elements fly outward; background holds expanded size |

> **Key Rule:** Build the animation **back-to-front**—lock the background rectangle timing first, then layer cursor and text keyframes on top. This avoids the common mistake of animating a foreground element and then discovering the background keyframes need to shift, which breaks the entire sequence.

### Common Traps

- **Forgetting Motion Blur on fast moves:** Any Transform whose position or rotation changes over < 8 frames will look stuttery without it.
- **Keyframing only Width or Height on the Rectangle:** Always keyframe **Width, Height, *and* Corner Radius** together so the shape morphs smoothly rather than stretching one axis.
- **Not unchecking unused spline keys:** Leaving extra key groups active in the Spline tab causes unintended scale or opacity changes to bleed into your animation.
- **Inserting Transform nodes *after* the Merge instead of *before*:** The Transform must sit between the source (MediaIn / Rectangle) and the Merge so it only affects that single layer, not the composite.

## Fusion Text Animation & Spline Keyframing

### Connecting Text to a Merge Node

- Open the **PJT Elastic Arise Animation** project (linked in the course module; the **Elastic Follower** preset is a free alternative).
- Connect the text element to the **Merge** node.
- Navigate to the desired start frame (e.g., frame 52).

### Spline Keyframing Workflow

1. Open the **Spline** panel for the selected text.
2. Uncheck every property that is not needed, leaving only the relevant track (e.g., *Text 1* position).
3. Select all keyframes on that track.
4. Drag the selected keyframes to the target frame (e.g., frame 55) without disturbing other properties.

> **Key Rule:** Isolate only the spline channels you need before dragging. Unchecking irrelevant properties prevents accidental multi-axis displacement.

``

### Editing the Animated Text on the Timeline

- Go to the **Edit** tab and drag the text clip to the desired timeline position.
- Open the **Asset Pack** (Edit → Asset Pack) and drag in any supplementary graphic elements.
- Add an **Adjustment Clip** (Effects → Adjustment Clip) above the sequence to apply a global zoom or scale animation to the entire composite.

### Adjustment Clip – Zoom Keyframe

1. Keyframe the **Position/Scale** on the adjustment clip at the first frame.
2. Set the zoom to approximately **1.3 – 1.4×**.
3. Select the starting keyframe and choose **Ease In** from the keyframe interpolation menu.
4. Because the animation is driven off the adjustment clip, you only need to key it **once**; subsequent shots require only swapping the asset layer, not re-animating.

`![Chart at 01:02:36](screenshots/davinci-resolve-full-course-3-hours/frame_0065_01-02-37.png)`

---

## Fusion Composition – Gradient Background & Barcode Overlay

### Creating the Composition

- From the timeline, drag in a **Fusion Composition Clip** (Effects → Fusion Composition).
- Open the **Fusion** tab and add a **Background** node.
- Connect the Background node into the output chain.

### Four-Corner Gradient (Shades of Blue)

1. Select the Background node's **Four Corners** mode.
2. Assign a distinct blue shade to each corner:
   - Corner 1 → medium-dark blue
   - Corner 2 → medium blue
   - Corner 3 → lighter blue
   - Corner 4 → lightest blue
3. The result is a smooth diagonal gradient filling the frame.

`![Chart at 01:03:24](screenshots/davinci-resolve-full-course-3-hours/frame_0066_01-03-25.png)`

### Barcode PNG – Transform & Rectangle Mask

1. **Shift + Space** on the Background node → add a **Merge** node.
2. Drag in a barcode PNG asset (from the course asset pack; a Canva-sourced file).
3. **Shift + Space** on the barcode → add a **Transform** node; scale the barcode up to fill the desired area.
4. Select the barcode and apply a **Rectangle Mask**.
5. Increase the mask's **Soft Edge** value to create a gradual fade toward the corners.
6. Drag the mask **Height** down so the barcode fades out at the top and bottom.

`![Chart at 01:03:56](screenshots/davinci-resolve-full-course-3-hours/frame_0067_01-03-57.png)`

> **Key Rule:** A soft-edged rectangle mask on a full-bleed element prevents hard visual cutoffs and integrates the graphic more naturally into the gradient background.

---

## Write-On Text Animation & Branding Layer

### Adding the Text

1. On the topmost merge, **Shift + Space** → add another **Merge** node.
2. Drag in a standard **Text** node and type the branding copy (e.g., a Nike tagline).
3. Use **Return** between words to create line breaks; align the horizontal anchor so lines are centered.
4. Reduce the text **Size** and add a **Transform** node to reposition the block into the top corner of the frame.
5. Connect the gradient Background as the text's backdrop and lower the **Opacity** slightly for depth.
6. Change the font to a clean, legible typeface.

``

### Write-On Keyframe

1. Navigate to approximately **frame 30**.
2. On the Text node, keyframe the **Write On** parameter.
3. At frame 1, drag Write On all the way to **0** (no text visible).
4. By frame 30, the text progressively "writes" itself on screen.

``

---

## Cloud / Decorative Asset Animation with Motion Blur

### Placement & Motion Path

1. On the top merge, **Shift + Space** → add a new asset (a cloud PNG from the Canva/asset pack).
2. **Shift + Space** → add a **Transform** node.
3. Drag the **Aspect Ratio** to stretch the cloud, rotate the **Angle** to **90°**, scale it down, and position it above the text block.
4. Keyframe the position:
   - **Frame 1:** drag the cloud far off-frame to the left.
   - **~7 frames later:** bring it back into the visible area.
   - **A few more frames:** settle it into alignment beside the text.
5. Slightly reduce the final size so the cloud sits behind the text without overlapping.

### Motion Blur

- Select the cloud asset → go to **Settings** → enable **Motion Blur**.
- Increase the **Quality** slider to avoid temporal aliasing on the moving cloud.

``

### See-Through Alpha Adjustment

1. Add a **Background** node beneath the cloud.
2. Lower the **Alpha** value on that background to make the cloud layer more translucent, blending it with the gradient behind it.

`![Chart at 01:05:53](screenshots/davinci-resolve-full-course-3-hours/frame_0068_01-05-54.png)`

---

## Quick-Reference Node Graph Summary

| Layer (top → bottom) | Nodes | Purpose |
|---|---|---|
| Cloud decorative asset | Merge → Transform → Background (alpha) | Animated accent, motion-blurred |
| Brand text | Merge → Text → Transform | Write-on headline / tagline |
| Barcode graphic | Merge → Transform + Rectangle Mask (soft edge) | Full-bleed background texture |
| Gradient background | Background (Four Corners, blue shades) | Base color field |
| Output | Fusion Comp → Render | Composite frame |

> **Key Rule:** Build the node graph **bottom-up** (background first) and layer elements on top. Each decorative element gets its own **Merge** node so it can be individually keyed, masked, and motion-blurred without affecting the layers beneath.

## Cloud Animation Using Transform Nodes & Spline Editing

### Keyframing Cloud Entry

1. Navigate to **frame 1**, select the **Transform** node, and drag the cloud far off-screen (e.g., to the left). **Keyframe** the position.
2. Jump to approximately **frame 40**, then drag the cloud to its intended on-screen position.
3. Open the **Spline** view (select the Transform node → Spline panel), isolate the specific transform instance (e.g., *Transform 4*), and fine-tune the curve:
   - **Select** the spline keyframe, press **S** to grab the tangent handle, and **drag upward** to steepen the entry curve, giving the cloud a more dynamic "pop-in" feel.

> **Key Rule:** Always work in the **Spline** panel rather than nudging keyframes blindly on the timeline. The spline gives precise control over acceleration and deceleration of each transform property.

### Enabling Motion Blur

- With the cloud's Transform node selected, open **Settings** (right-click or node settings panel) and check **Motion Blur**. This softens fast-moving elements and sells the illusion of speed.

### Duplicating a Cloud Layer

1. **Copy** the fully animated cloud node chain (Ctrl/⌘ + C).
2. **Paste** it (Ctrl/⌘ + V) to create a second set.
3. Hold **Shift** and **drag the pasted node into the timeline** to lock it in place.
4. On **frame 40**, reposition the Transform of the new cloud so it ends at a different spot.
5. **Flip/rotate** the new cloud so it does not mirror the first one exactly, adding visual variety.
6. On **frame 1**, drag the Transform far off-screen again (opposite direction for a natural feel).

> **Key Rule:** Flip or rotate duplicate elements before finalizing keyframes. Two identical clouds moving in parallel look artificial; slight rotation and mirrored placement create depth.

---

## Shoe (Sneaker) Animation & Camera Shake

### Building the Shoe Layer

1. On the **Merge** node, press **Shift + Space** to search and add a new **Merge** node. Connect the shoe media into this merge.
2. Press **Shift + Space** again on the shoe source and add a **Transform** node. **Scale the shoe down** to fit the composition.

### Adding a Subtle Camera Shake

- On the shoe source, press **Shift + Space** and search for **Camera Shake**.
- Adjust the parameters:
  - **Speed:** Drag the value down nearly to zero (≈ 0.0x) for a very slow, subtle wobble.
  - **Randomness Scale:** Turn **all the way down** to avoid chaotic jitter.
  - **X and Y amplitudes:** If the shake still feels too strong, drag the X and Y sliders slightly upward to a small value.
- Preview: the shoe now has a gentle, handheld-camera drift.

![Chart at 01:07:30](screenshots/davinci-resolve-full-course-3-hours/frame_0069_01-07-31.png)

### Keyframing the Shoe Entry

1. Select the shoe's **Transform** node.
2. On **frame 1**, drag the shoe **down off-screen** and **keyframe**.
3. On **frame ~25**, drag the shoe **up into position**.
4. Open the **Spline** panel, uncheck unused curves (e.g., "4.1"), and select the shoe's spline keyframe. Press **S**, then drag the tangent handle **upward** to steepen the rise.
5. In the Transform's **Settings**, enable **Motion Blur** and set the value to approximately **4** for a short exposure smear.

![Chart at 01:07:57](screenshots/davinci-resolve-full-course-3-hours/frame_0070_01-07-58.png)

### Creating a Second Shoe Instance

1. **Copy** the fully animated shoe chain, **paste**, and hold **Shift** to drop it into the timeline.
2. On the second instance's **Media In** source, press **Shift + Space** and search for a **Drop Shadow** node; insert it.
3. Tweak the drop shadow:
   - **Distance:** Reduce it (closer shadow = grounded look).
   - **Blur:** Increase for softness.
   - **Strength:** Lower it so the shadow is subtle, not heavy.
4. On the second shoe's Transform, **rotate** it slightly and **drag the last keyframe down** a touch so it trails behind the first shoe.
5. On the **first frame**, nudge the second shoe's Transform **slightly up** so it leads the primary shoe in the entry animation.

---

## Elastic Follower & Branded Text

### Elastic Follower Node

- On the main **Merge** node, press **Shift + Space** and add another **Merge** node.
- Search for and add the **Elastic Follower** node (supplied in the course's **PJT** preset pack).
- Connect it to the merge. Rename the node **"Nike"** (or the relevant brand name) for clarity.
- The Elastic Follower gives the attached element a spring-like, overshooting follow motion that mimics a flexible tether.

### Text Setup

1. On the text node (search via **Shift + Space**), add a **Transform** node and position the text over the shoe area.
2. **Font:** Set to **Avalanche** (a bold, sporty display typeface commonly pre-installed).
3. **Shading → Gradient:**
   - **Stop 1 (top):** Light orange.
   - **Stop 2 (bottom):** Darker orange.
   This two-tone gradient adds depth and brand colour without flatness.
4. Select the Transform again and **scale the text down** to fit.

![Chart at 01:09:24](screenshots/davinci-resolve-full-course-3-hours/frame_0071_01-09-25.png)

### Staggering the Text Animation

1. Jump to roughly **frame 5**.
2. Open the **Spline** panel and **uncheck every curve** you are not animating (isolate the text transform spline).
3. Select the text's keyframe and **drag it later by a few frames** (e.g., to frame 4 of the animation window) so the text arrives *after* the shoe has already begun its rise—creating a layered, sequential entrance.

![Chart at 01:09:40](screenshots/davinci-resolve-full-course-3-hours/frame_0072_01-09-41.png)

---

## Quick-Reference: Node Search Shortcut

| Action | Shortcut |
|---|---|
| Search / add any node on the active node | **Shift + Space** |
| Open Spline view | Select node → **Spline** tab |
| Grab a spline tangent handle | Select keyframe → **S** |
| Lock pasted node into timeline | Hold **Shift** while dragging into timeline |
| Copy / Paste node chain | **Ctrl/⌘ + C** / **Ctrl/⌘ + V** |

> **Key Rule:** The **Shift + Space** search is the fastest way to add *any* node (Transform, Merge, Camera Shake, Drop Shadow, custom PJT nodes) without navigating menus. Memorising it saves significant time during complex compositions.

## Fusion Compositing: Animated UI Button Interaction

### Setting Up the Rounded Button Shape

1. Create a **Rectangle node** and drag its corner radius fully to maximum for a pill-shaped button.
2. Reduce **Width** and **Height** to the desired button proportions.
3. Set the **Background** (background node) to solid black and lower its **Alpha** to approximately **0.4** for a semi-transparent look.

`![Chart at 01:09:52](screenshots/davinci-resolve-full-course-3-hours/frame_0073_01-09-53.png)`

### Building the Text + Background Stack

The goal is a text label that slides in over a semi-transparent backdrop, with both elements animating as a single group.

| Node | Role |
|---|---|
| Transform (top) | Controls position/size of the text group |
| Background → Merge (green input) | Semi-transparent slab behind the text |
| Text node ("PJT" / elastic follower) | The label itself |
| Background (connected to text) | Subtle fill behind the glyph outlines |
| Merge (yellow input) | Merges the text stack over the slab |
| Transform (bottom) | Final positioning of the merged result |

**Steps:**

1. `Shift + Space` → add a **Transform** node; drag it below the rectangle and connect.
2. Select the background node → `Shift + Space` → add a **Merge**; `Shift + Space` → add a **Transform**; connect the Transform to the **green (back) input** of the Merge.
3. Search for the **PJT** preset and add the **Elastic Follower** text node; connect it to the Transform feeding the merge.
4. Set the font to **San Francisco Display**, weight **Medium**.
5. Size down the text Transform to fit the button.
6. Drag in a second **Background** node, connect it to the text input, and lower its alpha slightly for a soft fill.

> **Key Rule:** Routing both the text and its background slab through a *single* Merge means one Transform can reposition the entire group simultaneously—no separate keyframes needed per element.

`![Chart at 01:10:26](screenshots/davinci-resolve-full-course-3-hours/frame_0074_01-10-27.png)`

### Keyframing the Slide-In Animation

1. Move to **Frame 1**: drag the group Transform fully off-screen to the right; set a keyframe.
2. Move to **≈ Frame 20**: drag the group to its resting position; set a keyframe.
3. In the keyframe editor, uncheck any unwanted interpolation channels and apply **smooth (ease) curves**.
4. Select the Transform → **Settings** → enable **Motion Blur**.

`![Chart at 01:10:47](screenshots/davinci-resolve-full-course-3-hours/frame_0075_01-10-48.png)`

### Creating the Blue "Next" Button Variant

1. **Copy** the entire node group (`Ctrl+C` / `Cmd+C`) and **Paste** it (`Ctrl+V` / `Cmd+V`).
2. `Shift + drag` the pasted composite onto the timeline so it occupies the same range.
3. On the new copy:
   - Drag the last keyframe (Frame 20) to the *opposite* side so the button exits in the reverse direction.
   - Frame 1 keyframe: drag to the opposite off-screen position.
4. Change the **Background** node: set **Alpha** to 1.0, switch colour to a **blue** tone.
5. Delete the old text background, change the label text to **"Next"**, and narrow the **Rectangle** width to fit the shorter word.
6. Nudge the Transform keyframes a few pixels so the two variants don't overlap identically.

`![Chart at 01:11:22](screenshots/davinci-resolve-full-course-3-hours/frame_0076_01-11-23.png)`

### Adding the Mouse-Cursor Click Animation

1. `Shift + Space` on the Merge → add a second **Merge**; drag in the **mouse-cursor** asset and connect it to this merge.
2. `Shift + Space` → add a **Transform** for the cursor; size it down to fit the button scale.
3. Position the cursor just below-left of the button.
4. **Keyframe sequence** (all on the cursor Transform):

| Frame | Action | Channel |
|---|---|---|
| ≈ 35 | Drag cursor down toward button centre | X, Y position |
| 35 + 10 | Drag cursor back up (release) | X, Y position |
| A few frames before release | Keyframe **Angle** (slight tilt) | Angle |
| 2 frames later | Drag angle back to neutral | Angle |
| + 5 frames | Drag cursor down again (second tap) | X, Y |
| + 2 frames | Release back up | X, Y |

5. Open **Settings** on the cursor Transform → enable **Motion Blur**, set quality to **4**.

``

### Synchronising the Button "Click" (Scale Squash)

- Locate the exact frame where the cursor visually contacts the button.
- On that frame, keyframe the button's **Size** at 100 %.
- 2–3 frames later, keyframe Size at roughly **85–90 %** (the "pressed" state).
- 3–4 frames after that, keyframe Size back to **100 %**.

This creates a quick squash-and-stretch that reads as a click.

### Zoom Adjustment Clip for the "Come Together" Moment

1. In the **Effects** library, drag an **Adjustment Clip** onto the timeline at the frame where all elements converge.
2. Keyframe **Zoom**:
   - First frame of the adjustment clip → set a slight zoom-in (e.g., 1.05×).
   - Apply **Ease In** to the first keyframe for a smooth ramp.
3. At the frame just after the button click completes, **cut** both the Fusion clip and the adjustment clip so the zoom holds and the scene transitions cleanly.

`![Chart at 01:12:53](screenshots/davinci-resolve-full-course-3-hours/frame_0077_01-12-54.png)`

### Duplicating & Swapping Assets (Shoe Example)

1. On the timeline, `Option` (Mac) / `Alt` (Win) + click-drag the Fusion clip to **duplicate** it in place.
2. Open the **Fusion tab** on the new copy.
3. Delete the two existing shoe nodes and connect the replacement shoe asset in their place.
4. All timing, keyframes, and the cursor animation remain intact—only the visual asset changes.

`![Chart at 01:13:24](screenshots/davinci-resolve-full-course-3-hours/frame_0078_01-13-25.png)`

> **Key Rule:** When iterating on a Fusion composition, **duplicate the timeline clip** rather than rebuilding the node graph. This preserves every keyframe and lets you swap only the visual elements (shoes, logos, product renders) while keeping the choreography identical.

### Quick-Reference: Common Node Chain for a Sliding UI Element

```
Background (slab) ──► Merge (green) ──► Transform ──► Output
Text / Asset  ──► Merge (yellow) ──┘
```

- Use **one Transform** above the Merge to animate position, scale, and angle of the whole group.
- Reserve a **second Merge + Transform** layer for cursor or pointer overlays so they can be keyed independently.
- Always enable **Motion Blur** in node Settings for any fast-moving Transform.

## Finishing the "Reebok" Text Design (Fusion)

### Text Sizing & Font Application

1. Select the text node → **Transform** → increase size to fit the composition.
2. **Copy** the transform node, paste it downstream, and reposition.
3. Open the **Text** node, name the layer *Reebok*, and change the font to **Abril Fatface**.
4. Apply a solid **white** text colour.
5. Delete any unwanted cloud layers from the composition.

### Merging a Storm-Cloud Layer

1. Select the background node → **Shift + Space** → add a **Merge** node.
2. Drag a storm-cloud image into the Merge's top input.
3. Add a **Transform** node after the cloud to fine-tune its scale.
4. Connect a **Background** node beneath the cloud and lower its **Alpha** value slightly so the cloud reads as translucent.

### Background Colour Grading

- Shift the background's colour toward **bluish-grey** tones to match the storm-cloud aesthetic.
- Tweak the Merge node's colour slider for a slightly warmer or cooler cast as needed.

> **Key Rule:** Always keep alpha values above 0 when compositing atmospheric elements so the underlying background still shows through; fully opaque clouds will hide the scene.

### Committing the Adjustment to the Timeline

- Return to the **Edit** page.
- Hold **Option** (Mac) / **Alt** (Windows) and drag the adjustment clip over the target portion of the timeline to apply the Fusion composition in place.

![Chart at 01:14:00](screenshots/davinci-resolve-full-course-3-hours/frame_0079_01-14-01.png)
![Chart at 01:14:26](screenshots/davinci-resolve-full-course-3-hours/frame_0080_01-14-27.png)
![Chart at 01:15:11](screenshots/davinci-resolve-full-course-3-hours/frame_0081_01-15-12.png)

---

## Liquid Glass Panel Effect (Fusion)

### Concept

A **"liquid glass" panel** simulates a curved, refractive glass surface floating over a background image. It uses a **Displace** node driven by a shape mask to bend the background beneath the panel, creating the illusion of a physical glass slab. Text and a circular button are layered on top for a UI-style composition.

### Step-by-Step Build

| Step | Node / Action | Key Settings |
|------|---------------|--------------|
| 1 | Effects → **Fusion Composition Clip** on the Edit page | – |
| 2 | Add **Background** node | Alpha → **0** (fully transparent canvas) |
| 3 | **Shift + Space** → **Merge** | – |
| 4 | Drag in a background **image** into Merge's top input | Any image works |
| 5 | **Shift + Space** → **Radial Blur** | Amount set low (subtle outer blur) |
| 6 | **Shift + Space** → second **Merge** | – |
| 7 | **Shift + Space** → **Displace** | – |
| 8 | Connect Displace **output** → second Merge's **Green** input; Merge **output** → Displace's **Yellow** input | – |
| 9 | Add a **Rectangle** node | Corner Radius → **max**; Height → reduced; nudge downward |
| 10 | Feed Rectangle's **Gray** output → Displace's **Green** (mask) input; also → Displace's **Blue** input | – |
| 11 | Displace settings | **Offset = −1**, **Spread = max**, **Refraction Strength = −4** |
| 12 | **Shift + Space** → third **Merge** | – |
| 13 | Drag in a **Text** node ("Slide to Answer") | Font: **San Fran Pro Display**, weight: **Semi-Bold** |
| 14 | **Shift + Space** → **Transform** on the text | Centre and scale down |
| 15 | **Shift + Space** → fourth **Merge** | – |
| 16 | Drag in a second **Background** node → connect to fourth Merge | Fill colour → **White** (becomes the circular button) |
| 17 | Apply an **Ellipse Mask** to that background | Shapes the white fill into a circle |
| 18 | **Shift + Space** → **Transform** on the ellipse | Drag to the far end of the rectangle |
| 19 | Widen the Rectangle slightly; reduce text size further | Fits the circle inside the panel |

![Chart at 01:15:20](screenshots/davinci-resolve-full-course-3-hours/frame_0082_01-15-21.png)
![Chart at 01:15:56](screenshots/davinci-resolve-full-course-3-hours/frame_0083_01-15-57.png)
![Chart at 01:16:46](screenshots/davinci-resolve-full-course-3-hours/frame_0084_01-16-47.png)

### Displace Node – Critical Parameters

> **Key Rule:** Set **Offset** to exactly **−1** and **Spread** to maximum before adjusting **Refraction Strength**. A negative refraction value (here **−4**) pulls the background *inward*, mimicking a convex glass lens. Positive values would push outward and look like a concave lens.

- **Offset = −1**: shifts the displacement field so the glass edge aligns with the rectangle border.
- **Spread = max**: widens the influence zone so the refraction tapers gradually.
- **Refraction Strength = −4**: controls how aggressively the background image is bent; −4 gives a subtle, realistic glass warp.

### Common Traps

- **Forgetting the second Merge before Displace:** The Displace node expects its Yellow (image) input to carry the already-composited background + radial blur. Skipping the Merge means the displace acts on a blank canvas.
- **Rectangle corner radius too low:** A sharp-cornered rectangle reads as a hard UI button, not glass. Keep the radius at maximum for the "liquid" look.
- **White circle overlapping text:** Widen the rectangle first, then reposition the ellipse mask so the circular button sits cleanly inside the panel without colliding with the label.
- **Alpha not zeroed on the initial Background:** If the background node's alpha is left at 1, a solid colour plate will show behind the glass instead of transparency.

![Chart at 01:17:55](screenshots/davinci-resolve-full-course-3-hours/frame_0085_01-17-56.png)

## Building Animated UI Elements in Fusion (Node Compositing)

This section demonstrates a complete workflow for constructing a multi-layered, animated user-interface sequence inside DaVinci Resolve's **Fusion** page using a node-based compositing graph. The goal is to animate a stylised button, a mouse-cursor "click," and a zoom transition that leads into a **liquid-glass widget** reveal.

---

### Node-Graph Construction (Button + Label)

The base sequence is built from a chain of **Merge** and **Transform** nodes layered over a background plate.

**Key Nodes & Purposes**

| Node | Role in the Graph |
|---|---|
| **Media In / Media Out** | Entry and exit points of the composition |
| **Merge** | Composites two inputs (background + foreground) into one layer stack |
| **Transform** | Controls position (X/Y), scale, rotation, and perspective of a single input |
| **PGT – Elastic Follower** | Parametric text generator; produces vector text with a built-in spring/elastic animation preset |
| **Background** | Fills the canvas with a solid colour (used later for the liquid-glass section) |

**Step-by-step build:**

1. **Add a Merge node** (`Shift + Space` → "Merge") and drag the green button image (exported from Canva) into its upper input.
2. **Insert a Transform** on that button input (`Shift + Space` → "Transform") to scale it to the desired size.
3. **Add a second Merge** downstream. Search the **PGT (Parametric Generator Text)** library for **Elastic Follower** (included in the free asset pack). Connect it to the green input of the merge.
4. In the PGT inspector, type the label text (e.g., *"Grandma Bean"*), set the font to **San Fran Pro Display – Semi-Bold**.
5. **Add a Transform** on the text branch; scale down and reposition so the label sits above the button.
6. Verify the composite: the button and label should be visible together.

![Chart at 01:18:48](screenshots/davinci-resolve-full-course-3-hours/frame_0086_01-18-49.png)

---

### Keyframing the Button Slide-In

The button "pops" in when the letter **N** of the label begins to rise (≈ frame 23 in the demo timeline).

**Procedure:**

1. Move the playhead to the frame where the animation should start (frame 23).
2. Select the **Transform node** attached to the button.
3. **Keyframe XY Position** – drag the button off-screen or to its "rest" position.
4. Advance ~15 frames. Slide the button to its final on-screen position.
5. In the node's **Settings** panel:
   - Enable **Motion Blur**.
   - Raise the **Quality** slider (e.g., from 8 to 12 samples) to reduce streaking.

> **Key Rule:** Always enable motion blur *after* keyframing position/scale changes; the blur samples the interpolated frames, so it has no visible effect on a static node.

---

### Mouse-Cursor Click Animation

A second Merge + Transform branch layers a mouse-cursor image over the button.

**Animation timeline (demo frames):**

| Frame | Action | Parameter Keyframed |
|---|---|---|
| 8 | Cursor appears off-screen (start) | **XY Position** |
| ~22 | Cursor slides up toward the button | **XY Position** |
| ~28 | Hand "clicks" – rotate the cursor sprite | **Angle** |
| 28 → end | Cursor exits the frame | **XY Position** |

**Steps:**

1. Add another **Merge** node; connect the mouse-cursor image.
2. Add a **Transform** on that input; scale down and position the cursor near the button.
3. Keyframe **XY** at frame 8 (off-screen), frame 22 (arriving at button), and the exit frame.
4. At frame ~28, keyframe **Angle** to create a quick "press" rotation.
5. Enable **Motion Blur** on this Transform as well.

---

### Spline Editing for Smooth Easing

After keyframing, the default linear interpolation can look mechanical. The speaker refines the motion via the **Spline Editor**.

1. Select the relevant Transform node (here, "Transform 5").
2. Open the **Spline** panel.
3. Toggle individual parameter curves (XY on, Angle off) to edit only the position track.
4. Drag the keyframe handles to add an **ease-in / ease-out** curve so the cursor accelerates into the click and decelerates on exit.
5. Confirm the cursor tracks the button's travel for the full duration.

---

### Zoom-Out Transition & Adjustment-Clip Bridge

Once the button/click animation ends (≈ frame 40), the composition "zooms out" and hands off to the next scene.

**Fusion-side steps:**

1. Keyframe the **Size** parameter on the outermost Transform at frame 40.
2. Advance ~15 frames; scale up to full-frame (or beyond) to simulate a zoom-out.
3. Simultaneously keyframe the button's **Size** and **XY** to shrink and slide downward, reinforcing the "dismiss" feeling.

**Edit-page bridge:**

4. Switch to the **Edit** tab.
5. Drag an **Adjustment Clip** onto the timeline, spanning roughly 15 frames.
6. Keyframe a **Zoom** (or Position) on the adjustment clip.
7. In the keyframe dropdown, select **Ease In** so the zoom accelerates naturally.
8. Cut or transition to the next clip at the end of the adjustment range.

---

### Introducing the Liquid-Glass Widget (Fusion Composition Clip)

The next visual section begins with a clean Fusion comp that will host the liquid-glass effect.

1. **Effects Library** → drag a **Fusion Composition Clip** onto the timeline.
2. Open the **Fusion** tab for that clip.
3. Add a **Background** node → connect to **Media Out**.
4. In the Background's **Inspector**, lower **Alpha** to 0 (fully transparent) so the underlying timeline footage shows through.
5. Add a **Merge** node; connect the Apple-wallpaper image as the lower input.
6. Add a **Transform** to scale the wallpaper to fill the frame.
7. *(The liquid-glass widget construction begins from this base layer.)*

![Chart at 01:22:04](screenshots/davinci-resolve-full-course-3-hours/frame_0087_01-22-05.png)

> **Key Rule:** Setting the Background node's Alpha to 0 is essential when you want the Fusion comp to act as an *overlay* on top of existing timeline footage rather than replacing it with a solid colour.

---

### Quick-Reference: Node Shortcuts & Tips

- **Add any node:** `Shift + Space` → type node name.
- **PGT library:** Search "Elastic Follower" for a pre-animated text spring; free in the stock asset pack.
- **Motion Blur:** Node Settings → enable Motion Blur → raise Quality for smoother samples.
- **Spline Editor:** Accessible from any keyframed parameter; toggle individual curves (X, Y, Angle, Size) independently.
- **Adjustment Clips:** Applied on the Edit timeline; affect all clips beneath them (zoom, fade, colour). Pair with **Ease In/Out** keyframe interpolation for natural motion.

## Building a Glassmorphic App Bar in Fusion (Fusion Page – Node Graph)

### Overview

This section demonstrates how to construct a **liquid-glass app bar** (a rounded, semi-transparent UI panel resembling a modern smartphone dock) entirely within DaVinci Resolve's **Fusion** compositor. The technique chains **Merge**, **Displace**, and **Rectangle** nodes to simulate a frosted-glass strip, then layers app icons on top with **Drop Shadow** and **Edge Detect** for depth.

---

### Step-by-Step Node Construction

| Step | Action | Node / Tool Used |
|------|--------|-----------------|
| 1 | Select the first **Merge** node → `Shift + Space` → add a second **Merge** | Merge |
| 2 | On the second Merge, `Shift + Space` → add a **Displace** node | Displace |
| 3 | Connect the Displace node to the **green (top) input** of the second Merge | Connection |
| 4 | From the first Merge, connect to the **yellow (bottom) input** of the second Merge | Connection |
| 5 | Add a **Rectangle** source; connect it to the **green output** of the Displace | Rectangle |
| 6 | Connect the Rectangle's second path to the **blue output** of the Merge | Rectangle |

> **Key Rule:** In a Displace node, the **red input** receives the displacement map, the **green output** feeds the shape being displaced, and the **blue output** passes the original (un-displaced) image through. This three-way connection is what creates the "glass lens" distortion.

![Chart at 01:23:11](screenshots/davinci-resolve-full-course-3-hours/frame_0088_01-23-12.png)

### Displace & Rectangle Parameter Settings

- **Displace – Offset X / Y:** Set to **−1** (shifts the sample origin for a subtle inward pull).
- **Displace – Spread:** Drag to **maximum** (≈ 200) to widen the distortion area.
- **Displace – Refraction Strength:** Drag **down** to **−4** (inverted refraction mimics a concave glass surface).
- **Rectangle – Corner Radius:** Increase to produce rounded edges.
- **Rectangle – Width / Height:** Drag down to form the slim horizontal "app bar" strip.

> **Key Rule:** A *negative* Refraction Strength in Displace inverts the lens direction, making the glass appear to curve **inward** (concave) rather than outward—critical for the modern "liquid glass" aesthetic.

---

## Layering App Icons onto the Glass Bar

### Repeatable Workflow (Copy → Paste → Swap)

For each app icon (Messages, F1, DaVinci logo, etc.), follow this cycle:

1. **Select** the top-level Merge that holds the previous app.
2. **Copy** the entire sub-graph (`⌘ C` / `Ctrl + C`).
3. **Paste** (`⌘ V` / `Ctrl + V`); hold **Shift** while dragging the pasted group to the correct horizontal position in the timeline.
4. **Delete** the old app clip in the new Merge.
5. **Drag** the new app clip (from the Media Pool) into the Merge's input socket.
6. **Select the Transform** node downstream of that Merge and:
   - Scale the icon to fit the bar height.
   - Reposition with the **X / Y** fields (use **0.5, 0.5** as the centre reference, then fine-tune).

### Drop Shadow & Edge Detect (Per-App Depth)

After connecting the app icon through a **Transform** node, add two finishing nodes:

| Node | Settings | Purpose |
|------|----------|---------|
| **Drop Shadow** | Blur → max; Strength → low; Distance → slightly up | Soft shadow beneath the icon, giving it a "floating above glass" look |
| **Edge Detect** | Click the region box; Blur → up; Brightness → down | Subtle rim-light that mimics light refracting through the glass edges |

> **Key Rule:** Keep the Edge Detect **Brightness** low (drag it *down*). A high brightness creates a harsh white outline; a low value yields a gentle, cinematic glow consistent with the liquid-glass style.

![Chart at 01:24:00](screenshots/davinci-resolve-full-course-3-hours/frame_0089_01-24-01.png)

### Per-Icon Adjustment Notes

- **F1 app:** Slightly larger native size → scale down in Transform; reposition so it sits centred on the bar. The Edge Detect on this icon was turned down a touch because the green channel in the icon made the rim too aggressive.
- **DaVinci logo & final icon:** Same copy-paste-swap process; minor scaling and X/Y nudging.

---

## Animated Mouse-Cursor Sequence

### Setup

1. Add a final **Merge** on the top-level bar Merge → `Shift + Space` → add another **Merge**.
2. Drag the **mouse-cursor clip** into this Merge.
3. Add a **Transform** node; scale the cursor down to match the bar's visual scale.
4. On **Frame 1**, position the cursor at the bottom-left of the bar.

### Keyframing the Cursor Path

| Frame | Action |
|-------|--------|
| 1 | Set **X/Y position** to the starting corner (bottom-left). **Keyframe** `Transform → X Y Position`. |
| 20 | Move the cursor to the **first app icon** centre. Keyframe again. |
| 60 | Move the cursor to the **F1 app icon** centre. Keyframe again. |

### Rotation Keyframes

| Frame | Angle |
|-------|-------|
| 1 | Slight tilt (e.g., ~15°) for a natural "entrance" feel |
| 20 | **0°** (straight up) – cursor is "hovering" |
| 60 | Tilt again (~−10°) to suggest the cursor is about to click or move on |

### Motion Blur

- Open **Settings → Motion Blur** and enable it on the mouse-cursor clip.
- This automatically adds directional blur proportional to per-frame velocity, making the fast 1 → 20 and 20 → 60 jumps look smooth rather than "stair-stepped."

> **Key Rule:** Always keyframe **after** setting the base Transform scale/position. If you keyframe first and then scale, the path will shift because the anchor point changes.

![Chart at 01:26:19](screenshots/davinci-resolve-full-course-3-hours/frame_0090_01-26-20.png)

---

## Quick-Reference Cheat Sheet

| Element | Node Chain | Critical Param |
|---------|-----------|----------------|
| Glass bar | Merge → Displace + Rectangle | Spread = max, Refraction = −4 |
| App icon | Clip → Merge → Transform → Drop Shadow → Edge Detect | Drop Shadow blur ↑ / strength ↓; Edge Detect brightness ↓ |
| Cursor anim | Clip → Merge → Transform (keyframed X/Y + Angle) | Motion Blur ON in Settings |
| Repeat any icon | Copy sub-graph → Paste → Shift-drag → swap clip | Keep Transform scale consistent |

---

## Common Traps

- **Displace connected to the wrong input:** If you plug the Rectangle into the *red* input of Displace instead of routing it through green/blue, the lens distortion will not render and the bar will look like a flat solid rectangle.
- **Forgetting Shift while dragging the pasted node:** Without holding **Shift**, the node drops at the cursor's absolute position, throwing the entire layout off the bar.
- **Edge Detect too bright:** The rim light will "eat" the glass transparency. Always verify in the viewer with the background visible, not against a black matte.
- **Motion Blur off on the cursor:** Without it, the 20-frame and 60-frame jumps appear as hard teleports, breaking the "real hand moving a mouse" illusion.

## Smoothing Keyframe Animation with Splines

### The Problem with Raw Keyframes
When placing keyframes manually on the transform track (pressing **down** a few frames, then releasing), the resulting motion often looks robotic or jerky. The cursor rotation, for example, may appear to snap rather than glide.

### Spline Smoothing Workflow
1. Open the **Spline** panel (keyframe editor) for the animated property.
2. Toggle the **Angle** spline on/off to inspect the motion curve.
3. Press **S** on the target keyframe to apply **smooth** interpolation.
4. Adjust the smoothness curve until the rotation (or position) eases naturally between in-and-out keyframes.

> **Key Rule:** Always check the spline curve *after* placing keyframes. Even small rotational or positional keyframes benefit from a smooth spline to eliminate visible "steps" in motion.

![Chart at 01:27:02](screenshots/davinci-resolve-full-course-3-hours/frame_0091_01-27-03.png)

## Animating Hover Effects on App Icons

### Concept
Simulate a mouse cursor hovering over UI app icons, causing each icon to **scale up** slightly on entry and **scale back down** on exit—mimicking a real UI hover state.

### Identification Criteria (When to Apply)
- The cursor keyframes are already smoothed (previous step).
- You can clearly see the frame where the cursor **first touches** and the frame where it **leaves** each icon.

### Execution – Per Icon
| Step | Action |
|---|---|
| 1 | Zoom the timeline to the frame **just before** the cursor touches the icon. |
| 2 | Open the icon's **Transform** parameters. |
| 3 | Keyframe **Size** at the current value (e.g., 100 %). |
| 4 | Move **4 frames forward**; keyframe Size at the enlarged value (e.g., 120 %). |
| 5 | Move forward until the cursor **leaves** the icon; keyframe Size back to 100 % (or a slightly smaller "click-down" value like 95 %). |
| 6 | Optionally add a brief "press" dip: keyframe size down 3 frames after the hover-release, then restore. |
| 7 | Repeat for each icon in sequence. |

![Chart at 01:27:59](screenshots/davinci-resolve-full-course-3-hours/frame_0092_01-28-00.png)

### Adding Motion Blur
After completing the hover animations, enable **Motion Blur** on every icon that moves or scales:
- Toggle the motion-blur checkbox in the clip settings for each animated icon.
- This softens rapid size changes and gives the hover a more natural, less "snappy" feel.

## Creating a "Click" Transition with an Adjustment Clip

### Concept
Simulate the visual "click" moment: the screen briefly zooms into black, then zooms back out to the next scene. This is achieved with an **Adjustment Clip** overlaid on the timeline.

### Execution
1. Drag an **Adjustment Clip** from the Effects library onto the timeline spanning the click moment.
2. In the adjustment clip, keyframe a **zoom-in** (scale up) so the frame edges go black.
3. Hold the black until the mouse cursor on-screen begins moving to the next position.
4. Keyframe the **X and Y Position** to re-center the view as the new scene appears.
5. Drag the position keyframe until the next UI element is centered.
6. Select both keyframes → set interpolation to **Ease In / Ease Out**.
7. **Cut** both the adjustment clip and the underlying source clip at the click frame.

![Chart at 01:29:33](screenshots/davinci-resolve-full-course-3-hours/frame_0093_01-29-34.png)

> **Key Rule:** The ease-in/out on the position keyframes prevents an abrupt "jump" when the new scene centers. Without it, the transition reads as a hard cut rather than a deliberate click-zoom.

## Building the Click Effect in Fusion

### Concept
After the timeline-level transition, insert a **Fusion Composition Clip** beside the cut to render a polished "click" graphic (e.g., a small F1 car icon that pops in, holds, and pops out over roughly 9–12 frames).

### Node Tree Setup (Step-by-Step)
1. Open the Fusion tab; press **F1** to create a new composition.
2. **Background node** → set to **white**. Connect to output.
3. **Merge node** (Shift + Space → Merge).
4. Second **Background node** → fill with a shade of **orange**. Connect above the merge.
5. **Transform node** beneath the orange background → drag it down to position the colored panel.
6. Second **Merge node** → bring in the **F1 car** clip as the over-clip.
7. **Transform node** on the F1 car → size up to desired display scale and reposition.
8. **Drop Shadow** on the F1 car:
   - Increase **Blur** for a soft edge.
   - Decrease **Strength** so the shadow is subtle.

![Chart at 01:30:34](screenshots/davinci-resolve-full-course-3-hours/frame_0094_01-30-35.png)

### Pop-In / Pop-Out Animation
| Frame Range | Action |
|---|---|
| Frame 1 | Select the F1 car Transform node; keyframe Size **down** (smaller than display size). |
| Frame 9 | Keyframe Size **up** to full display size (the "pop"). |
| Frames 10–12 | Keyframe Size **back down** to exit. |

## Using the Elastic Follower (PJT Tool)

### Purpose
Add a dynamic, elastic title or letter reveal that tracks with the click moment. The **Elastic Follower** effect (included in the PJT tool pack) stretches and settles text as it enters frame.

### Execution
1. On the merge node, add another **Merge** (Shift + Space → Merge).
2. Search the effect library for **PJT** → select **Elastic Follower**.
3. Drag the node into the merge chain.
4. Type the desired text (e.g., "Formula 1").
5. Keyframe the follower's elasticity so it overshoots on entry and settles by the end of the click window.

> **Note:** The intro of the course used the **Letter Zoom** effect for this role. Elastic Follower is the recommended alternative for students who do not have Letter Zoom in their PJT pack.

![Chart at 01:31:05](screenshots/davinci-resolve-full-course-3-hours/frame_0095_01-31-06.png)

## Common Traps & Quick Checklist

- **Jerkier-than-intended cursor motion** → almost always a missing or mis-set spline smooth (S key) on a keyframe.
- **Hover scale feels "floaty"** → the 4-frame ramp is the sweet spot; more frames make the animation drag.
- **Black-zoom transition cuts too early/late** → watch the on-screen cursor: hold the black until the cursor *starts* its next move, not until it *finishes* it.
- **Fusion click graphic looks flat** → the drop shadow (blur up, strength down) is what separates the icon from the background; skip it and the graphic reads as a sticker.
- **Elastic Follower overshoots past the scene** → reduce the elasticity keyframe peak or shorten the settle window to stay within the click duration.

## Applying a Light Sweep to Text in Fusion

### Setup: Text + Light Sweep Node

1. In a **Fusion** node graph, create a **Transform** node, drag a **Text** node beneath it, and size it down.
2. Select the text, press **Shift + Space**, and choose a font (e.g., *Euro Style X*—a pre-installed system font).
3. Select the text again, press **Shift + Space**, and add a **Light Sweep** node (a custom node from the asset pack).
   - The Light Sweep produces a diagonal band of light that travels across the text.
4. Key parameters to tune:

| Parameter | Effect |
|---|---|
| **Soft Edge** | Softens the boundary of the light band |
| **Width** | Controls how wide the sweep band is |
| **Glow Size** | Adds a bloom/halo around the sweep |
| **Speed** | How fast the sweep traverses the text |

> **Key Rule:** If the sweep looks "too slow and too much glow," **increase Speed** and **decrease Glow Size** until the effect reads as a crisp highlight rather than a soft wash.

![Chart at 01:32:03](screenshots/davinci-resolve-full-course-3-hours/frame_0096_01-32-04.png)

### Duplicating the Effect for a Second Line

- Select the entire text + Light Sweep sub-graph → **Copy**.
- **Paste** it onto a new anchor, delete the white Light Sweep layer, reposition the duplicate lower on screen, and change the text (e.g., *"United States Grand Prix"*).
- Scale the second instance down so it sits beneath the primary title.

---

## Animated Race-Track Outline with Polygon & Motion Blur

### Concept

A polygon path is traced around a race-track image. The **Length** property of the polygon is keyframed from 0 → 100 % so the outline "draws" itself in sync with a car animation. A **Soft Glow** and **Motion Blur** are layered on top for a broadcast-quality look.

### Step-by-Step Construction

1. **Background + Merge**
   - Select the existing background node, press **Shift + Space** → add a **Merge** node.
   - Drag a race-track image (sourced externally) into the graph and connect it to the Merge's **Top** input.
   - Add a **Transform** node above the track to scale/position it.

2. **Polygon Trace**
   - With the track's media selected, add another **Merge** node.
   - Add a **Background** node (this will supply the outline colour—e.g., orange) and connect it to the Merge.
   - Press **Shift + Space** → add a **Polygon** tool; connect it to the Background node.
   - Zoom in on the **start frame** and, with the Polygon tool active, **click to place vertices** around the track.
     - At a **bend/corner**, click *past* the bend, then drag the handle to curve the segment.
   - Continue until the entire track is outlined.

![Chart at 01:33:41](screenshots/davinci-resolve-full-course-3-hours/frame_0097_01-33-42.png)

3. **Clean Up the Polygon**
   - Right-click the polygon → **Remove Polygon / Polyline** (resets stale anchor data).
   - Increase **Border Width** to the desired line thickness.

4. **Animate the "Drawing" Effect**
   - Open **Settings** on the polygon: enable **Motion Blur** and raise its **Quality**.
   - On **Frame 1**: drag **Length** to 0 % → set a keyframe.
   - On **Frame 50** (or whenever the car should finish the lap): drag **Length** to 100 % → set a keyframe.
   - The outline now progressively traces the track over 50 frames.

5. **Add a Soft Glow**
   - Select the Background (colour) node → **Shift + Space** → add a **Soft Glow** node between the background and the polygon.
   - Reduce **Glow Size** slightly and raise **Gain** so the glow hugs the line rather than bleeding wide.
   - Optionally lower the polygon **Border Width** a touch so the core line stays crisp against the glow.

![Chart at 01:34:37](screenshots/davinci-resolve-full-course-3-hours/frame_0098_01-34-38.png)

> **Key Rule:** The polygon **Length** property is the single animation driver. Keeping the start and end keyframes on the same node (no in-between) gives a linear, evenly-paced draw; insert easing curves in the keyframe editor for a "speed-up" feel.

---

## Fusion Composition Clip in the Timeline (Animated Circle Reveal)

### Purpose

A **Fusion Composition** clip lets you build a standalone VFX (e.g., a circular wipe/reveal) directly inside the DaVinci Resolve **Edit** page timeline, then composite it over footage without leaving the editor.

### Building a Colour-Gradient Circle Wipe

1. In the **Effects** panel, drag a **Fusion Composition** clip onto a video track.
2. Open the **Fusion** tab for that clip:
   - Drag a **Background** node → connect to **Media Out**. Set colour to white (placeholder).
   - Press **Shift + Space** → add a **Merge** node.
   - Drag a second **Background** node; change its **Type** to **4-Colour Gradient**; set the dominant colour to **dark green** and lighten the secondary stops.
   - Connect the gradient background to the Merge's **Top** input.
3. **Animate the Ellipse Mask**
   - On the gradient background, select the **Circle/Ellipse** mask.
   - Add a **Transform** node above the background.
   - **Frame 1:** Scale the circle down to near-zero → keyframe.
   - **Frame 15:** Scale the circle up to full frame → keyframe.
   - The result is a green gradient circle that expands over ~15 frames, usable as a transition or reveal.

![Chart at 01:35:35](screenshots/davinci-resolve-full-course-3-hours/frame_0099_01-35-36.png)

> **Key Rule:** A Fusion Composition clip is a **self-contained node graph** bound to a specific timeline clip. Changes made inside it affect *only* that clip's duration and position—unlike a global Fusion project that lives on its own timeline.

---

## Quick-Reference Node Chain Summary

| Effect | Node Chain (bottom → top) |
|---|---|
| Sweeping light on text | Text → Transform → **Light Sweep** |
| Animated track outline | Background (colour) → **Soft Glow** → **Polygon** → Merge (track image) → Transform |
| Circle-gradient reveal | Background (4-col gradient, ellipse mask) → Transform → Merge → **Media Out** |

![Chart at 01:34:48](screenshots/davinci-resolve-full-course-3-hours/frame_0100_01-34-49.png)

## Spline Animation & Transform Keyframing (Fusion Page)

### Spline Speed Curves

- In the **Spline graph** (accessed via the Spline tab in the Inspector), you can manually reshape keyframe curves to control **velocity** between points.
- **Fast-to-slow** curve: drag the first handle high (high speed at start) and the last handle low (decelerating into the end).
- After shaping the curve, **uncheck** individual keyframe layers in the Spline panel to hide non-active parameters and keep the graph readable.
- Press **S** with all keyframes selected to toggle spline smoothing on/off for a parameter.

### Motion Blur on Transform Nodes

1. Select the **Transform node** → click **Settings** (gear icon).
2. Enable **Motion Blur**.
3. Adjust the blur intensity (typically 3–4 on modest hardware; higher on strong GPUs).
4. Repeat for every transform node that carries moving elements.

> **Key Rule:** Apply motion blur *after* you are satisfied with the keyframe positions. Adding it earlier makes the preview harder to judge.

![Chart at 01:36:08](screenshots/davinci-resolve-full-course-3-hours/frame_0101_01-36-09.png)

---

## Merge Nodes & Asset Layering

### Connecting a PNG Overlay

- Select the **Merge** node → **Shift + Space** → type *Merge* → add a second merge.
- Drag a **contacts PNG** (from the course asset pack) into the background slot.
- Connect the PNG output to the **green (top) input** of the merge so it composites over the main footage.

![Chart at 01:36:25](screenshots/davinci-resolve-full-course-3-hours/frame_0102_01-36-26.png)

### Keyframing the App Logo Animation

The app logo is animated with three simultaneous keyframed properties:

| Frame | Property | Action |
|-------|----------|--------|
| 5 | Size | Shrink the logo to a small on-screen size |
| 5 | X / Y Position | Drag the logo **off-screen** (entry) |
| ≈ 13 | X / Y Position | Drag to the **target landing spot** |
| ≈ 21 | X / Y Position | Slight **rebound / overshoot** back a few pixels |
| 5 → 13 → 21 | **Angle** | Spin the logo clockwise on entry, then settle level |

- Keyframe the **Angle** parameter separately to add a rotational "spin" that decelerates into a flat resting orientation.
- After keyframing, open the **Spline** panel and uncheck the first transform layer so only the active node is visible for tuning.

![Chart at 01:37:15](screenshots/davinci-resolve-full-course-3-hours/frame_0103_01-37-16.png)

> **Key Rule:** Space entry and rebound keyframes roughly **8 frames apart** each to give the bounce a natural rhythm at 24 fps.

---

## Soft Glow Effect on the Logo

1. Select the **Media In** node that feeds the app logo.
2. **Shift + Space** → type *Soft Glow* → add the node.
3. Tame the default brightness:
   - **Glow Size** → pull down to ≈ 74
   - **Gain** → reduce
   - **Threshold** → increase slightly
4. The result is a subtle halo that tracks the logo without blowing out highlights.

---

## Text Node: Styling & Write-On Animation

### Setting Up the Text

- Select the bottom merge → **Shift + Space** → *Merge* → drag a **Text node** into the merge.
- Type the prompt (e.g., *"How many friends do you have?"*).
- Select the text node → change the **H anchor** to center the text horizontally.
- Reduce the **size** to fit the composition.
- Font: **San Francisco Pro Display**, weight **Regular**.
- Drag **line spacing** down so lines sit tighter together.
- Insert a **Transform node** after the text (Shift + Space → *Transform*) to nudge the block toward the center.

### Write-On (Reveal) Keyframing

- On the text node's transform:
  - **Frame 5:** keyframe the **right edge** at full width.
  - **Frame 20:** keyframe at the same position.
  - **Frame 5 (revisited):** drag the right edge all the way **down/off** so the text is hidden.
- Scrubbing the timeline now reveals the text as it "writes on" from left to right.

---

## Choreographing the Logo "Hit" on Text

To make the logo appear to **collide with** the text:

1. Find the frame where the logo's rebound path intersects the text baseline (≈ **frame 12**).
2. One frame **before** that (≈ frame 11), select the transform under the text layer and keyframe **X / Y Position**.
3. A couple frames later: slide the logo **into** the text.
4. A few more frames: slide it **back out** (overshoot).
5. In the Spline panel, uncheck all inactive layers.

### Spline Tuning for the Hit

- Drag the incoming curve handle **up** → the logo accelerates quickly into the text.
- Drag the outgoing curve handle to a gentle slope → the rebound eases back smoothly.

> **Key Rule:** A sharp, fast "hit" paired with a slow, smooth "return" reads as a physical collision. Matching the two curves makes the animation feel flat.

![Chart at 01:39:24](screenshots/davinci-resolve-full-course-3-hours/frame_0104_01-39-25.png)

---

## Common Traps & Tips

- **Over-blurring:** Setting motion blur above 4–5 on consumer GPUs can produce streaky artifacts; keep it moderate.
- **Forgetting to uncheck spline layers:** When multiple keyframed parameters share the spline graph, stray checkboxes create confusing curves. Always hide inactive layers before tuning.
- **Timing the collision:** If the logo reaches the text *after* the text reveal is nearly complete, the "hit" loses impact. Plan the text write-on duration first, then back-solve the logo entry keyframes.
- **Glow washing out the logo:** If the soft glow makes the logo lose contrast against the background, raise the **Threshold** further or reduce **Gain** until the core shape stays crisp.

## Animated App-Icon & Text Compositing in Fusion

### 1. Adding Motion Blur to a Transform Node

After the text "hits the text and bounces back" (the collision animation), the next step is to give the object realistic motion smear.

**Procedure:**

1. Select the **Transform** node.
2. Open **Settings** → tick **Motion Blur** → set the blur amount to **4**.
3. This ensures the object smears slightly during fast movement, mimicking real camera motion.

> **Key Rule:** Apply Motion Blur at the *Transform* level, not at the camera level, so the effect travels with the object's local movement.

`![Chart at 01:39:49](screenshots/davinci-resolve-full-course-3-hours/frame_0105_01-39-50.png)`

---

### 2. Merging the App Logo (Green Output)

To layer a **Messages app logo** behind or in front of the bouncing text:

1. Select the **Merge** node.
2. **Shift + Space** → type **Merge** → creates a new merge node.
3. Drag the **Messages app logo** asset from the asset pack into the new merge.
4. Connect the logo's output to the **green (bottom/background) input** of the merge.
5. Add a **Transform** node downstream of the logo to control its scale and position.
6. Resize the logo to approximately match the other app icon's size.

``

---

### 3. Soft Glow on the Logo

To give the app logo a luminous, "screen-emitted" look:

1. Select the **Media In 2** node (the logo source).
2. **Shift + Space** → add a **Soft Glow** node.
3. Adjust parameters:
   - **Gain** → turn *down* significantly (prevents blowout).
   - **Threshold** → *increase* (only bright areas glow).
   - **Glow Size** → *increase* (wider halo).

`![Chart at 01:40:21](screenshots/davinci-resolve-full-course-3-hours/frame_0106_01-40-22.png)`

---

### 4. Keyframing the Drop-and-Twist Animation

The logo should **drop in from above, twist as it falls, then drop back up** after the text animation ends (~frame 26).

**Position keyframes (Y-axis):**

| Frame | Action |
|-------|--------|
| ~26 | Keyframe Y → drag logo **up** (off-screen start) |
| ~38 (12 frames later) | Drag Y **all the way down** (lands in position) |
| ~43 (a few more) | Drag Y **back up** (bounces away) |

**Rotation keyframes (Angle):**

| Frame | Action |
|-------|--------|
| Start of drop | Keyframe **Angle** → rotate |
| Mid-fall | Rotate opposite direction |
| As it drops back | Twist follows the downward path |

Then re-enable **Motion Blur (Settings)** on this transform so the twist reads cleanly.

`![Chart at 01:41:00](screenshots/davinci-resolve-full-course-3-hours/frame_0107_01-41-01.png)`

---

### 5. Adding a Second Text Layer with Its Own Drop

A separate **text box** (from the asset pack) is layered via another merge:

1. Select the **Merge** node → **Shift + Space** → **Merge** (second merge).
2. Drag in the **text box** asset → connect to green input.
3. Add a **Transform** node; position the text so it "lands" at the correct spot.
4. Keyframe **X and Y position** starting at frame 26 → drag down.
5. At the frame where the app logo rests (~frame 33), keyframe Y → drag text **up** into view.
6. Keyframe **Angle**: rotate the text box at frame 26, rotate again mid-fall, then settle it straight.

``

---

### 6. Smoothing the Animation with the Spline Editor

Linear keyframes look robotic. Use the **Spline** tab to add ease-in/ease-out:

1. Open the **Spline** panel.
2. **Disable all transforms** except **Transform 5** (the one being animated) so the graph is readable.
3. For each keyframe handle:
   - Press **S** to select the handle.
   - **Drag the handle outward** to create a curved (eased) transition.
   - Repeat on the opposite side of the keyframe.
4. The result: the object accelerates into the drop and decelerates as it lands ("goes faster, just like that").

> **Key Rule:** In the spline editor, pressing **S** toggles handle selection. Dragging handles further from the keyframe = more extreme ease; dragging closer = more linear.

`![Chart at 01:42:42](screenshots/davinci-resolve-full-course-3-hours/frame_0108_01-42-43.png)`

Re-enable **Motion Blur** on the transform after spline edits so the smear matches the new velocity curve.

---

### 7. Making the Text Fade Out (Alpha Compositing)

When the logo drops back down, the text should **disappear simultaneously**:

1. Add a **Background** node.
2. Connect the Background's output into the **text's Merge** node.
3. Keyframe the **Alpha** channel of the Background:
   - Start (~frame 31) → Alpha = **255** (opaque, text visible).
   - A few frames later → Alpha = **0** (transparent, text gone).
4. Because the Background sits *above* the text in the merge stack, lowering its alpha reveals/hides the text underneath.

Alternatively, you can keyframe the text's own **Opacity** in its Transform, but the Background-node method keeps the merge stack clean and is the technique demonstrated here.

``

---

### Quick-Reference: Node Stack Order (Top → Bottom)

```
Merge (text over logo)
 ├─ Top (green in): Text box → Transform 5
 └─ Bottom (blue in): Logo → Transform 4 → Soft Glow

Background (for alpha fade)
 └─ feeds into the text-side merge
```

| Node | Purpose |
|------|---------|
| Transform | Position, scale, rotation, motion blur |
| Merge | Layer compositing (A over B) |
| Soft Glow | Luminous halo on bright objects |
| Background + Alpha | Controlling visibility/fade |
| Spline Editor | Easing curves for keyframed properties |

---

### Common Traps & Tips

- **Forgetting Motion Blur after spline edits:** Easing changes velocity; re-check Settings → Motion Blur so the smear still matches.
- **Logo/Text size mismatch:** Always compare on-screen scale against the reference app icon before keyframing, or the landing frame will look off.
- **Spline handles left default:** A flat linear spline makes the drop look like a hard cut. Always pull handles for at least a slight ease.
- **Alpha fade timing:** Sync the fade-out to the *same frame* the logo touches the text zone; a 2–3 frame offset makes the disappearance feel detached.

## Keyframing Alpha for Fade-Outs

### Concept
To make an element disappear smoothly before an animation ends, you keyframe its **alpha** (opacity channel) down to zero over a short span of frames.

### Execution Steps
1. Select the node whose output should fade out.
2. Move the playhead to a point a few frames before the animation completes (typically 5–6 frames before the end).
3. Set the current alpha to full opacity (100%).
4. Drag forward 5–6 frames and keyframe alpha to **0%** (fully transparent).
5. Both the element and its children vanish by the time the animation sequence finishes.

> **Key Rule:** Always leave a small buffer (≈5 frames) before the animation endpoint so the fade-out reads as intentional rather than a hard cut.

![Chart at 01:43:49](screenshots/davinci-resolve-full-course-3-hours/frame_0109_01-43-50.png)

---

## Adding Pre-Built Text Animation Nodes (PJT Presets)

### Concept
DaVinci Resolve's Fusion page allows you to drag in **pre-animated text nodes** from a creator marketplace (referred to here as "PJT"). These nodes carry baked-in keyframes, so the text is already animated on insertion.

### Steps
1. Select the current **Merge node** in the node tree.
2. Press **Shift + Space** → search for `PJT` in the node library.
3. Choose the desired animation preset (e.g., **"Elastic Follower"**).
4. Click **Add**, then connect the new node to the merge node.
5. Type the desired text into the node's input field.
6. Adjust **color** (e.g., darker gray), **font** (e.g., *San Francisco Pro Display*), and **weight** (e.g., Semi-Bold).

### Post-Insertion Tweaks
- Add a **Transform node** after the text animation node to reposition and resize the text to the desired screen location.
- The animation timeline of the preset starts at frame 0 of the clip, so you must **re-time** it via the spline editor (see below).

> **Key Rule:** Pre-built presets save hours of manual keyframing. Pair them with a Transform node for final positioning.

![Chart at 01:44:26](screenshots/davinci-resolve-full-course-3-hours/frame_0110_01-44-27.png)
![Chart at 01:44:44](screenshots/davinci-resolve-full-course-3-hours/frame_0111_01-44-45.png)

---

## Re-Timing a Text Animation with the Spline Editor

### Problem
The text animation preset fires at frame 0, but the surrounding motion (e.g., a bubble pop) lands later. The animation must be shifted so it starts in sync.

### Steps
1. Open the **Spline Editor** for the text animation node.
2. Uncheck every parameter except **Text Animation** to declutter the view.
3. Identify the target start frame (e.g., frame 35, where the bubble lands).
4. Select the two keyframes that define the animation's start.
5. Drag them horizontally to frame 35.
6. Play back—the text now animates in sync with the preceding motion.

![Chart at 01:45:41](screenshots/davinci-resolve-full-course-3-hours/frame_0112_01-45-42.png)

---

## Building a "Contacts Page" with an Expanding Shape

### Concept
A secondary UI element (a white rounded-rectangle panel) expands outward from a text bubble to reveal a contacts section. This is built entirely from **Background**, **Mask**, and **Transform** nodes with keyframed size/position.

### Node Construction
| Node | Role |
|---|---|
| **Merge node** (new) | Composites the expanding panel over the scene |
| **Background node** | Fills the panel area with white |
| **Rectangle mask** (attached to Background) | Clips the background into a rounded-rectangle shape |
| **Transform node** | Controls overall size and position of the panel |

### Step-by-Step Build

1. **Insert the merge + background chain**
   - At ~frame 45 (when the bubble settles), select the merge node → **Shift + Space** → add another Merge node.
   - Drag in a **Background** node, set its color to **white**, and connect it to the new merge.

2. **Add a rounded-rectangle mask**
   - Select the Background node → click the **square (mask) icon** to attach a Rectangle node.
   - On the Rectangle node, increase **Corner Radius** for rounded edges.
   - Shrink the rectangle so it fits inside the visible white area of the bubble.

3. **Position and pre-hide the panel**
   - Add a **Transform node** to the Background chain.
   - Drag the panel to its resting position (aligned with the bubble).
   - Scale the Transform **Size** down to 0% so the panel is invisible at its start frame.

4. **Keyframe the expansion**
   - At **frame 46** (expansion start): keyframe **Size = 0%**.
   - Advance 10–12 frames: keyframe **Size** at full scale (panel visible).
   - On the Rectangle node: keyframe **Width** at frame 46, then increase it a few frames later to widen the panel.
   - Keyframe **X** and **Y** position at frame 46, then shift to screen-center at the final keyframe.

5. **Smooth the motion with the spline**
   - Open the Spline for the Rectangle node.
   - Uncheck all parameters except **Width**.
   - Press **S** on the Width spline to apply a smooth (spline) interpolation.
   - Repeat for Size and Position splines as needed.

6. **Tint the background white in sync**
   - At frame 46, keyframe the Background node's color to begin transitioning to white, matching the panel's expansion timing.

> **Key Rule:** Build the shape statically first (mask + size + position), *then* layer keyframes. Smoothing the spline after setting keyframes prevents jittery interpolation.

![Chart at 01:46:55](screenshots/davinci-resolve-full-course-3-hours/frame_0113_01-46-56.png)
![Chart at 01:47:45](screenshots/davinci-resolve-full-course-3-hours/frame_0114_01-47-46.png)

---

## Quick-Reference: Fusion Node Shortcuts Used in This Section

| Action | Shortcut / Method |
|---|---|
| Add a node (search library) | **Shift + Space** |
| Attach a Rectangle mask to a node | Select node → click the **square icon** |
| Open Spline Editor for selected node | Double-click the node, or use the Spline panel |
| Smooth a spline (easing) | Press **S** on the spline curve |
| Keyframe a parameter | Select the parameter → click the diamond (auto-key) or right-click → Add Keyframe |

---

## Common Traps & Fixes

- **Animation fires too early:** The preset's keyframes sit at frame 0. Always verify timing in the Spline editor and drag the start keyframes to the correct frame.
- **Jittery expansion:** Linear interpolation between two keyframes looks mechanical. Switch to **Spline (S)** for ease-in/ease-out.
- **Panel not centered:** If you keyframe X/Y at the start frame but forget to keyframe them again at the end frame, the panel will not reposition to screen-center. Set both the start and end position keyframes.
- **Rounded corners lost:** The Rectangle mask's **Corner Radius** is independent of the Background's size. After scaling the Transform node, verify the radius still reads correctly at full size.

## Keyframing Background Position Animation

The foundation of the widget reveal animation is built by **keyframing the XY position** of the background node across multiple frames.

### Workflow

1. Advance **two or three frames** forward in the timeline.
2. Move the playhead to the **background** node and set the new position.
3. **Keyframe** all position values at that frame.
4. Advance a couple more frames, **bow** the curve (drag the keyframe slightly down to create a soft arc), then drag all keyframes downward to complete the slide-up path.

> **Key Rule:** Keyframe positions at 2–3 frame intervals to create a smooth, staggered reveal. Bowing intermediate keyframes introduces a natural arc rather than a linear slide.

![Chart at 01:48:04](screenshots/davinci-resolve-full-course-3-hours/frame_0115_01-48-05.png)

## Background Gradient & Drop Shadow

As the background box expands during the animation, it transitions toward pure white. To prevent it from looking flat:

- Select the **original background** node and apply a **Four Color Gradient** using **lighter grays** (avoid pure white).
- Select the background node → **Shift + Space** → add a **Drop Shadow** node.
  - **Drop distance:** decrease
  - **Shadow strength:** decrease
  - **Blur:** increase slightly

This makes the widget **pop** off the canvas with a subtle, soft shadow.

![Chart at 01:48:43](screenshots/davinci-resolve-full-course-3-hours/frame_0116_01-48-44.png)

## Enabling Motion Blur

- Select the **Transform** node on the background.
- Open **Settings** and turn on **Motion Blur**.

> **Key Rule:** Motion blur must be enabled on the *transform* node (not the background fill) so that the blur is tied to the node's positional movement during the animation.

## Text Pop-Up Behind the Widget

To make the word **"CONTACT"** appear *behind* the expanding box and spin up with it:

### Steps

1. Drag the **Merge node** that contains the box *forward* in the node graph.
2. Select the merge node → **Shift + Space** → add a **second Merge node** behind it.
   - Anything routed to the *back* merge appears behind the *front* merge.
3. On the back merge, add an **Elastic Follower** text node.
   - Type **CONTACT** in all caps.
   - Font: **San Fran Pro Display**, **Bold Italic**.
4. Add a **Transform** node to the text (Shift + Space) to reposition and resize it.
5. Apply a **Gradient** shading:
   - Light end: very light gray
   - Dark end: darker gray

![Chart at 01:49:09](screenshots/davinci-resolve-full-course-3-hours/frame_0117_01-49-10.png)

## Adjusting Animation Start Timing (Spline Editing)

The text animation initially starts too early in the timeline. To fix this:

1. Navigate to the frame where the text should **begin** appearing (~frame 60 area).
2. Open the **Spline** panel for the Elastic Follower / Transform.
3. **Uncheck** all channels except the two position/scale values you need.
4. **Drag** the early keyframes to align with the desired start point.

> **Key Rule:** Use the Spline editor to uncheck irrelevant channels before dragging keyframes—this prevents accidentally reshaping unrelated animation curves.

## Profile Picture Slide-Up Animation

A circular profile image slides up *with* the box reveal:

1. At **frame 65**, select the merge → **Shift + Space** → add another **Merge**.
2. Drag the **background** node into the new merge, connect to the **green (back) output**.
3. Change the shape to a **Circle**.
4. Set the background to a **Four Corner Gradient** with four shades of white.
5. Add a **Transform** node → size down and position to the final resting location.
6. **Keyframe the XY position:**
   - Frame 65: drag the position **all the way down** (off-screen).
   - Frame 80: drag to **center**.
   - For a **bounce/overshoot**: go back a couple frames before 80 and drag the keyframe **past the center**, then bring it back—creating a brief overshoot before settling.

## SM Outline Node – Adding a Matching Outline to Any Shape

The **SM Outline** node (a third-party / asset-pack node) creates a border that automatically follows a shape's transform.

### Setup

1. Download the node from the asset pack and **drag it into your DaVinci Resolve node folder**.
2. In the graph, place the SM Outline node **underneath (downstream of) the background/shape node**.
3. Open the **User** section of the SM Outline:
   - Increase **Height** and **Width** to set the outline thickness.
   - Set the **Color** (e.g., dark gray).
   - Optionally apply a **Four Corner Gradient** with different gray shades for a softer look.
4. Because the outline is connected to the same **Transform** node, any scale, position, or rotation change to the parent shape is **inherited by the outline automatically**.

> **Key Rule:** The SM Outline node must sit *downstream* of the shape in the node graph. It reads the shape's geometry and the shared transform, so it always matches size, position, and rotation without separate keyframing.

## Bounce / Overshoot Keyframing Technique

To create a natural "settle" feel on a sliding element:

1. Set the **end keyframe** at the final resting position (e.g., frame 80, center).
2. Go **a couple frames before** the end and **drag that keyframe past the center** (overshoot).
3. The element will appear to **shoot slightly past** the target, then **snap back** to center.

This mimics physical momentum and makes the animation feel less mechanical.

## Animated Profile Card in Fusion (Elastic Follower + Merging + Keyframing)

### Elastic Follower Text Animation

The **Elastic Follower** is a built-in text animation in DaVinci Resolve's **Fusion** page that makes individual characters "follow" a spline path with a springy, elastic motion. It is ideal for intros, lower-thirds, and social-media-style cards.

**Setup Steps:**

1. Add an **Elastic Follower** text animation to your text node.
2. Open the **Spline Editor** (click the spline icon or press the appropriate shortcut) and trim the spline segments so the animation spans only the frames you need (e.g., frames 0 → 85).
3. Drag spline control handles to adjust the **speed** and **timing** of the elastic bounce until the motion feels natural.

> **Key Rule:** Always verify the spline in the Spline Editor *before* committing further nodes—adjusting timing after the composite is built forces re-doing downstream keyframes.

---

### Merging an Image onto the Animation (Profile-Picture Use Case)

To place a custom image (e.g., a portrait or emoji) that **tracks the elastic text path**:

1. Select the **Elastic Follower** node → **Shift + Space** → add a **Merge** node.
2. Drag in your image source (a still, emoji clip, etc.) so it becomes a separate input.
3. Add a **Transform** node on the image input.
4. Connect the Transform → Merge (top input), and the Elastic Follower output → Merge (bottom input).
5. The image now rides the same elastic spline; the **Transform node** governs its independent position, scale, and rotation.

**Animating the image's rotation with keyframes:**

- In the Transform node, go to the **start frame** of the animation (e.g., frame 0).
- Keyframe the **Angle** parameter (set to your desired initial rotation).
- Jump to the **end frame** (e.g., frame 85).
- Keyframe Angle back to **0°** so the image settles upright.

---

### Motion Blur on the Animated Element

To avoid a "stiff" look when the image rotates:

1. Select the Transform node → open **Node Settings**.
2. Set **Motion Blur** to **4** (a moderate value that reads as natural without over-softening).

> **Key Rule:** A motion-blur value of 3–5 frames is typical for fast character/element moves in short social-media clips; values above 6 start to look smeared.

---

### Adding the Name Text (Second Elastic Follower)

1. Beside the existing Merge, add a **second Merge** node.
2. Feed a new **Elastic Follower** text animation into it (e.g., the name "Tammy Tickle").
3. Style the text: switch to a clean font (e.g., **Apple / San Francisco**), set **Bold**, use a **dark gray** fill.
4. **Shift + Space** → add a **Transform** node → scale the text **down** so it reads as a subtitle under the main animation.
5. In the Spline Editor, drag the text's spline start to **frame 72** so the name animation begins only after the main elastic text has mostly finished.
6. Disable unused spline segments to keep the timeline clean.

---

### Adding a Secondary Descriptor Text ("Missed Calls")

1. Add **another Merge** node on top.
2. Drag in a **plain Text** node (not an animated one).
3. Type the descriptor (e.g., `missed calls [2]`), set font to **San Francisco Pro Display – Thin**, colour to a **light gray**.
4. **Shift + Space** → Transform → scale down and position beneath the name.
5. **Fade-in:** Connect a **Background** node into the text's alpha channel.
   - Keyframe **Alpha = 0** a few frames *before* frame 72.
   - Drag the playhead ~2–3 frames later → keyframe **Alpha = 1**.
   - This produces a soft, two-frame dissolve-in that syncs with the name animation.

---

### Building an Animated Button (Gradient + Bounce)

The final UI element is a small call-to-action button that pops in with a subtle vertical bounce.

| Element | Node / Setting | Purpose |
|---|---|---|
| Shape | **Rectangle** node (4-colour gradient, blue tones) | Button body |
| Corner rounding | Drag **Corner Radius** up (~30–40 px) | Rounded-pill look |
| Size / position | **Transform** node on the rectangle | Place button in frame |
| Pop-in animation | Keyframe **X & Y** in Transform | Bounce: start below target (frame 72) → overshoot up → settle |
| Width snap | Keyframe **Rectangle → Width** at frame 70 | Optional: width eases from narrow to full |

**Execution steps:**

1. Add a **Merge** → **Background** → select **4-Colour Gradient** → pick four shades of blue.
2. Add a **Rectangle** node, drag the corner-radius handle upward, set width/height.
3. **Shift + Space** on the Background → **Transform** → position the button in the lower-right area of the card.
4. At **frame 72**, keyframe Transform **X** and **Y** at the *final* position.
5. Go a few frames later → drag **Y** downward (button below).
6. Go a few more frames → drag **Y** back up (overshoot).
7. Spline Editor: select the animation → press **S** to apply a spline (ease-in-out) so the bounce is smooth.
8. Optionally keyframe the **Rectangle Width** at frame 70 to animate from a narrow strip to full width for a "grow" effect.

![Chart at 01:55:28](screenshots/davinci-resolve-full-course-3-hours/frame_0118_01-55-29.png)

---

### Composite Node Topology (Summary)

```
Elastic Follower (main text) ──► Merge ──► Transform (image) ──► Merge ──► Transform (name)
        │                                                        │
        └── Background (alpha fade) ──► Text "missed calls" ──┘
                                          │
                                          └──► Merge ──► Transform (button gradient + rectangle)
                                                          │
                                                          └──► Final Output
```

Each **Merge** node layers one element on top of the previous; **Transform** nodes give independent positional and rotational control; the **Spline Editor** governs all timing.

---

### Common Traps & Tips

- **Spline timing mismatch:** If the name text's spline start isn't aligned with the main text's end, the two animations overlap awkwardly. Always check the Spline Editor for both before compositing.
- **Forgetting to disable unused spline segments:** Pressing **S** (apply spline) on segments you don't need can create invisible jumps. Disable them first.
- **Transform node placement:** The Transform must sit *between* the source and the Merge; placing it after the Merge affects the entire composite, not just the single element.
- **Motion blur on merges:** Apply motion blur on the **Transform** node, not on the Merge—otherwise the whole stacked composite blurs as one unit.
- **Alpha-fade on text:** Connect a Background node *into* the text's alpha input; do not keyframe the text node's own opacity, as the elastic animation may override it.

---

### Quick-Reference: Keyboard Shortcuts Used

| Shortcut | Action |
|---|---|
| **Shift + Space** | Add a node (context menu at cursor) |
| **S** (in Spline Editor, after selecting a segment) | Apply a spline (easing curve) to the selected keyframe range |

## Keyframing Transform Properties & Motion Blur in Fusion

### Expanding a Widget with Width Keyframes

1. **Transform node → Width:** Select the transform node attached to your source element. Keyframe the **width** parameter starting small (or zero) at the initial frame, then advance a few frames and expand the width to the target value. This creates a horizontal "wipe-up" reveal as the element grows.

2. **Motion Blur on Transform:**
   - Open the **Transform node settings** (right-click or gear icon).
   - Set **Motion Blur** to **4** (frames). This softens the edges during the keyframed movement, making the expansion look natural rather than stepped.

> **Key Rule:** Always apply motion blur *after* finalizing your keyframe positions. Increasing it after moving keys preserves the spatial relationship while adding temporal smoothness.

![Chart at 01:56:23](screenshots/davinci-resolve-full-course-3-hours/frame_0119_01-56-24.png)

---

## Text Node + Background Fade-In Composite

### Adding a Centered Label with Alpha Fade

1. **Text Node:** Drag a standard **Text** node onto the graph. Type the desired label (e.g., "AI").
2. **Quick Transform:** With the text node selected, press **Shift + Space** to insert a **Transform** node automatically in the chain. Scale and position the text to center it within the widget.
3. **Background Node for Fade:**
   - Drag a **Background** node onto the graph.
   - Connect it to the text node's input.
   - Drag the **Alpha** slider all the way down (0) on the current frame.
   - Advance **a few frames** and drag Alpha up to the desired opacity.
   - The background (and its attached text) now **fades in** over those frames.

> **Key Rule:** A Background node connected to a text layer gives you a controllable alpha "container" without affecting other parts of the composite graph.

---

## Adjustment-Clip Zoom Animation with Easing

### Using an Adjustment Clip on the Edit Page

1. In **Edit → Effects Library**, drag an **Adjustment Clip** over the segment you want to affect.
2. Open the **Animation** tab (right panel) and keyframe the **Scale / Zoom** property:
   - Frame A: Zoom **in** (scale > 100 %).
   - Frame B: Zoom **out** back to **100 %**.
   - Repeat in/out across the timeline for a dynamic, breathing feel.
3. **Applying Easing:**
   - Open the **Keyframe Editor**.
   - Use the lasso tool (box select) to grab all the keyframes you just set.
   - From the interpolation drop-down, choose **Ease In & Out**.
   - The motion now accelerates smoothly into each key and decelerates out of it.

> **Key Rule:** Linear interpolation between zoom keys looks mechanical. **Ease In & Out** is the single most effective change to make a zoom feel cinematic.

![Chart at 01:58:06](screenshots/davinci-resolve-full-course-3-hours/frame_0120_01-58-07.png)

---

## Fusion Composition Clip – Multi-Layer Masking with a Rectangle

### Setting Up the Graph

1. In **Edit → Effects**, drag a **Fusion Composition Clip** onto the timeline, then switch to the **Fusion** tab.
2. **Background:** Drag a **Background** node → connect to **MediaOut**.
   - Set the fill to a **4-Corner Gradient** (e.g., light gray top-left, dark gray bottom-right) for a subtle studio backdrop.
3. **Merge + Rectangle Mask:**
   - Press **Shift + Space** to add a **Merge** node.
   - Drag a **Rectangle** node onto the graph.
   - Connect the rectangle to the **Blue (mask) output** of the Background *and* to the **Blue output** of the Merge.
   - Adjust the rectangle: increase **Corner Radius** and reduce **Height** slightly to create a rounded, widescreen "monitor" shape.

### Masking Multiple Foreground Layers

| Layer | Connection Path | Why |
|-------|----------------|-----|
| Wheel image (Canva asset) | Transform node → **Green (Foreground)** of Merge 1 | Sits behind the car; masked by rectangle via the shared blue input |
| Car image | Transform node → **Green (Foreground)** of Merge 2 | Sits in front; needs its *own* rectangle mask connection |

- Because the car was added on a **second Merge** node, the original rectangle mask does **not** automatically apply to it. Drag the rectangle's output into the **Blue port of Merge 2** to enforce the same mask.
- Position both masked layers inside the rectangle bounds; anything outside is clipped, making them look like images displayed *on a screen*.

![Chart at 01:59:18](screenshots/davinci-resolve-full-course-3-hours/frame_0121_01-59-19.png)

> **Key Rule:** In Fusion, a mask (blue) input applies only to the Merge node it is wired into. Every additional foreground layer that needs the same mask requires its **own** blue-input connection—there is no automatic cascade across separate Merge nodes.

---

## Spline Animation with a Bounce

### Animating a Masked Layer with Overshoot

1. Select the **Transform** node controlling the wheel's vertical position.
2. Keyframe the **Y-offset** (or size) at the "rest" position.
3. ~9 frames later, keyframe the raised position.
4. A few more frames, keyframe back down past the rest position (overshoot).
5. Open the **Spline Editor**, click the intermediate (overshoot) key, and nudge its value up slightly; nudge the final key up a touch as well. This creates a subtle **bounce curve** rather than a flat ease.

![Chart at 02:00:23](screenshots/davinci-resolve-full-course-3-hours/frame_0122_02-00-24.png)

> **Key Rule:** A true bounce has **three** position keys (start → overshoot → settle). Adjusting the two middle spline handles gives you the deceleration that sells the "spring" without adding extra keyframes.

---

## Quick-Reference: Node & Shortcut Summary

| Action | Shortcut / Method |
|--------|-------------------|
| Insert Transform (or any node) after selection | **Shift + Space** |
| Add a node by dragging | Drag from node palette onto graph |
| Box-select multiple keyframes | Lasso / marquee in Keyframe Editor |
| Set interpolation | Drop-down in Keyframe Editor → **Ease In & Out** |
| 4-Corner Gradient | Background node → Fill → Gradient type |
| Mask a Merge layer | Connect source to the **Blue** port of the Merge |

## Keyframing Transform Properties for Animation

### Selecting & Keyframing Angle

1. Select the element (e.g., a wheel or turn indicator) on the **first frame** of the animation.
2. Open the **Transform** section and locate the **Angle** parameter.
3. Click the keyframe flag to set a starting value (e.g., **−85°**).
4. Advance the playhead to the frame where the element should "bounce" or change direction.
5. Set a keyframe at the **intermediate color-marked position** (blue marker).
6. Advance a few more frames and set a final keyframe at the **end position** (pink marker).

> **Key Rule:** Place intermediate keyframes at direction-change points so the motion reads as a "bounce" rather than a linear sweep.

### Keyframing X/Y Position (Matching Wheel Rotation)

1. Select the car element → expand **Transform** → expand both **Position X** and **Position Y**.
2. Set keyframes alternately:
   - Frame 9 → drag position **up**
   - A couple of frames later → drag position **down**
3. This mimics the vertical arc of a rotating wheel.

---

## Smoothing Spline Curves

After placing keyframes, open the **Spline Editor** for the affected property.

- **Problem:** A straight-line spline between keyframes produces a robotic, linear motion.
- **Fix:** Adjust the handle points so the curve **eases into a smooth arc** (like a gentle S or C shape) rather than a kinked line.

> **Key Rule:** For a wheel bounce, the position spline should look like a smooth "hump" — up, crest, and ease down.

![Chart at 02:01:19](screenshots/davinci-resolve-full-course-3-hours/frame_0123_02-01-20.png)

### Correcting the Angle Spline

- A **flat/straight** angle spline makes the wheel appear to spin continuously (undesirable).
- **Desired shape:** The middle keyframe is **pulled upward**, and the adjacent keyframe is **pulled downward**, creating a pause at the blue-marked angle before continuing to the pink-marked angle.

| Spline Shape | Result |
|---|---|
| Flat / straight line | Constant spin (wrong) |
| Middle key pulled up, next pulled down | Spins, **pauses briefly**, then continues (correct) |

---

## Enabling Motion Blur

1. Select the relevant node (e.g., Transform or Merge).
2. Go to **Node Settings → Motion Blur** → enable for both affected elements.
3. For text overlays, raise **Motion Blur Quality** to **4** for cleaner streaks.

> **Key Rule:** Motion blur is essential on fast keyframe moves (wheels, text slides) to avoid a "jittery" look at normal playback speed.

---

## Edge-Detect "Neon" Effect on the Wheel

1. On the wheel node, select **Media In** → **Shift + Space** → add an **Edge Detect** node.
2. Click **Edge Mask Overlay** to composite the outline over the original.
3. Adjust parameters:
   - **Brightness** → turn **down**
   - **Edge Width** → turn **down**
   - Slightly reduce brightness again for subtlety
4. The result is a **digitized neon glow** around the wheel's edges.

---

## Building Animated Text Overlays

### Adding Text via Merge + Transform

1. **Shift + Space** → add a **Merge** node.
2. Drag a **Text** node (e.g., "VEHICLE MODEL") into the merge.
3. Set font to **San Francisco Pro Display – Thin** (or desired typeface).
4. **Shift + Space** → add a **Transform** node; scale the text down and position it in a corner.

### Animating Text Slide

1. At the **first frame**, use the Transform node to drag the text **off-screen (down)**.
2. Keyframe the position.
3. Move to ≈ frame 10 → drag text **into the top position** → keyframe.
4. Move a few frames further → drag text **back down** → keyframe.
5. Open **Spline Editor** → smooth the curve so the slide eases in and out.

### Fade-In via Alpha Keyframing

1. Drag a **Background** (solid color) node and connect it to the text transform.
2. On the **first frame**, drag **Alpha** to **0** → keyframe.
3. Advance ≈ 5 frames → set **Alpha** to full (1.0) → keyframe.
4. The text now **fades in** over those 5 frames instead of popping on.

### Duplicating & Modifying the Second Text Layer

1. **Copy** the entire text + transform + fade-in node chain.
2. **Paste** it onto the timeline (hold **Shift** to snap).
3. Change the wording (e.g., to "TOYOTA") and adjust the font weight (Bold → Semi-Bold).
4. **Size up** the new text via its Transform node.
5. **Z-order fix:** If the new text overlaps the first, select each keyframe on the second Transform node and **drag the position down** so both lines are visible and stacked.

![Chart at 02:04:12](screenshots/davinci-resolve-full-course-3-hours/frame_0124_02-04-13.png)

> **Key Rule:** When stacking multiple animated text elements, always verify **all keyframes** on every Transform node, not just the first, to maintain consistent vertical spacing across the entire animation.

## Fusion Text Keyframing: Positioning and Sizing

### Copying a Transform Value Across All Key Frames

When you adjust a key-frame property (e.g., position or size on a **Transform node**), you can propagate the exact value to every other key frame on the same parameter:

1. Set the value on one key frame (e.g., drag position, adjust size).
2. **Copy** the numeric value displayed in the inspector.
3. **Paste** it onto each remaining key frame for that parameter.
4. Repeat for the second axis or parameter if needed.

> **Key Rule:** Pasting a value into a key frame overwrites only that parameter at that frame. It does **not** delete the key frame itself, so the animation timeline is preserved.

### Styling the Animated Text

| Property | Value Used | Purpose |
|----------|-----------|---------|
| Font | San Francisco Pro Rounded | Modern, rounded look |
| Weight | **Bold** | Increases legibility at small sizes |
| Color | Gray | Subtle, non-distracting label |
| Content | "Friday – 00:36 a.m." | Timestamp / metadata overlay |
| Size | Scaled down | Fits within the card layout |
| Height (transform) | Increased on all key frames | Gives the text vertical breathing room |

![Chart at 02:05:36](screenshots/davinci-resolve-full-course-3-hours/frame_0125_02-05-37.png)

---

## Creating a Pulsing Dot Indicator

### Node Graph Construction

1. **Merge node** – select the existing merge, press **Shift + Space**, add a second **Merge**.
2. **Background node** – add to the graph, set fill color to **blue**.
3. **Ellipse Mask** – apply to the background node to make it circular.
4. **Transform node** – add after the background (Shift + Space → Transform); scale the ellipse **quite small** so it reads as a dot.
5. Position the dot where desired on the card.

### Adding a Soft Glow

- Select the **background node** (not the merge), press **Shift + Space**, add a **Soft Glow** node.
- Increase the **glow intensity** substantially, then dial it back slightly to avoid overpowering the dot.

### Keyframing the Pulse

- On the **Transform node**, go to approximately **frame 10**.
- Key-frame the **Size** parameter and drag it to a very small value (dot nearly invisible).
- Move ~10 frames forward, key-frame Size again, and set it slightly larger.
- The result: a gentle **grow → shrink → grow** pulse.

> **Key Rule:** Key-frame *Size* on the Transform node, not the Ellipse mask, to keep the glow's relative intensity consistent throughout the pulse.

---

## Lining Up Multiple Animations in the Edit Tab

![Chart at 02:06:42](screenshots/davinci-resolve-full-course-3-hours/frame_0126_02-06-43.png)

- After rendering the first Fusion composition clip, switch to the **Edit** tab.
- **Cut** the clip at the boundary where the next animation begins.
- To create the preceding animation, **drag a new Fusion Composition clip** into the timeline slot immediately before the cut.
- Open that clip in the **Fusion** tab and build the second scene.

---

## Building a Card-Style Map Panel (Second Animation)

### Base Card

1. **Background node** – fill color set to **light gray**.
2. **Merge node** – connect the background into a merge (Shift + Space).
3. Add a second **Background node** (the card face):
   - Drag up the **Corner Radius** for rounded edges.
   - Drag down the **Width** and up the **Height** for a portrait card.
   - Set fill to **Four-Corner Gradient** and pick two shades of white for a subtle vignette.

![Chart at 02:07:15](screenshots/davinci-resolve-full-course-3-hours/frame_0127_02-07-16.png)

### SM Outline Node (Custom Asset-Pack Node)

- The **SM Outline** node is a community asset-pack tool that renders a stroked outline around a shape.
- Place it **underneath** the card face in the node graph.
- In the **User** tab: increase **Height** to match the card; decrease **Stroke** width slightly for a thin border.
- Add a **Transform node** behind it to fine-tune position.

> **Key Rule:** If you do not have the SM Outline node, you can approximate it by using a **Rectangle Mask** with a slightly larger size and a solid-fill background, or by using a **Glow** node on a thin-stroked shape.

### Embedding a Map Photo

1. Drag a **map image** into the graph.
2. Apply a **Rectangle Mask** to round its corners (drag up Corner Radius).
3. Decrease the mask **Height** so the image fills only the intended region.
4. **Duplicate the SM Outline** (Cmd + C, Cmd + V, hold **Shift** to keep alignment) so the same border style wraps the map.
5. Add another **Transform node** for the map layer: size up slightly, nudge down.
6. Fine-tune the rectangle mask height so the image aligns with the outline.

### Adding a Blue Accent Strip

1. On the top-level **Merge**, Shift + Space → add another **Merge**.
2. Drag in a new **Background** node:
   - Fill: **blue**, lightened slightly.
   - **Rectangle Mask**: high Corner Radius, reduced Height, moderate Width → creates a rounded pill/strip.
   - Add a **Transform node** to position the strip (typically at the bottom of the card).

![Chart at 02:08:41](screenshots/davinci-resolve-full-course-3-hours/frame_0128_02-08-42.png)

---

## Workflow Summary (Node Hierarchy for the Card Scene)

```
Background (light-gray canvas)
  └─ Merge
       ├─ Background (card face + 4-corner gradient + rounded rect mask)
       ├─ SM Outline (border, User tab tweaks)
       │    └─ Transform
       ├─ Map Photo (+ rounded rect mask + duplicated SM Outline)
       │    └─ Transform
       └─ Background (blue accent strip + rounded rect mask)
            └─ Transform
```

> **Key Rule:** Build bottom-up (background → mid → foreground) and use **multiple Merge nodes** to control z-order. Each additional Merge lets you insert a new layer without disturbing the layers already connected above it.

## Building an Animated Ride-Booking Widget in Fusion

### Overview

This segment demonstrates how to assemble a multi-layer animated card (styled like an Uber/ride-booking interface) entirely within DaVinci Resolve's **Fusion** page. The widget combines a map background, an animated car, a circular profile avatar, and stacked text labels, all composited through a hierarchy of **Merge nodes** and driven by **keyframed transforms**.

---

### Step 1 — Background Rectangle & Map Layer

1. Copy and paste a pre-built map animation sequence onto the timeline.
2. Select the **rectangle** shape and set its fill to the original **blue** background color.
3. Drag the rectangle's **width** down to the desired card width; adjust the **transform** to center it.

> **Key Rule:** Every visual element in a Fusion composition is a separate node. Layering is achieved exclusively through **Merge nodes**, not by overlapping shapes in a single node.

``

---

### Step 2 — Animated Text via PJT Elastic Follower

The **PJT Elastic Follower** is a Fusion power tool that makes text characters appear one-by-one with a springy, elastic motion.

| Parameter | Purpose |
|-----------|---------|
| Text content | The string to animate (e.g. "Uber") |
| Elastic amount | Controls the bounce/spring of each letter |
| Stagger | Delay between successive characters |

**Workflow:**

1. Press **Shift + Space** → search and add a **Merge** node.
2. Press **Shift + Space** again → search for **PJT Elastic Follower** and add it.
3. Connect the Follower's output to the Merge.
4. Type the desired text (e.g. *Uber*).
5. Press **Shift + Space** → add a **Transform** node to resize and reposition the text.
6. Size the text down to fit the card; nudge it into place with the Transform.

`![Chart at 02:09:15](screenshots/davinci-resolve-full-course-3-hours/frame_0129_02-09-16.png)`

---

### Step 3 — Car on the Map Road

To place a small car sprite that drives along a highlighted road on the map:

1. On the same Merge, press **Shift + Space** → add another **Merge**.
2. Drag in the **car clip** (a short looping video or image sequence) and connect it.
3. Press **Shift + Space** → add a **Transform** node.
4. Scale the car down and drag it over the **yellow road** path in the map.

> **Key Rule:** The car's motion is either pre-baked in the source clip or driven by keyframing the Transform's position along the road path. A separate Merge keeps the car isolated so it can be repositioned without affecting other layers.

`![Chart at 02:09:55](screenshots/davinci-resolve-full-course-3-hours/frame_0130_02-09-56.png)`

---

### Step 4 — Circular Profile Avatar

1. Press **Shift + Space** → add a **Merge**.
2. Drag in a **Background** node; set its color to a light gray.
3. Select the **circle** shape; optionally darken it slightly for contrast.
4. Press **Shift + Space** → add a **Transform** to scale the circle down to avatar size.
5. Duplicate the **SM Line** (a pre-made shape): **Cmd + C → Cmd + V** under the Background.
6. On the pasted shape, drag up the **height**, **width**, and **size** to match the circle's bounds.
7. Adjust the Transform to re-center the line inside the avatar.
8. Change the Background fill to a **Four-Corner Gradient** (shades of white → gray) for depth.

``

---

### Step 5 — Animated Character Head

To add a small character (an "old man's head") that mimics the existing SM Line animation:

1. Select the **SM Outline** node → **Shift + Space** → add a **Merge**.
2. Drag in the character's head footage; connect a **Transform** into the Merge.
3. The SM Outline's Transform drives the *container* motion; the head's own Transform fine-tunes the character's position within it.
4. Add another **PJT Elastic Follower** for the character's name label (e.g. *"Cage"* in dark gray).
5. Add a second, plain **Text** node for a secondary label (e.g. *"Saturday p.m."* in lighter gray, **SF Pro Rounded Bold**).
   - If the text is invisible, it is routed to the wrong output (blue vs. green) on the Merge. Reconnect it to the **green output**.
6. Position both labels beneath the character using their respective Transform nodes.

``

---

### Assembled Widget (Pre-Animation)

Before keyframing, the full node graph should render a static card containing:

- Blue background rectangle
- Map with animated road + car
- Circular profile avatar with gradient fill
- Character head + name + time label
- Title text ("Uber")

``

---

### Step 6 — Keyframing the Entrance Animation

1. Select the **main rectangle** (the card's outer shape).
2. Drag its **height** down to the collapsed/partial state.
3. Set a **keyframe** on the height parameter.
4. Advance roughly **5–6 frames**.
5. Drag the height back up to full size and set the second keyframe.
6. Before finalizing, verify the **SM Outline** is not clipping any child elements (adjust its bounds if necessary).

> **Key Rule:** Keyframe the *outermost container* (the rectangle) for the card's entrance/exit, and keyframe *inner Transform nodes* for parallax or secondary motion. This keeps the animation hierarchy predictable and each layer independently adjustable.

``

---

### Node Hierarchy at a Glance

```
Rectangle (background)
 └─ Merge ─┬─ Map clip (animated)
           ├─ Merge ── Car clip → Transform
           ├─ Merge ── SM Line / Circle (avatar)
           │            └─ Head clip → Transform
           ├─ PJT Elastic Follower ("Uber") → Transform
           ├─ PJT Elastic Follower ("Cage") → Transform
           └─ Text ("Saturday p.m.") → Transform
```

---

### Common Traps

- **Invisible text:** The label node is connected to the *blue* (background) output of a Merge instead of the *green* (foreground) output. Re-check every Merge's port routing.
- **Clipping child elements:** An outer SM Outline or rectangle resizes and crops inner layers. Always verify the parent shape's bounds contain all children after any rescale.
- **Forgetting a Transform:** Dropping a shape or clip directly into a Merge without an intermediate **Transform** means you lose individual position/scale control for that layer.
- **Keyframe drift:** Advancing too few frames between keyframes produces a jarring, high-speed snap. A 5–6-frame gap at 24 fps (~¼ s) gives a smooth ease.

---

### Quick Reference — Fusion Shortcuts Used

| Shortcut | Action |
|----------|--------|
| **Shift + Space** | Open the node search / add-node menu |
| **Cmd / Ctrl + C / V** | Copy / paste a node into the graph |
| **Shift + Drag** (on a pasted node) | Paste *below* the selected node in the stack |
| Click a Transform node's **center dot** | Activate position/scale drag mode |

## Keyframing & Transform Node Animation in DaVinci Resolve

This section covers building a multi-element animated intro (rectangles, a "car" shape, text, a profile picture, and a mouse-cursor button interaction) using **Transform nodes**, **Merge nodes**, and **keyframed properties** on the timeline.

---

### Core Concept: Keyframe Spacing Rhythm

The speaker uses a consistent **6–7-frame interval** between keyframes to create a snappy, overshoot-and-settle motion. The general pattern for every animated property is:

1. **Frame 1** – Set the starting value (often "oversized" or "undersized" to create anticipation).
2. **Frame 6–7** – Overshoot *past* the target value.
3. **Frame 12–14** – Settle *to* the final target value.

> **Key Rule:** Overshoot past the target, then settle back. This mimics a natural "bounce" and prevents the animation from looking flat or robotic.

---

### Rectangles – Height & Width Animation

**Height keyframes:**

| Frame | Action |
|-------|--------|
| 1 | Set initial height, keyframe |
| ~7 | Drag height to final desired position, keyframe |

**Width keyframes:**

| Frame | Action |
|-------|--------|
| 1 | Keyframe width at start value |
| 6 | Drag width *past* the target (overshoot) |
| 12–13 | Drag width back to the final target position |

`` — Rectangle after height keyframes applied.
`` — Rectangle after width overshoot-and-settle keyframes.

---

### "Car" Element – Size + Rotation Keyframes

The car is animated with two properties keyframed simultaneously:

1. **Frame 1:** Size all the way down + set rotation angle → keyframe **both**.
2. **Frame 6:** Size *past* the target (overshoot up) → keyframe.
3. **Frame 12–13:** Size down to final + rotate to final angle → keyframe.

`` — Car element after size/rotation animation completes.

---

### Motion Blur (Critical Finishing Step)

After animating any element:

1. Select the **Transform node** for that element.
2. Open **Settings** (click the gear icon on the node).
3. Enable **Motion Blur**.
4. Increase the blur amount if needed for faster moves.

> **Key Rule:** Apply motion blur to *every* transform node that has positional or scale keyframes. Without it, fast moves look choppy rather than fluid.

`` — Enabling motion blur in the Transform node settings.

---

### Zoom-In / Zoom-Out on Supporting Elements

For secondary shapes (e.g., background panels):

1. **Frame 1:** Size down → keyframe.
2. **Frame 6:** Size *bigger* than final (overshoot) → keyframe.
3. **Frame 12–13:** Size back down to final → keyframe.

Repeat the same 3-keyframe overshoot pattern for each element.

`` — Supporting elements after zoom keyframes.

---

### Profile Picture – Position, Size & Rotation

The profile picture uses **two separate Transform nodes** in its node graph:

| Property | Frame 1 | Frame 6 | Frame 12–13 |
|----------|---------|---------|-------------|
| **Position (Y)** | Drag down → keyframe | Drag up past target | Settle to center |
| **Size** | Slightly reduced → keyframe | Increased past target | Back to final |
| **Rotation** | Tilted → keyframe | – | Back to 0° |

Enable **motion blur** on both transform nodes.

`` — Profile picture after full position/size/rotation animation.

---

### Mouse Cursor Dragging a Button – The Most Complex Sequence

This is built by adding new nodes to the **Merge node**:

**Node setup:**
1. Select the Merge node → **Shift + Space** → add a new **Merge node**.
2. On the mouse/cursor clip → **Shift + Space** → add a **Transform node**.
3. Size the cursor down and position it to the lower-right of the button.

**Keyframe timeline (approximate):**

| Frame | Action |
|-------|--------|
| ~10 | Keyframe **X & Y position** (cursor at start) |
| ~25 | Drag cursor toward the button; size down slightly → keyframe X, Y, Size |
| ~20 (back 5) | Keyframe **Angle** (rotation) |
| ~30 | Rotate cursor spinning **right** (simulating approach) |
| ~35 | Rotate to "click" angle → keyframe Angle |
| ~35 | Keyframe **X & Y** (click position) |
| ~45–50 | Drag cursor to final resting spot → keyframe X, Y |
| ~50 | Keyframe **Angle** |
| ~55 | Spin cursor back to zero → keyframe |

> **Key Rule:** Breaking the animation into **approach → click → settle** sub-phases, each with its own 3-keyframe overshoot, makes the mouse movement feel deliberate rather than linear.

`` — Completed cursor-and-button animation preview.

---

### Quick-Reference: Node & Shortcut Cheatsheet

| Task | Shortcut / Action |
|------|-------------------|
| Add a node (Merge, Transform, etc.) | Select node → **Shift + Space** |
| Keyframe a property | Move to desired frame → adjust value → click the **diamond (◆)** next to the property |
| Enable Motion Blur | Transform node → **Settings (gear)** → tick **Motion Blur** |
| Animate text | Text elements in the Fusion page carry their own built-in keyframes; no extra Transform node needed |

---

### Common Traps

- **Forgetting motion blur** on fast-moving elements → choppy, staccard look.
- **No overshoot** (going straight to the target in one keyframe) → animation feels dead and mechanical.
- **Keyframing too far apart** (> 10 frames between keys without an intermediate overshoot) → loses the "snap" quality.
- **Not zeroing rotation** at the final keyframe → element ends up tilted when it should be level.
- **Animating text that already has built-in animation** → redundant and can cause double-movement; skip it.

## Animating UI Elements with Spline Keyframes

### Motion Blur & Spline Setup (Transform 11)

When animating a moving object (e.g., a mouse cursor), enabling **motion blur** on the transform node creates a realistic streak effect during fast movement.

**Steps:**

1. Select **Transform 11** in the node tree.
2. Open the **Spline** panel and enable motion blur on Transform 11.
3. Identify the keyframe that represents the object moving *forward* (toward the viewer). Select it and press **S** (scale) to reduce the size, simulating depth.
4. On the *arrival* keyframe, increase the scale again.
5. Press **S** on the intermediate keyframe to create a **fluid, eased motion** rather than a linear jump.

> **Key Rule:** When animating depth (forward/backward), always pair **position keyframes** with **scale keyframes** so the object grows as it approaches and shrinks as it recedes. A fluid S-curve spline between them avoids robotic movement.

### Button Click Animation (Transform 4)

To simulate a mouse clicking a blue button:

1. Go to **frame 35** (the instant of the click).
2. Select **Transform 4** (the blue button node).
3. Keyframe **X and Y position** at frame 35.
4. Jump to the frame where the mouse stops (the "rest" position).
5. Drag the button's position to match the new target.

The same method applies to **text elements** (Transform 5 and 4.1):

- Keyframe X/Y at the click frame (35).
- Drag position at the stop frame (55).

### Managing Spline Visibility

When multiple transforms share a spline, unnecessary nodes clutter the graph.

1. Open the **Spline** panel.
2. **Uncheck** Transform 5 and Transform 4.1 (remove their size curves if unneeded).
3. Uncheck **Transform 11** as well.
4. Select only the active transforms (e.g., Transform 5 + 4.1 position) and press **S** to animate them together with even motion.

> **Key Rule:** In the spline view, only the transforms you *actively need to animate* should remain checked. Hiding irrelevant curves reduces visual noise and prevents accidental edits.

![Chart at 02:18:09](screenshots/davinci-resolve-full-course-3-hours/frame_0131_02-18-10.png)

### Trimming the Animation on the Edit Page

Once the Fusion animation is polished, you must **cut it at the exact moment the action completes** (e.g., the mouse lifts off the button):

1. Return to the **Edit** tab.
2. Position the playhead at the lift-off frame.
3. **Cut** the clip there.
4. Drag the remaining segment to continue the timeline.

![Chart at 02:18:27](screenshots/davinci-resolve-full-course-3-hours/frame_0132_02-18-28.png)

---

## Background & Parallax Zoom Setup

### Gradient Background

To give the animation a clean, professional backdrop:

1. In the **Edit** tab, select the background clip and **turn off Alpha** on all outputs (make it fully opaque).
2. In **Effects**, drag a **Four-Color Gradient** onto the timeline.
3. Choose **different shades of white** for subtle depth without distracting the viewer.

### Adjustment-Clip Zoom (Parallax Effect)

1. Drag an **Adjustment Clip** over the animation.
2. Position it so it covers the relevant section.
3. Keyframe its position at the desired start point.
4. At **frame 1**, set **Zoom ≈ 1.4** (slightly zoomed in).
5. At the *end* keyframe, return zoom to 1.0 (or further out), creating a slow **zoom-out** as the animation progresses.
6. Repeat on a second segment: cut the clip, reset, keyframe at the new start (frame 1 → zoom 1.4 → zoom out to end).

### Easing the Keyframes

1. Select the first adjustment clip.
2. In the **Keyframes** panel, select **all keyframes**.
3. Apply **Ease In / Ease Out**.

> **Key Rule:** Always apply ease in/out to zoom keyframes. Linear zooms look mechanical; eased zooms feel like a camera dolly move and keep the viewer's eye comfortable.

![Chart at 02:19:39](screenshots/davinci-resolve-full-course-3-hours/frame_0133_02-19-40.png)

---

## 3D Composition in Fusion

### Node Graph Setup

To build a 3D scene (e.g., a metal TV in a news-report context):

1. Drag a **Fusion Composition** clip onto the timeline.
2. In the **Fusion** tab, press **Shift + Space** → add:
   - **Merge 3D**
   - **Render 3D**
3. Connect **Render 3D → Media Out**.
4. Press **Shift + Space** → add **Camera 3D** and connect it to **Merge 3D**.
5. Drag in the **3D TV asset** (located in the asset library) and connect it to **Merge 3D**.
6. Enable the **dual-viewer** button to monitor the merge node in real time.

![Chart at 02:20:14](screenshots/davinci-resolve-full-course-3-hours/frame_0134_02-20-15.png)

### Scaling & Camera Positioning

| Action | Node | Setting |
|---|---|---|
| Scale the TV | 3D TV node | **0.004** (very small, like a distant object) |
| Pull the camera back | Camera 3D | Drag Z-axis backward and Y-axis upward |

The small scale plus the camera pull-back makes the TV appear as a miniature object on a surface, suitable for a "breaking news" graphic.

![Chart at 02:20:35](screenshots/davinci-resolve-full-course-3-hours/frame_0135_02-20-36.png)

### Render Settings & Lighting

1. Select the **Render 3D** node.
2. Set **Render Type → Hardware Rendered**.
3. Enable **Lighting** and **Shadows**.
4. Press **Shift + Space** → add a **Spotlight**.
5. Connect the spotlight to **Merge 3D**.

**Adjusting the spotlight:**

- Open the **Transform** tab on the spotlight node.
- Set **Rotation to −80°** (light comes from above/front).
- Drag the light upward in the viewport until the TV surface is illuminated.
- In the **Controls** tab, increase the **cone angle** for a softer, wider light spread.

![Chart at 02:21:02](screenshots/davinci-resolve-full-course-3-hours/frame_0136_02-21-03.png)

### Applying a Texture

1. Load a **metal PNG** (e.g., sourced from Canva).
2. Connect it as a **texture** on the TV node in the merge graph.
3. Re-adjust the spotlight position/intensity so the metal surface reflects light realistically.

> **Key Rule:** A texture alone won't look three-dimensional without **at least one directional light source** and **enabled shadows**. The interplay of light, shadow, and material map is what sells the 3D illusion.

---

## Quick Reference: Key Shortcut & Workflow Summary

| Shortcut / Action | What It Does |
|---|---|
| **S** (in spline view) | Toggles scale keyframes on the selected transform |
| **Shift + Space** | Opens the "Add Node" dialog in Fusion |
| **Four-Color Gradient** | Subtle white-shade background layer |
| **Adjustment Clip** | Non-destructive zoom/ease layer over existing clips |
| **Hardware Rendered + Lighting + Shadows** | Real-time 3D lighting pipeline in Fusion |

## Building a Multi-Object 3D Room Scene in Fusion

This section demonstrates how to assemble a complete 3D interior scene (desk, TV, lamp, chair, wall, and a video image plane) within a single **Merge** node in DaVinci Resolve's Fusion page, and how to light it realistically.

### Adding 3D Assets to a Single Merge

Every 3D object, light, and camera in Fusion lives under one **Merge 3D** node. The workflow for each new asset is:

1. **Drag** the asset (3D object, light, shape, image plane) from the tool palette into the node graph.
2. **Connect** its output to the Merge 3D input.
3. Open **Transform** on that node and set **Scale** to 0 (this collapses the object so you can position it freely before revealing it).
4. In the **3D Viewer**, drag the object to its desired position.

> **Key Rule:** Always zero the scale first, then reposition, then scale back up. This prevents the object from flying in from the wrong size and makes placement intuitive.

![Chart at 02:21:35](screenshots/davinci-resolve-full-course-3-hours/frame_0137_02-21-36.png)

### Positioning the Desk, TV, and Camera

- The **desk** and **TV** are placed first; the TV sits on top of the desk, slightly toward the front.
- The **camera** node is dragged upward in the viewer to frame the scene from a slightly elevated angle.

### Adjusting the Main Spotlight

The default spotlight that ships with the 3D scene often casts a too-narrow, too-bright cone. Two control adjustments fix this:

| Parameter | Where | What to Change | Why |
|---|---|---|---|
| **Cone Angle** | *Controls → Spotlight* | Increase | Widens the light footprint so the whole desk area is lit |
| **Intensity** | *Controls → Spotlight* | Decrease | Lowers overall brightness to avoid blown highlights |

### Applying Texture Maps to 3D Surfaces

Textures are ordinary 2D images (PNG, JPG) dragged in as separate nodes and connected to the **Surface** input of a 3D object.

- A **wood-grain PNG** is connected to the desk's surface input → the desk now shows a realistic wood finish.
- A **silver PNG** is connected to the lamp's surface input → the lamp appears metallic.

> **Key Rule:** One texture node can feed multiple 3D objects. You do not need a separate image for each object; simply connect the same texture output to each object's *In 2 / Surface* input.

### Simulating a "Lamp On" Effect

To make the 3D lamp look as though it is switched on:

1. Press **Shift + Space** and search **Spotlight**.
2. Before connecting it to the merge, open **Transform → Rotation** and set the **Y-axis to −90°** so the light faces straight down.
3. Position the spotlight just inside the lamp geometry.
4. Connect it to the merge.
5. In **Controls**, increase both the **cone angle** and the **soft-edge angle** so the light spills out as a soft, warm pool rather than a hard circle.

![Chart at 02:22:43](screenshots/davinci-resolve-full-course-3-hours/frame_0138_02-22-44.png)

### Adding a Video as an Image Plane

To composite a live-action "talking person" clip into the 3D scene as if it were playing on the TV:

1. Drag the **MP4** file into the node graph.
2. Add an **Image Plane 3D** node and connect the video to its input.
3. Drag the image plane into the 3D Viewer so only that object is visible.
4. Press **Shift + Space**, add a **Crop** node, and trim the video to a near-square aspect ratio so it fits the TV bezel.
5. Connect the cropped image plane to the Merge.
6. In the full merge view, use **Transform → Scale** to size the video down and place it in front of the TV.

**Fixing the dark image plane:**
Because the image plane is a 3D surface, the scene's spotlights can shadow it. To force the video to remain bright regardless of scene lighting:

- Select the image plane node.
- Go to **Controls → Lighting**.
- Uncheck **"Affected by Lights."**

> **Key Rule:** Any 3D surface you want to behave as an "emissive" element (screens, signs, monitor displays) should have *Affected by Lights* disabled; otherwise the surrounding scene lighting will darken it.

### Adding a 3D Chair

The chair follows the same pattern:

1. Drag in a **3D chair** asset → connect to merge.
2. Zero the scale, position it to the side under the desk, rotate it slightly, and scale it smaller.
3. Connect a **second wood-grain PNG** to its surface input for texture.

![Chart at 02:24:05](screenshots/davinci-resolve-full-course-3-hours/frame_0139_02-24-06.png)

### Positioning the Scene Camera

Before adding the background wall, the camera is manually framed:

- **Rotate** the camera's **Y-axis** to angle it toward the scene.
- **Dolly / zoom** back slightly so all objects fit in frame.

This establishes the starting view that the final render will use.

### Creating a Background Wall

1. Press **Shift + Space** → add a **Shape 3D** node.
2. Connect it to the merge. The default shape is a flat plane, which works as a wall.
3. In **Transform**, drag the plane far back (Z-axis) and **scale it up** until it fills the background.
4. **Rotate the Y-axis** to a slight angle so the wall is not perfectly perpendicular to the camera, adding depth.
5. Drag in any **background image** (it will not be highly visible) and connect it to the plane's surface input.

![Chart at 02:24:49](screenshots/davinci-resolve-full-course-3-hours/frame_0140_02-24-50.png)

### Lighting the Whole Scene with a Directional Light

The background wall and far objects remain dark because the spotlights do not reach them. A **Directional Light** solves this:

1. Add a **Directional Light** node → connect to the merge.
2. Everything in the scene instantly illuminates.
3. **Reduce intensity** substantially so the directional light acts as a gentle fill rather than a harsh key.
4. **Change the color** to a cool off-white / pale blue to shift the overall mood.
5. **Rotate the Y-axis** of the directional light to angle the fill light from a natural direction (e.g., upper-left).

> **Key Rule:** In a typical 3D interior, use **one or two spotlights** for localized, dramatic effects (the lamp, a desk lamp) and **one directional light** as a low-intensity ambient fill. This two-layer approach avoids flat, lifeless lighting while keeping contrast.

![Chart at 02:25:08](screenshots/davinci-resolve-full-course-3-hours/frame_0141_02-25-09.png)

### Quick-Reference Node Checklist

| Scene Element | Node Type | Texture / Lighting Note |
|---|---|---|
| Desk | 3D object | Wood PNG on surface |
| TV | 3D object | — |
| Lamp | 3D object | Silver PNG on surface |
| Lamp glow | Extra spotlight | Positioned inside lamp, wide soft cone |
| Video on TV | Video → Image Plane 3D → Crop | *Affected by Lights* unchecked |
| Chair | 3D object | Second wood PNG |
| Wall / backdrop | Shape 3D (flat plane) | Background image on surface |
| Ambient fill | Directional light | Low intensity, cool color, Y-axis rotated |
| Camera | Camera 3D | Y-axis rotated, dollied back |

All of the above are children of a single **Merge 3D** node, which composites them into one 3D scene before the final camera renders the frame.

## 3D Parallax & Camera Animation in Fusion

### Concept

Building a pseudo-3D scene by layering assets at different Z-depths and animating a **virtual camera** through the composition. The further back a background element sits, the greater the **parallax effect** (apparent shift) when the camera moves. Adding subtle **shadows** beneath foreground elements reinforces the sense of depth.

### Execution Steps

1. **Select the camera node** and open its **Transform** tab.
2. On the **first frame**, keyframe every transform parameter (Position X/Y/Z, Rotation, Scale) so the starting position is locked.
3. Jump to the **last frame** of the clip and reposition the camera to the desired ending point.
4. **Scale the background asset significantly larger** so that the camera's travel path stays within the visible frame throughout the move.
5. With the camera still selected, open the **Spline** panel, check all parameter boxes, hover over each value, and press **S** to convert the linear keyframes into **spline-interpolated curves**. This produces a smooth ease-in/ease-out camera drift instead of a robotic constant-speed move.

> **Key Rule:** The background must be oversized (often 2–3× the frame) so that panning or dollying the camera never reveals an edge of the asset.

![Chart at 02:25:34](screenshots/davinci-resolve-full-course-3-hours/frame_0142_02-25-35.png)

### Common Traps

- **Forgetting to spline the keyframes** → the camera moves at a constant, mechanical speed. Always press **S** on every parameter.
- **Background not scaled up enough** → visible crop edges appear mid-clip. Preview the full camera path before finalising.
- **Keyframing on the wrong frame** → set the "from" key on frame 1 and the "to" key on the last frame of the clip, not in the middle.

---

## Cinematic Color Grade (Color Page)

### Workflow

1. In the **Edit** tab, drag the source audio under the video clip on the timeline.
2. Go to **Effects → Adjustment Clip** and place an **adjustment clip** above the video so a single colour node affects every clip beneath it.
3. Switch to the **Color** page, right-click the node tree, and add a **Node Corrector**.
4. **Shift-drag** the corrector node so it sits in the desired position in the chain.
5. On the corrector, load a **LUT** (look-up table) to establish the base cinematic tone.
6. On a separate node:
   - Raise **temperature toward orange** for a warm, filmic cast.
   - Increase **saturation** modestly.
7. Add **Zoom Blur** with a high **Center Exclusion** value so only the outer edges blur while the centre stays sharp.
8. Add a **Vignette** and raise both **Size** and **Softness** for a gentle darkening at the corners.

![Chart at 02:26:14](screenshots/davinci-resolve-full-course-3-hours/frame_0143_02-26-15.png)

### Optional Enhancement

Place **particles** on an **Image Plane** positioned *behind* the main subject (e.g., behind a TV screen). Because the camera moves through the scene, the particles exhibit a 3-D parallax drift that heightens the illusion of depth.

> **Key Rule:** An adjustment clip sits *above* all footage in the timeline; any node work done on it affects every clip below it simultaneously, saving repetitive colour work.

---

## Quick Street / Building 3D Scene

### Asset Breakdown

| Element | Source / Type | Key Detail |
|---|---|---|
| Streets & buildings | Single large 3-D asset | Scaled to ≈ 0.0000003 in Fusion |
| Thumb tacks | 3-D asset, recoloured red | Keyframed to float downward over ~30 frames |
| Grid overlay | PNG downloaded from Canva | Mapped onto an Image Plane, duplicated to form two "walls" → box shape |
| Honda Civic car | 3-D asset from the pack | Connected to the **Merge** node, positioned in the scene |
| Ambient light | Built-in light node | Controls overall scene brightness |
| Spotlight | Built-in light node | Placed at **−80°**; angle can be swept back-and-forth for different looks |

### Execution Steps

1. Drag the **giant street/building asset** into the viewer. Because it is enormous, immediately scale it down (≈ 0.0000003) so it fills the frame correctly.
2. Add a **camera** node; the scene already reads as a 3-D street at this point.
3. Drop in the **thumb-tack 3-D assets**, recolour them red in the viewer.
4. On the **Transform** tab, keyframe all parameters on frame 1; jump ~30 frames ahead and drag the position downward. On playback the tacks gently float down.
5. Map the **grid PNG** onto an Image Plane, position it as a "wall," duplicate it, and rotate to form a box enclosure.
6. Drag the **Honda Civic** 3-D model in, connect it to the **Merge** node, and place it on the street.
7. Add two lights:
   - **Ambient light** – raises global brightness.
   - **Spotlight at −80°** – create directional highlights; sweep the angle to shift the mood.

![Chart at 02:26:57](screenshots/davinci-resolve-full-course-3-hours/frame_0144_02-26-58.png)

![Chart at 02:27:52](screenshots/davinci-resolve-full-course-3-hours/frame_0145_02-27-53.png)

![Chart at 02:28:07](screenshots/davinci-resolve-full-course-3-hours/frame_0146_02-28-08.png)

> **Key Rule:** When an asset is orders of magnitude larger than your frame, scale it down *first* before adding a camera. Working at full scale makes positioning and keyframing extremely difficult.

---

## First Fusion Animation – Rounded Rectangle Card (In Progress)

### Step-by-Step Setup

1. Place a **Fusion composition clip** on the timeline, open the **Fusion** tab.
2. Drag a **Background** node; connect its output to **Media Out**. Set its colour to **white**.
3. Select the Background node, press **Shift + Space** to insert a **Merge** node between it and Media Out.
4. Drag a second **Background** node and connect it to the top input of the Merge. Set its colour to **light gray**.
5. On the light-gray Background, activate the **Rectangle Mask** (square icon):
   - Drag **Height** downward to create a horizontal band.
   - Drag **Corner Radius** upward to round the edges → rounded-rectangle card shape.
6. Select the white Background, press **Shift + Space** again and insert a **Drop Shadow** node. Reduce the **Drop Distance** for a subtle, close shadow.

![Chart at 02:28:46](screenshots/davinci-resolve-full-course-3-hours/frame_0147_02-28-47.png)

> **Key Rule:** **Shift + Space** in Fusion inserts a node of the last-used type at the current selection point in the node graph. It is the fastest way to chain nodes without navigating the Effects toolbar each time.

### Identification Criteria for a Clean Card Look

- Background (base) = pure white, fills the entire frame.
- Foreground card = light gray, constrained by a rectangle mask with generous corner radius.
- Drop shadow = short distance, soft spread, offset slightly downward to imply the card "floats" above the base.

---

## Suggested Particle Depth Trick (Recap)

| Layer (back → front) | Purpose |
|---|---|
| Particles on Image Plane | Adds 3-D parallax drift during camera moves |
| Main subject (e.g., TV) | Focal element |
| Foreground shadow / occluder | Grounds the subject in the scene |

Position the particle plane *behind* the subject so the moving camera reveals layered motion, reinforcing the illusion of real 3-D space.

## Frosted Edge Effect (Fusion Node Graph)

### Building the Effect

1. Select the **background** node → `Shift + Space` → add an **Edge Detect** node.
2. Click the **Edge Mask Overlay** checkbox on the Edge Detect node.
3. Adjust parameters:
   - **Width** – drag down
   - **Brightness** – drag down
   - **Blur** – increase slightly
4. Result: a soft, frosted edge appears around the background shape.

> **Key Rule:** The Edge Mask Overlay converts the edge-detection output into a luminance mask that the overlay composites back onto the original shape, producing the "frosted border" look without manual paint work.

![Chart at 02:29:14](screenshots/davinci-resolve-full-course-3-hours/frame_0148_02-29-15.png)

---

## Transform-Node Hierarchy (Parent–Child Control)

### Concept

In the Fusion node graph, a **Transform node** placed *upstream* (to the left) of a merge chain controls the position, scale, and rotation of **everything merged downstream** of it.

### Execution Steps

1. Add a **Drop Shadow** node to the background → `Shift + Space` → add a **Transform** node.
2. Drag the Transform node to the **bottom** of the graph so it sits between the background and the merge chain.
3. All subsequent **Merge nodes** inserted to the right of this Transform will inherit its positional control.

![Chart at 02:29:52](screenshots/davinci-resolve-full-course-3-hours/frame_0149_02-29-53.png)

### Practical Implication

| Node | Role |
|---|---|
| Transform (parent) | Controls the outer "box" – move/scale the whole composition |
| Merge (child layers) | Stack individual elements (emoji, text, flag) inside that box |
| Transform on individual element | Override the parent for per-element positioning |

> **Key Rule:** Any Merge node placed *between* a parent Transform and its downstream consumers will be governed by that parent Transform. Add a per-element Transform after the Merge to regain independent control.

---

## Layering Elements with Merge Nodes

### Standard Merge Pattern (Repeat for Each Element)

1. Select the last **Merge** in the chain → `Shift + Space` → add a **new Merge** node.
2. Drag the desired source (emoji, text node, background) into the graph and connect it to the new Merge's input.
3. `Shift + Space` on the new source → add a **Transform** node for individual sizing/positioning.

### Elements Added in This Example

| Element | Source | Transform Adjustment |
|---|---|---|
| AI-generated emoji | Still image | Dragged to the side |
| Animated text ("PJT Elastic Follower" preset) | Third-party preset | Color changed to dark gray |
| Flag emoji | AI-generated image | Sized down |
| Label text ("Poland") | Standard Text node | Lighter gray, sized down, positioned below flag |
| Blue background + circle mask | Background node + Circle Mask | Circle sized/positioned via Transform |

> **Key Rule:** A **Text node** (`Shift + Space` → search "Text") with a **San Francisco Pro Display** font is the default fallback when you do not want to purchase animated text presets (available for ~$10, linked in the course description).

---

## Keyframed Bounce Animation

### Concept

Simulate a "pop-in" or "bounce" by keyframing the **width** (or scale) parameter with an overshoot-and-settle pattern.

### Steps (Width Bounce on the Rectangle)

1. Go to **frame 1** → drag **Width** down to the starting (narrow) value → **Keyframe**.
2. Advance **8 frames** → drag Width **past** the final target (overshoot).
3. Advance **6 frames** → drag Width **below** the final target (undershoot).
4. Advance **4 frames** → set Width to the **final resting value**.
5. The resulting curve: small → large → small → final.

### Steps (Size Bounce on the Head Transform)

1. Frame 1 → **Size** keyframed at minimum.
2. +8 frames → Size up (overshoot).
3. +6 frames → Size back down.
4. +4 frames → Size to final value.

> **Key Rule:** The 8-6-4 frame rhythm (overshoot → undershoot → settle) mimics a damped spring. Adjust the relative magnitudes of the overshoot/undershoot to make the bounce feel tighter or more exaggerated.

---

## Motion Blur on Animated Nodes

### Execution

1. Select the **Transform** node that carries the keyframed animation.
2. Open its **Settings** panel.
3. Enable **Motion Blur** and increase **Quality** (or the blur amount) to a visible level.
4. Repeat for any other node that animates (e.g., the rectangle width bounce).

> **Key Rule:** Motion blur is applied **per-node** in Fusion. Each Transform node that has keyframed position/scale must have its own Motion Blur enabled; there is no single global toggle.

---

## Adding a Circle-Masked Background

1. Select the top-level **Merge** → `Shift + Space` → add a **Merge** node.
2. Drag a **Background** node into the graph; set its color to **blue**.
3. Apply a **Circle Mask** to the blue background.
4. `Shift + Space` on the Background → add a **Transform** node to control the circle's **size and position** independently.

---

## Common Traps & Troubleshooting

- **Forgetting the per-element Transform:** If you connect a source directly to a Merge without inserting a Transform, the element sits at full canvas size and cannot be repositioned without affecting the whole stack.
- **Parent Transform scope:** A Transform placed *above* the merge chain (to the left) will scale/move every child element simultaneously. If only one element should move, insert a second Transform *after* the specific Merge.
- **Keyframe spacing:** Uneven frame counts between overshoot, undershoot, and settle frames produce a jerky, non-organic bounce. Keep the 8-6-4 (or proportional) spacing consistent.
- **Motion Blur not appearing:** Verify that the Transform node's Settings panel actually has Motion Blur toggled on *and* that the keyframed parameter is changing between frames. A static value produces no blur.
- **Edge Mask Overlay direction:** Dragging Width/Brightness *up* instead of *down* inverts the frosted effect, turning it into a solid border rather than a soft glow.

## Animating a Realistic Bounce in DaVinci Resolve (Fusion)

This section covers creating a natural-looking bouncing-ball animation using keyframes, spline controls, and reactive impact effects on a **Merge node** in the Fusion compositor.

---

### Keyframing Bounce Positions (the 8-Frame Rule)

The foundational technique for a multi-bounce sequence is to position the ball (a circle shape) at a new keyframe every **8 frames**.

**Step-by-step sequence demonstrated:**

1. **Frame 14** – Position the circle to the side and slightly up; set a keyframe.
2. Advance **8 frames** (frames 15 → 23) – Move the circle down until it nearly touches the surface.
3. Advance **8 frames** – Bring the circle up and over to the opposite side.
4. Advance **8 frames** – Bring it back down to the surface.
5. Repeat the up / down / across pattern for as many bounces as needed.

> **Key Rule:** An 8-frame interval (at 24 fps) produces roughly a ⅓-second beat per bounce, which reads as a natural, medium-speed bounce. Adjust the interval for faster or slower rhythms.

`![Chart at 02:33:11](screenshots/davinci-resolve-full-course-3-hours/frame_0150_02-33-12.png)`

---

### Smoothing the Motion with Spline Controls

Raw keyframes produce a **linear (straight-line) interpolation**, which looks robotic. To fix this:

1. Open the **Spline** panel.
2. Select **Transform 6** (the transform track driving the ball's position).
3. Manipulate the **Bezier handles** on each keyframe while watching the playback in real time.

#### Physics Principles Applied to Spline Curves

| Segment of the Bounce | Desired Velocity | Spline Shape |
|---|---|---|
| Start of a fall | **Fast** (gravity accelerates) | Steep / nearly straight curve |
| Reaching the peak | **Slow → Stop** | Flattened curve (handle pulled in) |
| Start of the next fall | **Slow → Fast** (mirror of peak) | Curve that starts flat, then steepens |
| Hitting the ground | **Fast impact** | Steep curve into the keyframe |

- To make a fall **faster**, drag the incoming handle outward and the outgoing handle inward (and vice-versa on the next keyframe).
- To make the peak **slower**, spread the handles on the peak keyframe so the curve flattens.
- Always **mirror the curve** on the descent side so the ball decelerates at the top and accelerates back down.

`![Chart at 02:34:26](screenshots/davinci-resolve-full-course-3-hours/frame_0151_02-34-27.png)`

> **Key Rule:** The velocity at every bounce peak should be near-zero (flattened spline). The velocity at every ground contact should be at its maximum (steep spline). This mimics gravitational physics.

---

### Adding Motion Blur

After the spline is smoothed:

1. Go to **Settings → Motion Blur** on the circle/transform node.
2. **Increase the quality** slider to reduce banding artifacts.

The ball now shows directional smear during fast segments and sharpens at the peaks, making the bounce read as a real object in motion.

``

---

### Softening Sharp Bounce Peaks

A real ball does **not** reverse direction in a perfectly sharp V-shape. To round the impact:

1. In the spline, select the **peak (corner) keyframe**.
2. **Spread the incoming and outgoing handles** apart so the path curves gently through the apex instead of kinking.
3. Repeat for every bounce peak.

The result is a smooth, slightly rounded bounce arc rather than a jagged zig-zag.

`![Chart at 02:35:50](screenshots/davinci-resolve-full-course-3-hours/frame_0152_02-35-51.png)`

---

### Reactive Impact Animations (Squash & Stretch on the Widget)

The element the ball bounces off should **react** to each hit. Because all sub-elements were placed on the **same Merge node**, a single Transform animation moves them together.

**Per-impact keyframe pattern (3-frame micro-animation):**

| Frame offset | Parameter | Value | Purpose |
|---|---|---|---|
| Frame before contact | Angle, Size, Center X/Y | **Baseline** (0°, 1.0, original pos) | Resting state |
| +3 frames (impact) | Angle | Rotate toward the hit direction | Tilt the widget |
| +3 frames (impact) | Size | **Slightly < 1.0** (e.g. 0.9) | Squash effect |
| +3 frames (rebound) | Angle | Return to **0°** | Settle back |
| +3 frames (rebound) | Size | Return to **1.0** | Restore shape |

- The **3-frame** offset (vs. the 8-frame bounce interval) is used because the ball is moving fast at impact; a shorter window keeps the reaction snappy.
- Repeat the pattern for every subsequent bounce, adjusting the rotation direction to match which side of the widget is struck.

`![Chart at 02:37:02](screenshots/davinci-resolve-full-course-3-hours/frame_0153_02-37-03.png)`

> **Key Rule:** Keyframe the impact on the **frame just before** the ball visually touches the widget, then resolve the reaction within 6 frames (3 in + 3 out). This keeps the squash/stretch synchronized with the ball's position.

---

### Why the Merge Node Matters

All ball, shadow, and widget elements were parented under a **single Merge node** before animating. This guarantees that:

- Rotating the Merge node's **Angle** pivots every child element around the same origin.
- Scaling the Merge node's **Size** squashes or stretches the entire group uniformly.
- No element can drift out of sync during the impact micro-animation.

---

### Common Traps & Fixes

| Mistake | Symptom | Fix |
|---|---|---|
| Linear spline left unsmoothed | Ball teleports between positions; no acceleration | Always open the Spline panel and shape every handle |
| Peak not flattened | Ball "hoots" through the top with no hang time | Spread the handles at the peak keyframe until the curve is near-horizontal |
| Motion blur off or low quality | Stuttery, frame-by-frame stepping | Enable Motion Blur and raise quality; test at full speed |
| Sharp V-shape at bounce | Looks like a polygon, not a ball | Round each peak by spreading handles apart |
| Widget doesn't react | Ball passes through a static prop | Add the 3-frame squash/tilt keyframes on the Merge node Transform |
| 8-frame interval too slow/fast | Bounce feels floaty or frantic | Adjust to 6 frames (faster) or 12 frames (slower) to match the scene tempo |

---

### Quick-Reference Checklist

1. ☐ Keyframe ball position every **8 frames** in an up-down-cross pattern.
2. ☐ Open **Spline → Transform** and shape handles: steep at ground, flat at peak.
3. ☐ **Round** every peak so the path has no hard corners.
4. ☐ Enable **Motion Blur** and raise quality.
5. ☐ On the **Merge node**, add 3-frame squash/tilt reactions at each impact.
6. ☐ Scrub the full timeline to verify the ball and widget move as a synced unit.

## Blue Light Burst Effect – Ball-Hit Animation

### Concept
When a ball strikes a widget, a **burst of blue light** radiates outward from the point of impact. The effect sits *behind* the widget on the compositing stack so the widget occludes the light.

### Building the Burst (Step-by-Step)

| Step | Action | Purpose |
|------|--------|---------|
| 1 | Select the **Background** node behind the widget → `Shift+Space` → add a **Merge** node | Creates a layer *behind* the widget merge |
| 2 | Add a second **Background** node → connect to the new merge → set color to blue, apply a **Circle Mask** | Defines the initial small blue orb |
| 3 | `Shift+Space` → add a **Transform** node to that background | Allows keyframing size/position |
| 4 | Shrink the ball's size until it is tiny; position it at the exact frame of first impact | Sets the "start" state |
| 5 | Keyframe **Size** over ~8 frames, dragging up to full-screen | Creates the radial expansion |
| 6 | In the Transform node's **Settings**, enable **Motion Blur** | Smooths the fast expansion so it reads as a light flash rather than a hard cut |
| 7 | Back on the first impact frame, keyframe the **Background color** over the same 8 frames, turning all color values to **black (transparent)** | The burst fades out as it expands |

> **Key Rule:** The blue burst must live on a merge node *behind* the widget's own merge so the widget naturally occludes the light. Positioning the layer order incorrectly will make the light appear in front of the solid object.

`![Chart at 02:37:40](screenshots/davinci-resolve-full-course-3-hours/frame_0154_02-37-41.png)`

`![Chart at 02:37:54](screenshots/davinci-resolve-full-course-3-hours/frame_0155_02-37-55.png)`

### Duplicating the Effect for Subsequent Hits

1. **Select** the entire burst node group (Transform 7_1 + Background 4_1).
2. `⌘ + Copy` → click the target area in the node tree → `⌘ + Paste`.
3. Hold **Shift** while dragging the pasted group into the timeline to duplicate the clip.
4. Open the **Spline Editor**; uncheck every track except the two that belong to the new duplicate (e.g., `Background 4_1` and `Transform 7_1`).
5. Drag the animation keyframes to the new impact frame (e.g., frame 38 for the second hit, frame 54 for the third).
6. Uncheck the temporary spline tracks once repositioned.

> **Key Rule:** In the Spline Editor, *uncheck every unrelated track* before dragging. Failing to do so will accidentally move other keyframes (text animations, widget motion) to the wrong frame.

`![Chart at 02:39:00](screenshots/davinci-resolve-full-course-3-hours/frame_0156_02-39-01.png)`

### Common Traps

- **Too-short animation window:** 8 frames may feel abrupt at 24 fps (~0.33 s). Adjust to 10–12 frames for a softer glow.
- **Forgetting motion blur:** Without it the expansion looks like a hard circle scaling up rather than a light flare.
- **Layer order error:** Placing the burst *in front* of the widget merge makes it glow over the solid object, breaking the illusion.
- **Spline cross-talk:** Not isolating tracks in the Spline Editor shifts unrelated animations.

---

## New Fusion Composition – Animated Background (Grid + Vignette + Gradient Overlay)

### Goal
Create a stylised, slowly-moving background for a title/section card: a faint grid, a vignette darkening the edges, and a soft animated color gradient sweeping across the frame.

### Step-by-Step Build

1. **Fusion Composition Clip**
   - Drag a **Fusion Composition** clip onto the Edit timeline.
   - Open the **Fusion** tab.
   - `Shift + Space` → **Background** → connect to **Media Out**. Leave color black for now.

2. **Grid Overlay**
   - `Shift + Space` → **Grid** node.
   - Increase **Column Cells** to taste.
   - Lower **Major Line Width** and shift the color to a very light shade so lines are *barely visible*.
   - Connect Grid → Background.

`![Chart at 02:39:55](screenshots/davinci-resolve-full-course-3-hours/frame_0157_02-39-56.png)`

3. **Vignette (Edge Fade)**
   - `Shift + Space` → **Vignette** node, placed after the Grid.
   - Increase **Softness** so the grid lines dissolve smoothly toward the frame edges rather than hard-cropping.

4. **Animated Color Gradient**
   - Import an **MP4** of slowly shifting colors (stock "color wash" footage).
   - `Shift + Space` → **Blur** node connected to the video source; raise **Blur Size** until the colors are fully diffused (no visible edges or motion artifacts).
   - On the blurred video's **Media In 1** node, select the **Rectangle Mask**.
   - Push **Corner Radius** to maximum → the rectangle becomes an oval.
   - Reduce **Height** so the oval is a horizontal band.
   - Increase **Soft Edge** to ~20–40 px for a gradual fade at top/bottom.
   - Add a **Transform** node above the masked band and scale it up slightly so it overflows the frame, preventing hard mask edges.
   - Merge the gradient band into the main composite (over the black background + grid + vignette).

`![Chart at 02:41:12](screenshots/davinci-resolve-full-course-3-hours/frame_0158_02-41-13.png)`

### Node Graph Summary

```
Background (black)
   └─ Grid (faint lines)
        └─ Vignette (soft edge fade)
             └─ Merge ─┐
                       │
   Video (color wash) ─┤
     └─ Blur           │
          └─ Media In 1 (Rect Mask, oval)
               └─ Transform (scale up)
                    └────────── Merge ──► Media Out
```

### Identification & Execution Quick-Reference

| Element | Key Parameters | Typical Values |
|---------|---------------|----------------|
| Grid | Column Cells, Major Line Width, Color | 6–10 cells, width 1–2, near-white at 5–10 % opacity |
| Vignette | Softness | 150–300 (frame-dependent) |
| Gradient Blur | Blur Size | High enough to erase all visible motion; ~200–400 px |
| Rectangle Mask | Corner Radius, Height, Soft Edge | Radius = max, Height ≈ 30–40 % of frame, Soft Edge 20–40 px |
| Transform | Size | Scaled 110–130 % so mask edges stay off-screen |

### Common Traps

- **Insufficient blur:** Residual motion in the color video will "swim" visibly. Push the blur until all directional cues are gone.
- **Hard mask edges:** If Soft Edge is 0, you get a sharp oval. Always add 20+ px of softness.
- **Grid too prominent:** The grid should be a *textural whisper*; if it distracts, lower the line width or drop the opacity in the Grid node.
- **Forgetting the Transform scale-up:** Without scaling the oval band beyond the frame, the vignette softness can reveal a hard rectangular boundary at the mask perimeter.

## Liquid Glass / Refraction Effect in Fusion

### Node Graph Setup

The liquid glass effect is built from three core nodes wired together:

| Node | Role |
|---|---|
| **Merge** | Composites the background and foreground layers |
| **Displace** | Warps pixels using the mask as a refraction map |
| **Rectangle (mask)** | Defines the glass shape and drives the displacement |

**Wiring order (green/yellow/blue inputs of Merge):**

1. Add a second **Merge** (`Shift + Space`).
2. Add a **Displace** node (`Shift + Space`) and connect it to the **green** input of the merge.
3. Connect the first merge to the **yellow** input.
4. Add a **Rectangle** mask and connect it to the **green** input of the merge.
5. Route the merge's **blue** output back into the Rectangle node (this feeds the shape into the displacement map).

### Displace Node Parameters

With the Displace node selected, two key settings produce the glass look:

- **Offset:** Set to **−1** (flips the refraction direction).
- **Refraction Strength:** Set to **−4**.
- **Spread:** Nudge up slightly to soften the distortion at the edges.

> **Key Rule:** Negative refraction strength inverts the "bump" direction, making the shape look like a concave lens rather than a raised bump. Scrolling the timeline to a **colorful** section of the clip makes the effect far more visible.

### Containing the Shape (Second Merge)

To keep the glass shape inside the same footprint as the original background:

1. Select the outer merge → `Shift + Space` → add a **third Merge**.
2. **Copy** the original media-in-one (colorful background) and **paste** it into the new merge.
3. **Copy** the Rectangle mask, **paste** it, and connect it to the new merge.

The shape is now "contained" and the composite plays back as a self-contained glass panel.

![Chart at 02:42:42](screenshots/davinci-resolve-full-course-3-hours/frame_0159_02-42-43.png)

---

## Animating the Glass Shape (Jump-In)

### Keyframe Sequence

The rectangle is animated to "jump in" with a slight overshoot:

| Frame | Action |
|-------|--------|
| **0** | Width shrunk so the shape reads as a **circle**; keyframe the width. |
| **+8** | Width expanded **past** the target size (overshoot). |
| **+7** | Width pulled back **slightly past** the target. |
| **+6** | Slight overshoot again. |
| **+5 / +4** | Two smaller corrections. |
| Final | Settles to the intended rectangle size. |

This creates a **damped-oscillation** (bouncy) entry.

### Smoothing with the Spline Editor

1. Select the Rectangle node → open the **Spline** editor.
2. Click the keyframe handles, then press **S** to convert them to **spline (smooth)** interpolation.
3. In **Settings**, enable **Motion Blur** and raise its quality.

### Duplicating the Animation to the Contained Rectangle

1. Select the outer Rectangle → `Cmd + C`.
2. Select the inner (contained) Rectangle → `Cmd + V`.
3. Delete the unanimated inner Rectangle and reconnect the newly pasted one.

Now **both** rectangles animate in sync.

---

## Adding Animated Text (PGT Text Nodes)

### Importing a Text Animation

1. On the merge containing the glass panel, `Shift + Space` → add another **Merge**.
2. `Shift + Space` → search **"PGT"** (a library of pre-built text animations, linked in the course description).
3. Choose an effect such as **"Fall Down"** and connect it to the merge.
4. Change the font to **San Francisco Pro Display**, type the name (e.g., "Sarah B.").
5. Add a **Transform** node to scale the text down and position it over the glass panel.

![Chart at 02:44:11](screenshots/davinci-resolve-full-course-3-hours/frame_0160_02-44-12.png)

### Timing the Text to the Widget

The text animation starts before the glass shape is fully visible. To fix:

1. Open the **Spline** editor.
2. Click the **three-dot menu** → select **"Show Only Selected Tool."**
3. With the text node selected, the spline now displays **only that text's keyframes**.
4. Drag all keyframes forward to **frame 3** (the frame where the widget is sufficiently stretched).

> **Key Rule:** "Show Only Selected Tool" in the spline editor filters the graph to a single node's animation, preventing accidental edits to other keyframes in a complex node tree.

![Chart at 02:44:51](screenshots/davinci-resolve-full-course-3-hours/frame_0161_02-44-52.png)

### Result After Re-timing

The text now enters in sync with the glass panel rather than appearing prematurely.

---

## Adding a "Start Button" Element

1. Select the merge → `Shift + Space` → add another **Merge**.
2. Drag in a **Background** node and connect it to the merge.
3. Select the Rectangle mask:
   - Drag **width** and **height** down to make a small pill shape.
   - Increase the **corner radius** to round the edges.

(Transcript ends mid-step; the button label and any further animation are covered in the next part.)

---

## Quick Reference: Node Stack Summary

```
Background (colorful clip)
   │
   ├── Merge (outer) ──► Displace ◄── Rectangle mask
   │       │
   │       └──► Merge (contained) ──► PGT Text ("Fall Down")
   │                          │
   │                          └──► Transform (scale/position text)
   │
   └──► Merge (start button) ──► Background + Rectangle (pill)
```

**Shortcuts used throughout:**

| Shortcut | Action |
|----------|--------|
| `Shift + Space` | Add / search a node |
| `Cmd + C` / `Cmd + V` | Copy / paste a node |
| `S` (in Spline editor) | Convert selected keyframes to spline interpolation |

## Animating UI Elements in DaVinci Resolve Fusion (Interface / HUD Workflow)

This section of the course demonstrates how to build a small, polished **interface animation** in the Fusion page: a button that "jumps in," a pointer that glides toward it, a color/scale change on contact, and a secondary widget that pops out beneath. The techniques are all keyframe-, spline-, and node-based.

---

### Background Rectangle – "Jump-In" Entry

**Concept:** A solid-rectangle background slides into view by animating its **width** from 0 to full, producing a horizontal "wipe" reveal.

**Execution (steps):**

1. Select the rectangle node; drag the **Center X / Y** so the shape is positioned at the desired end of the timeline.
2. Change the fill **color** to a brighter shade and lower the **Alpha** for a softer look.
3. Move to the frame where the reveal should *start* (e.g., frame 5). With the rectangle selected, drag the **width** keyframe down to 0 and set a keyframe.
4. Eight frames later, drag the width **past** the target value (overshoot), then 6–7 frames later bring it **down**, and 6–7 more frames **up** again to create a small elastic wobble.
5. Open **Settings** on the rectangle and enable **Motion Blur**; drag the blur amount up.
6. Open the **Spline** editor, select all keyframes, and press **S** to smooth them (cubic interpolation).
7. Scrub to frame 1, press **Shift + Space** to add a **Merge** node, then **Shift + Space** again to search for and add the **Elastic Follower** widget; connect it to the merge.

> **Key Rule:** Overshoot-and-oscillate keyframes (down → up → down) combined with spline smoothing (*S*) and motion blur give a natural, springy "pop-in" feel rather than a flat linear slide.

``
`![Chart at 02:46:22](screenshots/davinci-resolve-full-course-3-hours/frame_0162_02-46-23.png)`

---

### Adding the "Start" Text / Button Label

**Concept:** A text element is placed above the button and its appearance is timed so it does **not** show on frame 1.

**Execution (steps):**

1. With the merge selected, press **Shift + Space** → add a **Transform** node; search for and add a **Text (PJT)** node set to a word such as "START."
2. Size the text down via the Transform node and drag it over the button area.
3. The lettering appears too early, so move to the desired start frame (≈ frame 5). With the text/transform selected, open the **Spline** editor, select all existing keyframes, and drag them **forward** to frame 5.
4. (Optional quick polish) Select the button's background node → **Shift + Space** → add an **Edge Detect** node. Lower the **Edge Width**, lower **Brightness**, and raise **Blur** to create a soft **glow** around the button border.

`![Chart at 02:47:14](screenshots/davinci-resolve-full-course-3-hours/frame_0163_02-47-15.png)`

> **Key Rule:** When a text or label node inherits keyframes from earlier in the timeline, select the entire spline group and shift it as a block rather than re-keying each parameter individually.

---

### Mouse-Pointer Widget – Glide & Hover

**Concept:** A 3D-style mouse/pointer asset is dragged in, scaled, and keyframed to travel from off-screen toward the button, decelerating on approach, then hovering with a subtle drift.

**Execution (steps):**

1. Select the merge node → **Shift + Space** → add a **Merge**; drag in the mouse-pointer widget asset and connect it.
2. Add a **Transform** node (**Shift + Space**). Reduce the **size** and reposition the pointer toward the bottom of the frame.
3. **Keyframe the approach:**
   - Frame 1 – set **Angle ≈ −49°** and record **X / Y** position.
   - Frame ≈ 40 – drag the pointer up and over to its resting spot near the button; set the **Angle** to the final value.
4. Enable **Motion Blur** on the transform.
5. In the **Spline** editor, turn **off** the angle spline (so angle stays linear or constant), then select the position keyframes and press **S** to smooth. Drag the last keyframe slightly outward so the pointer **starts fast and decelerates** as it nears the button.
6. For the **hover** phase, add a **Camera Shake** node to the media (transform) output. Lower the **Speed** and overall **Strength** so the pointer gently drifts in place rather than shaking violently.

`![Chart at 02:47:30](screenshots/davinci-resolve-full-course-3-hours/frame_0164_02-47-31.png)`
`![Chart at 02:48:08](screenshots/davinci-resolve-full-course-3-hours/frame_0165_02-48-09.png)`

> **Key Rule:** Deceleration on approach is achieved by spacing the spline keyframes unevenly—tight spacing near the target frame and wider spacing at the start—then smoothing with *S*. A low-strength Camera Shake node is the quickest way to add a "living" hover without hand-keying dozens of micro-movements.

---

### Button Reaction – Color & Scale on Contact

**Concept:** The instant the pointer touches the button (frame ≈ 33), the button changes color and scales up slightly.

**Execution (steps):**

1. Identify the frame **just before** contact (≈ frame 33). Select the button's rectangle node.
2. **Color:** Keyframe the current fill color at frame 33. Move two frames forward, select the color parameter, and change it to a new hue (the demo uses a dark **strawberry-red** gradient).
3. **Scale:** Still at frame 33, keyframe the rectangle's **Width** and **Height**. Two frames later, increase both values so the button "puffs" outward on touch.
4. All four parameters (top color, bottom color, width, height) get a tight two-frame transition for a snappy, responsive feel.

``

---

### Popping a Second Widget Beneath the Button

**Concept:** A duplicate of the earlier **Liquid Glass** widget is added and placed below the button so it appears to "slide out" when the button is pressed.

**Execution (steps):**

1. Select the original liquid-glass node chain, **copy** it (Ctrl/Cmd + C).
2. Move the cursor to the position beneath the button, **paste** (Ctrl/Cmd + V).
3. Hold **Shift** and click-drag to pull the pasted chain into the timeline at the correct position.
4. **Reconnect** every node link (inputs/outputs) on the pasted chain so it follows the same parent merge.
5. Animate its visibility with the same jump-in keyframe technique used earlier (width 0 → overshoot → settle), timed to begin two frames after the button contact.

`![Chart at 02:49:23](screenshots/davinci-resolve-full-course-3-hours/frame_0166_02-49-24.png)`

---

### Quick-Reference: Tools & Shortcuts Used in This Segment

| Action | Shortcut / Method |
|---|---|
| Add a new node | **Shift + Space** → type node name |
| Smooth all selected spline keys | **S** in Spline editor |
| Duplicate a node chain | **Ctrl / Cmd + C**, then **Ctrl / Cmd + V** |
| Pull a pasted node into timeline | Hold **Shift** + click-drag |
| Enable motion blur on a node | Node **Settings** panel → Motion Blur |
| Soft glow around a shape | **Edge Detect** node (↓ width, ↓ brightness, ↑ blur) |

---

### Common Traps

- **Forgetting to smooth the spline.** Linear keyframes make the pointer approach look robotic; always press **S** after laying out position keys.
- **Angle spline left active during deceleration.** Turn off the angle spline in the Spline editor so the pointer keeps its final rotation while the position keys handle the speed curve.
- **Camera Shake set too strong.** A default-strength shake looks like a shaky-cam horror movie; drop both **Speed** and **Strength** low so it reads as a gentle hover.
- **Color/scale keyframes spaced too far apart.** A two-frame transition keeps the "click" feeling responsive; stretching it to 10+ frames makes the button feel sluggish.
- **Pasted node chain not fully reconnected.** When you copy-paste a multi-node chain, every downstream input must be re-plugged into the correct parent; a missed link will cause the widget to render at the wrong scale or position.

## Widget Styling: Glossy Rectangle & Optional Blur

### Reshaping the Second Widget

- Select the rectangle node representing the second widget and **delete** the darker overlay layer (if unwanted) to simplify the stack.
- Use the **Center X / Center Y** position to drag the rectangle downward, giving it a lower placement on the composition.
- Reduce the **Height** parameter to make the widget thinner, producing a sleeker "glossy bar" appearance.

> **Key Rule:** When a widget feels too visually heavy, reduce its height before adding effects. A thinner rectangle reads as more modern and less obstructive.

### Adding a Gaussian Blur (Optional)

1. With the rectangle selected, press **Shift + Space** and search for **Blur**.
2. Insert the blur node **between** the source rectangle and the next downstream merge node.
3. Increase the **Blur Size** to taste; set it to **0** to disable the effect while keeping the node in the graph for future use.

> **Key Rule:** Blur nodes placed upstream of a merge will soften everything that passes through them. If you want the blur to affect only one element, isolate it in its own branch before merging.

---

## Keyframing with Splines: Timing an Animation to a Specific Frame

### Problem

By default, keyframed animations begin at **frame 0**, meaning the widget appears simultaneously with the background. The goal is to delay the widget's entrance so it only appears after the cursor "clicks" the button (e.g., frame 33).

### Procedure

1. Scrub to the target frame (e.g., **frame 33**).
2. Select the animated rectangle node.
3. Open the **Spline** (keyframe graph) panel.
4. Use the **box-select** tool to lasso every keyframe in the spline.
5. Drag the entire selected group horizontally to the target frame.

![Chart at 02:50:17](screenshots/davinci-resolve-full-course-3-hours/frame_0167_02-50-18.png)

### Making the Widget "Pop" on Entrance

- At the **first keyframe** of the animation, set **Width = 0** (or a very small value) so the rectangle is effectively invisible.
- At the **last keyframe**, restore the full width.
- Result: the widget appears to "grow" into view at frame 33 rather than fading in.

> **Key Rule:** Dragging the entire spline group preserves the relative spacing between keyframes. Only adjust individual keyframes when you need to change the *shape* of the animation curve, not its start time.

---

## Text Writing / Typing Animation (Node Graph Setup)

### Concept

Simulate a typewriter or terminal effect where text appears character-by-character. This is achieved by keyframing the **Wipe Right** parameter on a text node between 0 % and 100 %.

### Build Steps

1. **Select the merge** node downstream of your content.
2. Press **Shift + Space** → add a **Merge** node. Connect the text node into this new merge (keeps the original clean).
3. On the text node:
   - Font: *San Francisco Pro Display Light* (or any thin weight for a sleek UI feel).
   - Size: shrink to fit the widget width.
   - **H-Anchor**: set to the left so text aligns to the widget's left edge.
4. **Shift + Space** → add a **Transform** node between the text and the merge. Use it to nudge the first line into position.
5. Back on the text node, enter the disclaimer / body copy. Press **Enter** for line breaks.
6. **Wipe animation:**
   - At the start frame (e.g., 38): keyframe **Wipe Right = 0 %**.
   - At the end frame (e.g., 80): keyframe **Wipe Right = 100 %**.
   - Adjust the frame span to control typing speed.

![Chart at 02:51:08](screenshots/davinci-resolve-full-course-3-hours/frame_0168_02-51-09.png)

### Timeline Verification

Scrub through frames 38 → 80. The text should appear to "write" itself progressively from left to right.

![Chart at 02:52:07](screenshots/davinci-resolve-full-course-3-hours/frame_0169_02-52-08.png)

> **Key Rule:** The Wipe Right parameter acts as a horizontal mask. Setting it to 0 % hides all text; 100 % reveals all. Keyframing between these two values over N frames produces a linear "typing" speed of *(total characters) / N per frame*. For a non-linear feel, switch the spline interpolation from linear to **Ease In-Out** on the spline panel.

---

## Title / URL Animation (Fall-Down Effect)

### Concept

A short URL or title (e.g., "tracker.com") drops into place above the widget using the **PJT Fall Down** preset, synchronized with the widget entrance.

### Build Steps

1. Select the relevant merge → **Shift + Space** → add another **Merge**.
2. **Shift + Space** → search **PJT** → insert the **Fall Down** animation preset. Connect it to the merge.
3. **Shift + Space** → add a **Transform** node to fine-tune vertical position (drag up so the title sits above the widget body).
4. Type the URL text.
5. Font: *San Francisco Pro Display*, thin weight.

![Chart at 02:52:33](screenshots/davinci-resolve-full-course-3-hours/frame_0170_02-52-34.png)

### Synchronizing the Start Frame

- With the title's merge node selected, open the spline, box-select all keyframes, and drag the group to **frame 33** (matching the widget entrance).
- Result: the title falls in at the exact moment the widget appears.

---

## Gradient Shading on Text

### Purpose

A flat white title can look flat against a dark background. A subtle **white → dark-gray gradient** adds depth and a "glassy" quality.

### Procedure

1. Select the title text node.
2. Go to **Shading → Properties** (node inspector).
3. Change the fill from solid to **Gradient**.
4. Set the **start stop** to a darker gray (≈ #555) and the **end stop** to white.
5. Drag the white stop handle so that the **majority** of the gradient is white, leaving only a thin gray edge.

![Chart at 02:52:49](screenshots/davinci-resolve-full-course-3-hours/frame_0171_02-52-50.png)

> **Key Rule:** In a dark composition, use a gradient that is *predominantly* light (white/near-white) with a subtle dark falloff at one edge. This mimics the way light reflects off a physical glass surface and keeps the text legible.

---

## Layer Ordering: Placing the Outer Liquid-Glass Backdrop

### Concept

When the cursor "clicks" the button (frame 33), a **liquid-glass outer layer** should appear *behind* all foreground elements (widget, text, title) but *in front* of the background layers (grid, vignette, gradient).

### Node-Stack Logic (Front → Back in render order)

| Render Position | Element | Role |
|---|---|---|
| Front | Foreground UI (widget, text, title) | Interactive / readable content |
| **Middle** | **Liquid-glass outer layer** | Decorative "frosted glass" panel |
| Back | Grid / Vignette / Background gradient | Scene base |

### How to Position

1. In the node graph, the **earlier** a node sits in the left-to-right chain, the more "in front" it renders (Fusion merges front-to-back by default).
2. Insert the liquid-glass merge **between** the background group (grid, vignette, gradient) and the widget/text group.
3. Visually, the glass layer should sit **in front of** the grid, vignette, and gradient, but **behind** the animated widget and text.

> **Key Rule:** In Fusion's merge hierarchy, *left-most inputs are top-most in the composite*. If your glass layer is appearing in front of the widget, you have it on the wrong side of the merge. Move it to the **second input** (or later) of the top-level merge to push it behind the foreground.

---

## Common Traps & Quick Fixes

| Trap | Symptom | Fix |
|---|---|---|
| Blur node placed *after* the final merge | Entire frame (including foreground) is blurred | Re-insert blur directly after the rectangle, before any text/merge |
| Forgetting to zero the Wipe at the start keyframe | Text is already fully visible at frame 38 | Set Wipe Right = 0 % at the first keyframe |
| Glass layer rendered in front of text | Text becomes hard to read through the glass | Swap the input order at the merge; glass goes to input 2, text to input 1 |
| Spline keyframes not all selected when dragging | Only part of the animation moves | Use **box-select** in the spline panel to lasso every keyframe before dragging |
| Thin font weight renders as hairline at small sizes | URL title disappears at widget scale | Bump font size up one step or switch to *Regular* weight for very short strings |

## Post-Production Finishing: Displace Nodes, Adjustment Clips & Camera Illusions

### Keyframing the Displace Spread

When building a "liquid" or morphing text/widget effect in **Fusion**, the **Displace** node controls how much of a distortion map is applied to the source image.

**Steps:**

1. Select the Displace node(s) in the node graph.
2. Drag the **Spread** parameter down to `0` — the image fully disappears (no distortion visible).
3. Place a keyframe on the frame where the effect should begin (e.g., frame 33).
4. Move forward 3–4 frames and drag **Spread** back up to the desired intensity.
5. The element now "appears" smoothly alongside other animated layers.

> **Key Rule:** Always keyframe Spread at `0` one or two frames *before* the visual element is expected to enter the composition, so the transition feels organic rather than a hard cut.

![Chart at 02:54:06](screenshots/davinci-resolve-full-course-3-hours/frame_0172_02-54-07.png)

### Adjustment Clips for Global Post-Processing

After the core Fusion composite is built, return to the **Edit** tab and stack **Adjustment Clips** on a dedicated video track above the Fusion comp clip.

| Adjustment Clip | Setting | Purpose |
|---|---|---|
| 1st clip | **Saturation → 60** | Mutes colour so the graphic reads as a subtle overlay |
| 2nd clip | **Fast Noise** (Resolve FX), node set to *Water Surface* | Adds a faint liquid texture; lower **Contrast** to keep it barely perceptible |

> **Key Rule:** Fast Noise should never be the dominant visual element. Keep its contrast low so it only *hints* at liquidity without creating banding or visible grain.

![Chart at 02:54:44](screenshots/davinci-resolve-full-course-3-hours/frame_0173_02-54-45.png)

### Zoom-Ease Reveal on the Adjustment Clip

To make the reveal feel cinematic:

1. On the first adjustment clip, set a **keyframe on Zoom** at the frame just before the animation begins.
2. Go to frame 1 of the clip and **zoom in** (scale > 100 %).
3. Select the end keyframe → set to **Ease In** so the zoom decelerates naturally.
4. Result: the frame zooms out smoothly as the animated element appears.

### Faking a Second Camera Angle (2-D Trick)

Rather than converting the entire composition to 3-D, a quick "lazy" method simulates a camera change:

1. Add a **second Adjustment Clip** on the same track, timed to the moment the new angle begins.
2. On the **first frame** of this clip, set:
   - **Zoom** slightly > 100 %
   - **Position** shifted off-centre
   - **Pitch** a few degrees up
   - **Yaw** a few degrees to one side
3. Keyframe all four values on frame 1.
4. On the **last frame** of the clip, ease Position back to centre and Yaw back to ≈ 0.

> **Key Rule:** This is a 2-D parallax illusion. For true perspective (objects at different depths moving at different rates), you must **Convert to 3-D** and use a real Camera 3-D node. The 2-D trick only works when the subject is relatively flat.

![Chart at 02:55:52](screenshots/davinci-resolve-full-course-3-hours/frame_0174_02-55-53.png)

---

## Building a Minimal 3-D Environment in Fusion

### Required Node Topology

Only **three** nodes are needed to create a navigable 3-D space:

| Node | Role |
|---|---|
| **Camera 3-D** | Defines the viewpoint; its position and rotation control what you see |
| **Merge 3-D** | Composites layers *in 3-D space* (as opposed to a flat 2-D Merge) |
| **Render 3-D** | Converts the merged 3-D scene into a flat image for output |

**Wiring (left → right):**

```
Camera 3-D ──► Merge 3-D ──► Render 3-D ──► Media Out
```

- Drag the **Merge 3-D** node into the viewer to preview the live 3-D environment.
- Anything connected to an input of the Merge 3-D will be visible to the Camera 3-D.

![Chart at 02:56:33](screenshots/davinci-resolve-full-course-3-hours/frame_0175_02-56-34.png)

### Adding a 3-D Object: S-Polygon → Extrude 3-D Workflow

**Concept:** Turn a flat image (e.g., a PNG of a mouse cursor) into a solid 3-D mesh by tracing its silhouette and extruding it.

**Steps:**

1. **Drag the image** (cursor PNG) into the Fusion viewer.
2. **Shift-Space → S-Polygon Tool.** Trace the outline of the shape using the pen cursor.
3. **Shift-Space → Extrude 3-D.** Connect:
   - S-Polygon **output → Extrude 3-D** *Mask* input
   - Image **output → Extrude 3-D** *Texture* input
4. Drag the **Extrude 3-D** node into the viewer to preview the solid shape.

![Chart at 02:57:10](screenshots/davinci-resolve-full-course-3-hours/frame_0176_02-57-11.png)

### Fitting the Texture to the Extruded Mesh

The image will rarely align perfectly with the S-Polygon outline. Fix it with a **Transform 3-D** node:

1. Select the image node → **Shift-Space → Transform 3-D**.
2. **Uncheck "Use Size and Aspect."**
3. Adjust the two size sliders until the image fills the extruded box exactly.
4. Re-select the S-Polygon node — the outline now aligns with the texture edges.

> **Key Rule:** Always disconnect "Use Size and Aspect" before scaling; otherwise the image stretches non-uniformly and the extrusion shape will look warped.

![Chart at 02:57:33](screenshots/davinci-resolve-full-course-3-hours/frame_0177_02-57-34.png)

---

## Common Traps & Quick-Reference Checklist

| Mistake | Fix |
|---|---|
| Forgetting to keyframe Spread at 0 before the reveal | The displace "pops" in abruptly; always anchor the first keyframe at full invisibility |
| Fast Noise contrast too high | Creates visible grain bands; keep contrast in the 10–20 % range |
| Using the 2-D camera trick on a multi-depth scene | Parallax breaks; convert to 3-D and use a real Camera 3-D |
| S-Polygon trace has open ends | The Extrude 3-D will produce a ragged mesh; close every polygon before extruding |
| "Use Size and Aspect" still checked on Transform 3-D | Texture stretches independently of the S-Polygon shape; uncheck it first |

> **Key Rule:** In any Fusion 3-D pipeline, the render order is fixed: **Geometry (S-Polygon/Extrude) → Shading/Texture (Transform 3-D) → Merge 3-D → Camera 3-D → Render 3-D**. Reordering these mentally helps you isolate which stage a visual bug originates from.

## 3D Extrusion and Texturing of the Mouse Cursor

### Extrude 3D Depth Adjustment
- Select the **Extrude 3D** node and increase the **depth** value. The further you slide the depth parameter, the thicker (more volumetric) the extruded shape becomes.
- To inspect the side faces of the extrusion:
  1. Hold **Option** (Mac) / **Alt** (Windows)
  2. Click the mouse-wheel button to switch the viewer to a side/orthographic angle
- Drag the depth slider upward to thicken the shape. The instructor maxes out the depth for the mouse cursor.

### Fixing Transparent Side Faces
- When the extrude depth is maximized, transparent artifacts can appear on the side faces.
- **Fix:** Select the **Transform** node feeding the extrude → press **Shift + Space** → add a second Transform node → increase its **size** until the black fill fully covers the shape, eliminating the transparent edges.

### Adding Transform 3D for Full Control
- Once the 2D extrusion is clean, add a **Transform 3D** node (Shift + Space) directly after the extrude chain.
- Connect this node straight to the **Merge** node.
- Drag the Merge node into the viewer: you now see the camera and the 3D mouse together. You can freely **scale** and **rotate** the mouse in 3D space to set its initial pose (e.g., push it off to the side of the composition).

![Chart at 02:57:52](screenshots/davinci-resolve-full-course-3-hours/frame_0178_02-57-53.png)

> **Key Rule:** Always use a dedicated **Transform 3D** node for global positioning of an extruded element. This keeps the extrude geometry clean and lets you reposition the object without altering its internal shape parameters.

## Creating a 3D Widget Shape (Screen / Panel)

### Node Chain Construction
| Step | Node | Purpose |
|------|------|---------|
| 1 | **S Rectangle** (Shift + Space) | Define the flat face shape (width, height, corner radius) |
| 2 | **Extrude 3D** | Give the rectangle volumetric depth (≈ 0.3 in this example) |
| 3 | **Media In** (drag texture image) | Apply a surface image (e.g., a Canva-made mock UI) |
| 4 | **Transform** | Scale the texture so it fills the extruded face |

- For the widget face: increase **width** and **height** on the S Rectangle to approximate a computer-screen aspect ratio; add a small **corner radius** for rounded edges.
- For the extrude: a depth of **0.3** is sufficient for a thin panel.
- If the widget stays mostly static in the composition, you can skip a Transform 3D and connect the extrude **directly to the Merge** node.

![Chart at 02:59:16](screenshots/davinci-resolve-full-course-3-hours/frame_0179_02-59-17.png)

## Lighting Setup in the Fusion Scene

### Enabling Lighting and Shadows
1. Select the **Render** node.
2. Set **Render Type** → **Hardware Render**.
3. Check **Enable Lighting** and **Enable Shadows**.

### Per-Node Lighting Override
- To exclude a specific element (e.g., the mouse cursor) from scene lighting:
  - Open the **Extrude 3D** node for that element.
  - Under the **Material** tab, uncheck **Lighting** and **Shadows**.
- This keeps the cursor flat/bright while the other widgets respond to the light rig.

### Ambient Light
- Add an **Ambient Light** node → connect to **Merge**.
- Control overall scene brightness by dragging the **intensity** parameter upward.

### Directional Light
- Add a **Directional Light** node → connect to **Merge**.
- Adjust the light's **rotation** to accentuate edges of extruded shapes (the instructor rotates it so the screen-edge catches the light, making the 3D form readable).
- Before adding lights, **reposition the camera** so the corner/edge of the widget is visible (rotate the camera node to frame the scene at an angle).

![Chart at 03:00:13](screenshots/davinci-resolve-full-course-3-hours/frame_0180_03-00-14.png)

> **Key Rule:** Ambient light sets the base illumination level; a single directional light is usually enough to define edges and give a 3D read. Avoid stacking multiple directionals unless you need competing shadow angles.

## Duplicating and Modifying Widgets for Depth

### Rapid Widget Duplication
1. Select the entire node chain of the existing widget (S Rectangle → Extrude → Media In → Transform → …).
2. **Command + C** (Mac) / **Ctrl + C** (Win).
3. Click in an empty area of the node graph → **Command + V** / **Ctrl + V** to paste the duplicate chain.
4. Before connecting the new chain to the Merge:
   - Drop the new extrude node into a viewer to isolate it.
   - Delete the unwanted **Media In** and **Transform** nodes from the duplicate.

### Modifying the Duplicate (Graph-Line Widget)
- Select the new **S Rectangle** → decrease **width** and **height** to make a smaller panel.
- Apply a different texture image (a line-graph graphic made in Canva) via a new Media In node.
- Add a **Transform** node and scale the texture to fit the smaller rectangle.
- Connect the new extrude chain to the **Merge** node.

### 3D Depth Positioning (Parallax)
- With the new extrude node selected, use its **Transform** parameters to:
  1. **Zoom** in slightly (reduce scale).
  2. **Pull the widget forward** toward the camera (negative Z or positive Z depending on axis convention).
  3. **Lower it** in the Y axis.
- The further a widget is placed from the main/base widget in Z-space, the more pronounced the **3D parallax** effect becomes during camera movement.

![Chart at 03:01:07](screenshots/davinci-resolve-full-course-3-hours/frame_0181_03-01-08.png)

> **Key Rule:** Vary the Z-depth of each widget relative to one another. Keeping every element on the same Z-plane flattens the scene; small offsets (a few units) create convincing layered depth when the camera moves.

## Summary of the Node Hierarchy (at this stage)

```
Camera ─────────────────────────────┐
Ambient Light ──┐                   │
Directional Light──┤                 │
Mouse: S Rect → Extrude → Transform ──┤──► Merge ──► Render
Screen: S Rect → Extrude → Media In → Transform ─┤
Graph:  S Rect → Extrude → Media In → Transform ──┘
```

- All extruded widgets feed into a single **Merge** node.
- Lights and camera are connected at the Merge level so they affect the entire 3D scene.
- The **Render** node outputs the final composited frame.

## Animated Line-Graph Widgets in Fusion (3D UI Elements)

This section demonstrates how to build **animated line-graph indicators** and **3D button shapes** inside a Fusion composition using a combination of Polygon, Background, Image Plane 3D, Shape 3D, S Rectangle, Extrude, and Merge 3D nodes. The goal is a multi-layer 3D interface where lines "draw" on screen and flat buttons sit in perspective space.

### Node Setup for a Single Animated Line

| Step | Node / Action | Purpose |
|---|---|---|
| 1 | `Shift + Space` → **Polygon** (standard 2-D) | Creates the drawable path shape |
| 2 | **Background** → connect to Polygon | Gives the line a fill/stroke color |
| 3 | `Shift + Space` → **Image Plane 3D** → connect Polygon stack | Promotes the flat line into the 3-D compositor so it can be positioned in perspective |
| 4 | Drag the **Background** node into the **Viewer** | Makes the shape visible so you can sculpt it |

![Chart at 03:01:21](screenshots/davinci-resolve-full-course-3-hours/frame_0182_03-01-22.png)

#### Drawing the Path

- Select the Polygon in the viewer.
- **Right-click → Remove Polygon Line 1** to clear the default line.
- Click to place **corner points** in any freeform shape (the instructor draws a random zig-zag).
- With each corner point selected, press the **round-corner button** (in the shape controls) to smooth that vertex into an arc.
- Increase the **Border Width** slightly—keep it modest so the line reads as a stroke, not a bar.

#### Coloring the Line

- Select the **Background** node feeding the Polygon.
- In its parameters, set the color (white in this demo). This changes the entire stroke color in one place.

![Chart at 03:02:00](screenshots/davinci-resolve-full-course-3-hours/frame_0183_03-02-01.png)

### Keyframing the "Draw-On" Animation

The trick to making a line appear to be *drawn* across the screen:

1. With the **Polygon** selected, go to **frame 1**.
2. In the Polygon parameters, find **Length** and set it near **0 %** (line invisible).
3. **Keyframe** the Length value.
4. Move ~2 s ahead (≈ frame 72 at 30 fps) and set **Length = 100 %** (line fully drawn).
5. Scrub back to frame 1 and **play**. The line progressively reveals itself.

> **Key Rule:** Always keyframe *Length* rather than opacity. Animating Length gives the illusion of a pen drawing the stroke, which looks far more natural for graph/indicator UIs.

### Placing the Line in 3-D Space & Fixing Shadows

- Connect the **Image Plane 3D** output to a **Merge 3D** node, then drag that Merge into the viewer.
- Select the Image Plane in the viewer and **drag it in front of** the line graph widget.
- The Image Plane will **cast a shadow** onto the scene. To remove it:
  - Select the **Extrude** node attached to that Image Plane's widget.
  - Open the **Material** tab → **Shadows** → turn **off**.
  - Repeat for any second Extrude node (the second line).
- Adjust the **distance** (Z-depth) of the Image Plane from the main widget to control how "3-D" the parallax looks when the camera moves.

![Chart at 03:02:35](screenshots/davinci-resolve-full-course-3-hours/frame_0184_03-02-36.png)

### Adding a Second Line (Different Color & Speed)

1. **Cmd / Ctrl + C** the first line's node cluster, **Cmd / Ctrl + V** to paste.
2. On the pasted **Background** node, change the color (e.g., blue).
3. Connect the pasted **Image Plane 3D** to the same Merge 3D and nudge its position.
4. Open the **Spline** editor for the pasted Polygon's Length keyframes.
5. **Select all keyframe boxes** and drag them horizontally to **stagger the timing** so the two lines animate at different speeds.

### Building a 3-D Background Panel

- `Shift + Space` → **Shape 3D** → connect to the Merge 3D.
- In the **Transform** tab, **increase size** until it fills the frame and push it **further back** in Z to sit behind the lines.
- Drag in a **Background** node, connect it to the Shape 3D, and set the fill to a **Four-Corner Gradient**.
- Pick a few corner colors that suit the mood (dark tones work well behind bright UI lines).

![Chart at 03:03:53](screenshots/davinci-resolve-full-course-3-hours/frame_0185_03-03-54.png)

### Creating 3-D "Button" Shapes

The instructor builds small flat buttons that sit in perspective next to the graph.

1. **Duplicate** the existing widget cluster (Cmd / Ctrl + C → V).
2. Strip the pasted widget down: delete the **Media In** and **Transform** nodes.
3. Drag the **Extrude** node into the viewer.
4. Select the **S Rectangle** shape feeding the Extrude.
5. In the S Rectangle parameters, **reduce Height and Width** to make a small rectangular button.
6. Connect this Extrude back into the **Merge 3D**.
7. Now select the **base Merge 3D** and put *it* into the viewer (so the whole assembly is visible).

#### Positioning & Coloring the Button

- With the Extrude selected, open the **Transform** tab.
- Grab the shape in the viewer and **drag it** to the desired location.
- Open the **Material** tab → check **Override Diffuse Color** → set the **Diffuse** swatch (e.g., blue for the first button).

#### Second Button

- **Cmd / Ctrl + C** the first button, paste, connect to the Merge, nudge position.
- Change its Diffuse color (e.g., via the **Color Wheel** under Material).

![Chart at 03:04:43](screenshots/davinci-resolve-full-course-3-hours/frame_0186_03-04-44.png)

### Managing a Cluttered Node Graph

> **Key Rule:** When the node graph gets dense, insert an **intermediate Merge 3D**. Connect several sub-assemblies to the intermediate merge, then feed that single output into the master Merge 3D. This preserves layering logic while giving you breathing room to arrange nodes.

### Quick Reference – Nodes Used in This Build

| Node | Role |
|---|---|
| **Polygon** (2-D) | Defines the drawable path shape |
| **Background** | Supplies stroke/fill color to the Polygon |
| **Image Plane 3D** | Wraps a 2-D element so it lives in 3-D space |
| **Extrude** | Gives a flat shape a thin 3-D thickness (also the shadow source) |
| **Shape 3D** | Creates a true 3-D mesh (used for the background panel) |
| **S Rectangle** | Parametric rectangle for button shapes |
| **Merge 3D** | Composites multiple 3-D layers with correct depth sorting |
| **Four-Corner Gradient** (on Background) | Rich multi-color fill for the back panel |

### Common Traps & Tips

- **Shadows from Image Planes:** Every Image Plane / Extrude pair will cast a shadow by default. Disable it in the **Material → Shadows** sub-tab or your 3-D scene will look dirty.
- **Line thickness:** A very large border width makes the "line" look like a bar. Keep it slim (≈ 2–6 px at 1080p) for a clean graph aesthetic.
- **Spline timing:** If both lines keyframe at the same duration they look like a duplicate. Always **stagger** the Length keyframes or add a slight ease-out in the Spline editor.
- **Z-depth spacing:** Moving the Image Plane too close to the camera makes parallax extreme; too far and it looks flat. Adjust while **scrubbing a camera move** to judge the effect.
- **Node hygiene:** Nest sub-assemblies in their own Merge 3D before plugging into the master merge to keep the graph readable as the UI grows.

## 3D Text Overlay & Image Plane Integration

### Adding Text Nodes to a 3D Scene

- **Text Node:** Drag a *Text* node from the Effects library into the Fusion node graph. Type the desired label directly in the text field.
- **Image Plane:** Press **Shift + Space**, type *Image Plane*, and connect its output to the existing **Merge** node. The image plane acts as a 3D-orientable surface that can carry the text into the 3D space.
- With the text node selected, edit the string (e.g., "X wife"). With the image plane selected, open the **Transform** tab and adjust **Zoom** (drag the value forward) to scale and position the text over the intended button element.
- **Font used:** Tactic Sans Medium.

`![Chart at 03:05:20](screenshots/davinci-resolve-full-course-3-hours/frame_0187_03-05-21.png)`

### Duplicating a Button Element

1. **Copy** the completed text + image-plane + merge group.
2. **Paste** and reconnect the new merge into the main merge chain.
3. Drag the pasted group over the second button position.
4. Change the text string (e.g., to "Info").

---

## Pre-Rendered Text Animations (PJT Pack)

- Press **Shift + Space** → search **PJT** → select a letter/zoom animation preset (e.g., "PJT Letter Zoom In").
- Connect the preset node to the merge; the animation plays automatically in the viewer with no additional keyframing.
- The course description links **60 free PJT text animations** for reuse in other projects.
- To add a second element, create another image plane, connect it to the same merge, then drag the entire merge into the viewer and reposition.

`![Chart at 03:05:55](screenshots/davinci-resolve-full-course-3-hours/frame_0188_03-05-56.png)`

---

## Animating a 3D Mouse Cursor

### Concept

A 2D mouse-cursor sprite is placed into the 3D scene via **Transform 3D** and keyframed so it "clicks" and "spins" as it travels across the interface, giving the illusion of an interactive UI.

### Execution Steps

1. Drag the mouse-cursor asset into the scene and move it out of the way to keep the node graph clean.
2. Select the cursor's **Transform 3D** node.
3. **Frame 1 (start):** Position the cursor where the interaction begins; angle the X, Y, and Z rotation slightly so the sprite reads as 3D. **Keyframe** all position and rotation values.
4. **Last frame (end):** Drag the cursor to the opposite side of the layout. Under **Y Rotation**, add a full **360°** spin so the cursor rotates while moving.
5. Scrub the timeline: the cursor now translates across the screen and performs a continuous 360° Y-rotation during travel.

`![Chart at 03:06:43](screenshots/davinci-resolve-full-course-3-hours/frame_0189_03-06-44.png)`

> **Key Rule:** A single 360° Y-rotation keyframe at the end of the clip creates a "wheeled" spinning effect without needing intermediate keyframes—Fusion interpolates the rotation linearly.

---

## Camera Animation & Lighting Correction

### Concept

The 3D **Camera** node is keyframed to dolly and orbit around the scene, simulating a premium product-shot reveal.

### Execution Steps

1. Select the **Camera** node. Go to **Frame 1**: set the desired start position (typically a corner of the layout). **Keyframe** all position + rotation values.
2. Go to the **last frame**: rotate the camera's **Y Rotation** to the opposite side and dolly the camera along the X axis to the other corner.
3. **Lighting fix:** The directional light may cast harsh shadows on the new camera angle. Select the **Directional Light** node and **reduce its intensity** until the scene is evenly lit.
4. **Mid-point correction:** Jump to roughly **frame 52** (halfway through the animation). Drag the camera **back** (increase Z distance). This inserts a "bend" into the path so the movement eases in rather than travelling in a straight line.
5. Widen the **background** plane so the repositioned camera never shows the edges of the scene.

`![Chart at 03:07:38](screenshots/davinci-resolve-full-course-3-hours/frame_0190_03-07-39.png)`

> **Key Rule:** A three-point camera keyframe strategy (start → mid-pull-back → end) produces a natural arc. Without the mid-point pull-back, a two-keyframe linear dolly looks mechanical.

---

## 3D Tunnel / Four-Wall Effect

### Concept

A screenshot (or any flat image) is mounted inside a **3D tunnel** made of four extruded rectangle walls, so the camera can fly *through* the image in perspective.

### Node Graph Setup

`![Chart at 03:08:25](screenshots/davinci-resolve-full-course-3-hours/frame_0191_03-08-26.png)`

| Node | Role |
|---|---|
| **Merge 3D** | Combines all 3D objects (walls, image plane, light) into a single 3D scene |
| **Render 3D** | Renders the 3D scene into a 2D composite |
| **Camera 3D** | Defines the virtual viewpoint; connected to Merge 3D |
| **Image Plane** | The flat surface that will carry the screenshot texture |
| **Background** | Fills the image plane with a solid color (set to white for a clean base) |
| **S Rectangle** | A rounded-rectangle shape node that can feed an **Extrude** node to create 3D walls |

### Building the Walls (Step-by-Step)

1. Add a **Fusion Composition** clip to the timeline and trim its length.
2. In Fusion, drag in **Merge 3D → Render 3D → Camera 3D** and wire them: Camera → Merge; Merge → Render.
3. Add an **Image Plane**; connect a **Background** (white) to its input, then connect the image plane to the Merge.
4. Scale the background plane very large so it fills the entire 3D space behind the tunnel.
5. Press **Shift + Space** → search **S Rectangle**. Choose the variant that supports:
   - Adjustable **corner radius** (rounded edges)
   - A dedicated **Extrude** output node (converts the 2D shape into a 3D slab).
6. Connect the S Rectangle's **Extrude** output into the Merge 3D.
7. Duplicate the extruded rectangle three more times to form four walls (left, right, top, bottom) of the tunnel.
8. Mount the screenshot texture onto the image plane that sits at the tunnel's end (or centre).

`![Chart at 03:08:54](screenshots/davinci-resolve-full-course-3-hours/frame_0192_03-08-55.png)`

> **Key Rule:** The **Extrude** node on S Rectangle gives the wall thickness in 3D. Without it the rectangle remains a flat 2D shape that cannot occlude or be lit by the 3D light, breaking the tunnel illusion.

---

## Summary of Core Techniques in This Segment

| Technique | Nodes Used | Key Action |
|---|---|---|
| 3D text label | Text + Image Plane + Merge | Type string, zoom/position via Transform |
| Pre-animated text | PJT preset + Image Plane | Drop-in, no keyframing needed |
| Mouse cursor animation | Transform 3D on sprite | 3-point keyframe + 360° Y-spin |
| Camera dolly/arc | Camera 3D | 3-point keyframe (start, mid-pull-back, end) |
| Lighting balance | Directional Light | Lower intensity to kill harsh shadows |
| 3D tunnel | Merge 3D + Render 3D + Camera 3D + S Rectangle (Extrude) | Four extruded walls around a textured image plane |

## 3D Phone Structure in Fusion (Extrude + S-Rectangle Workflow)

### Building the 3D Phone Body

The core technique here is creating a **3D extruded phone frame** from a 2D screenshot using the **S-Rectangle** and **Extrude** nodes, then surrounding it with rotated walls to form a box-like enclosure.

**Step-by-step construction:**

1. Place an **S-Rectangle** node and adjust its **height** to match the screenshot's aspect ratio.
2. Drag the screenshot image onto the S-Rectangle and **connect it to the Extrude node** (the image becomes the face texture of the 3D solid).
3. With the S-Rectangle selected, **decrease the width** until the perspective looks undistorted when the camera is pulled back.
4. Select the **Extrude** node and increase the **extrusion depth** to give the phone thickness.
5. Optionally increase the S-Rectangle's **corner radius** to round the phone's edges.
6. With the Extrude selected, go to **Transform → Rotate X** and set to approximately **−80.5°** to tilt the phone backward (toward the viewer).

> **Key Rule:** The S-Rectangle defines the *shape* and *size*; the Extrude defines the *depth*. Adjust the rectangle first, then fine-tune extrusion depth, so the proportions stay correct.

![Chart at 03:09:16](screenshots/davinci-resolve-full-course-3-hours/frame_0193_03-09-17.png)
![Chart at 03:09:51](screenshots/davinci-resolve-full-course-3-hours/frame_0194_03-09-52.png)

### Creating the Surrounding Walls (Box Enclosure)

Once the front phone face is set, the remaining three walls are made by **copy-pasting the extrude node** and rotating each copy:

| Wall | Z-Rotation | Placement |
|------|-----------|-----------|
| Right side | −95° | Slide to the right of the phone |
| Top / Back | 90° | Position behind the phone |
| Left side | −85° | Mirror to the opposite side |

**Procedure:**

1. **Cmd/Ctrl + C** (copy) the extrude node, **Cmd/Ctrl + V** (paste).
2. Connect the new extrude to the **Merge** node that feeds the main 3D scene.
3. Select the pasted extrude → **Transform → Z-Rotation** → set the angle (−95°, 90°, or −85°).
4. Drag the wall into position in the 3D viewer.
5. Repeat for each remaining wall.

> **Key Rule:** All extrude copies must connect to the **same Merge node** so they composite into one 3D scene. Forgetting this leaves each wall on a separate layer with no 3D relationship.

![Chart at 03:10:14](screenshots/davinci-resolve-full-course-3-hours/frame_0195_03-10-15.png)

> The structure will look "flat" or slightly off before motion blur and camera animation are applied. This is expected at the build stage.

---

## 2D Widget Construction (Pre-Integration into 3D)

Before the widget can be placed in the 3D phone scene, it is built and animated entirely in a **2D node graph**, then connected to the 3D environment.

### Widget Background & Masking

1. Drag a **Background** node → this is the widget's base.
2. Drag a **Rectangle Mask** and connect it to the Background (the mask clips the background).
3. Increase the mask's **corner radius** for rounded corners.
4. Decrease the mask's **width** until the shape is roughly square.
5. Select the Background → change type to **4-Corner Gradient**.
6. Set the four corner colors to **three close shades of white** and **one gray** for a subtle, modern look.

### Animated Text via "Fall Down" Effect

1. With the Background selected, press **Shift + Space**, search **"PJT"**, and select the **Fall Down Text** effect.
2. Connect the text effect to a new **Merge node** (added via Shift + Space) that sits above the Background.
3. Drag this Merge into the **viewer** to preview — the text is already animated (falling into place).
4. Change the text content (e.g., "18") and set the font to **San Fran Pro Display**.

![Chart at 03:11:45](screenshots/davinci-resolve-full-course-3-hours/frame_0196_03-11-46.png)

### Gradient Shading on Text

To give the text a colorful gradient fill:

1. Select the text node → **Shading → Properties → Gradient**.
2. Two default color stops appear. **Click between them** to insert a third stop.
3. Assign colors:
   - Stop 1 → **Blue**
   - Stop 2 → **Purple**
   - Stop 3 → **Pink**

![Chart at 03:12:22](screenshots/davinci-resolve-full-course-3-hours/frame_0197_03-12-23.png)

### Final Animation Control (Transform Node)

To animate the entire widget (scale, position) without disturbing individual sub-nodes:

1. Press **Shift + Space** and add a **Transform node** *after* the text merge.
2. This Transform now governs the whole widget composite.
3. **Keyframe the Size:**
   - At **frame 14**: drag **Size** all the way down (widget shrinks to zero).
   - About **8 frames later** (≈ frame 22): Size animates back to full.
4. Drag the final Transform into the viewer to preview the pop-in.

![Chart at 03:12:41](screenshots/davinci-resolve-full-course-3-hours/frame_0198_03-12-42.png)

> **Key Rule:** Placing the Transform node at the *end* of the 2D sub-graph means a single node controls position, size, and rotation of the entire widget. This keeps the 2D animation clean and makes it trivial to plug the finished widget into the 3D phone scene later.

---

## Common Traps & Troubleshooting

| Trap | What Goes Wrong | Fix |
|------|----------------|-----|
| Screenshot perspective looks stretched | S-Rectangle width doesn't match the image aspect | Reduce S-Rectangle **width** until the face looks undistorted at camera pull-back |
| Walls not compositing in 3D | Extrude copies not connected to the **same** Merge | Verify every wall extrude feeds into the single Merge node |
| Text gradient missing a color stop | Only two stops exist by default | Click **between** the two stops in the gradient bar to insert a third |
| Widget animation "breaks" when tweaked | Editing sub-nodes shifts the whole composite | Use the **end-of-graph Transform** for all positioning/scaling; leave sub-nodes alone |
| 3D scene looks flat / static | No motion blur or camera move yet | This is normal at the structure stage; add **Motion Blur** and camera animation in the next step |

## Bouncing Animation on a 2D Widget

### Technique
To create a **bouncing effect** on an animated widget, keyframe the vertical position across multiple frames:

1. At the starting frame, drag the element **up** over **7 frames** (counting 1–7 on the timeline).
2. Drag it **down** over **6 frames**.
3. Drag it **up** again over a shorter interval.
4. Continue with a **10-frame** downward drag, slightly offset.

The alternating, progressively smaller oscillations produce a natural "bounce and settle" motion.

---

## Placing an Animated Widget into a 3D Scene

### Node Graph Connections
To integrate a 2D animated widget into the 3D environment:

1. Drag in an **Image Plane** node.
2. Connect the widget's **Transform** output → **Image Plane** input.
3. Connect the **Image Plane** → **Merge** node.
4. Drag the Merge output into the viewer for compositing.

> **Key Rule:** The Image Plane acts as a "canvas" that positions your 2D element within 3D space. Without it, the widget remains locked to the 2D viewport.

![Chart at 03:13:33](screenshots/davinci-resolve-full-course-3-hours/frame_0199_03-13-34.png)

---

## Building a 3D App Icon Widget

### Node Chain

| Node | Purpose |
|------|---------|
| **S-Rectangle** | Defines the rounded-rectangle shape (the "app icon" silhouette) |
| **Extrude 3D** | Gives the shape depth (thickness) in Z-space |
| **Media In** | Supplies the actual logo/image to fill the shape |
| **Transform** | Controls size, position, and rotation of the 3D object |
| **Merge** | Composites the 3D object over the main 3D scene |
| **Color Corrector** *(optional)* | Tints the widget to a specific brand color |

### Step-by-Step Setup

1. **Shift + Space** → add an **S-Rectangle** node.
2. Add an **Extrude 3D** node; connect S-Rectangle → Extrude.
3. Drag in your logo image as **Media In**; connect it → Extrude input.
4. Switch the viewer to a **3D perspective angle**.
5. On the Extrude node, increase the **Extrusion Depth** under *Controls*.
6. On the Media In node, **Shift + Space** → add a **Transform**; increase **Size** so the image fills the shape (eliminates transparency at the edges).
7. On the S-Rectangle, increase the **Corner Radius** to get the rounded app-icon look.

![Chart at 03:14:00](screenshots/davinci-resolve-full-course-3-hours/frame_0200_03-14-01.png)

### Animating the 3D Widget

- Select the **Transform** node attached to the widget.
- At **frame 14**: set **Y Rotation = 0°** (keyframe).
- At **frame 44**: set **Y Rotation = 360°** → the widget completes one full spin.
- Position the widget with Transform (X, Y) so it sits beside the main hero element.

> **Key Rule:** Enabling **lighting** in the 3D scene dramatically enhances the perception of depth on extruded objects. The rotation animation alone looks flatter without a light source.

![Chart at 03:14:39](screenshots/davinci-resolve-full-course-3-hours/frame_0201_03-14-40.png)

### Tinting a Widget with a Color Corrector

1. Duplicate the **Media In** node.
2. **Shift + Space** on the duplicate → add a **Color Corrector**.
3. Drag the master **Hue (M)** slider toward the desired color (e.g., purple).
4. The entire widget now renders in that color while retaining its 3D geometry.

### Duplicating with Different Content

To create a second widget with a different logo but identical animation behavior:

1. **Select all** nodes in the first widget's chain (S-Rect → Extrude → Transform → Color Corrector → Media In).
2. **Copy → Paste** the entire chain.
3. Reconnect the new Extrude output to the Merge.
4. On the new Extrude, at **frame 14**, drag the widget to a new position (e.g., lower and to the side).
5. On the last keyframe under Transform, reverse the Y-rotation direction so the second widget spins the **opposite way**.
6. Delete the old Media In on the second chain; drag in the new logo and connect it to the Color Corrector.

![Chart at 03:15:27](screenshots/davinci-resolve-full-course-3-hours/frame_0202_03-15-28.png)

---

## Adding 3D Mesh Objects (FBX Headphones)

### Workflow

1. Drag the **FBX mesh** (e.g., headphones from the asset pack) into the node graph.
2. Connect the mesh → **Merge** node.
3. Because FBX models are typically very large in world units, select the object's **Transform** and scale it down (≈ **0.02** works as a starting point for small props).
4. Rotate on the **Y axis** to angle the model toward the camera.
5. To add a surface texture:
   - **Shift + Space** → add a **Blend** node between the mesh and Merge.
   - Drag in a **PNG texture** (e.g., from Canva) and connect it to the Blend input.
   - Decrease the **Opacity** on the Blend node for a semi-transparent "ghost" look.
6. Duplicate the pair to place a second set in a different corner of the scene.

![Chart at 03:15:54](screenshots/davinci-resolve-full-course-3-hours/frame_0203_03-15-55.png)

---

## Camera Animation for a Cinematic Pull-Out

### Procedure

1. Select the **3D Camera** node.
2. **Frame 1 (start):**
   - Push the camera **all the way in** (close-up on the hero widget).
   - Set **Z Rotation** to a non-zero value (e.g., −15°) to introduce a subtle spin.
   - **Keyframe** all camera parameters (Position X/Y/Z, Rotation X/Y/Z, Focal Length).
3. **Last frame:**
   - Set **Z Rotation = 0°** (spin resolves to neutral).
   - Pull the camera **all the way out** (wide shot revealing all widgets and 3D props).
4. Keyframe the end-state values.

> **Key Rule:** Always keyframe **every** camera parameter on both the first and last frame. This gives you full control to retime or adjust the curve later without having to rebuild the animation from scratch.

![Chart at 03:16:44](screenshots/davinci-resolve-full-course-3-hours/frame_0204_03-16-45.png)

---

## Quick-Reference: Node Connections Summary

```
S-Rectangle ──► Extrude 3D ◄── Media In (logo)
                    │
                    ▼
               Transform (size / position / rotation)
                    │
                    ▼
            Color Corrector (optional tint)
                    │
                    ▼
                  Merge  ──►  Viewer
                    ▲
                    │
         FBX Mesh / Blend (texture) ──► Merge
```

- **Extrusion Depth** (Extrude node, Controls tab) → thickness of the 3D shape.
- **Corner Radius** (S-Rectangle) → rounded app-icon silhouette.
- **Blend Opacity** → transparency of texture overlays on 3D meshes.
- **Scale ≈ 0.02** → typical starting value for normalising FBX model size in the scene.

## 3D Scene Lighting & Rendering in DaVinci Resolve Fusion

### Setting Up Hardware Rendering with Lighting

Before a 3D composition will display realistic shading and depth, the **Render 3D** node must be configured correctly.

1. Select the **Render 3D** node.
2. Change the **Software/Hardware** type to **Hardware render**.
3. Enable the **Lighting** and **Shadows** options in the render settings.

> **Key Rule:** Lighting and shadow calculations are computationally expensive. Always disable motion blur and high-quality render settings while you are *building and adjusting* the scene, then re-enable them only for the final playback or export.

### Ambient Light

- Add via **Shift + Space** → select **Ambient Light**.
- Connect the ambient light output to the **Merge 3D** node.
- Drag **Intensity** up to provide a uniform base fill across all objects.
- Purpose: eliminates harsh black shadows and gives every surface a minimum level of illumination so shapes read clearly.

![Chart at 03:17:00](screenshots/davinci-resolve-full-course-3-hours/frame_0205_03-17-01.png)

### Directional Light

- Add via **Shift + Space** → select **Directional Light**.
- Connect to the **Merge 3D** node.
- **Reduce intensity** significantly (directional lights are very bright by default).
- Open the **Transform** tab on the directional light.
- Rotate the **Y-axis** to set the light's angle. A value around **258°** (as demonstrated) produces convincing shadows that give objects a three-dimensional appearance.

> **Key Rule:** The directional light simulates a distant light source (like the sun). Because it is "infinite," it casts parallel shadow edges, which makes objects look solidly 3D rather than flat.

### Spotlight

- Add via **Shift + Space** → select **Spotlight**.
- Drag the spotlight **backward** in 3D space to increase the distance and soften the cone.
- Use **Transform → Rotate** to aim the cone at the focal object.
- Best used as an accent light to draw the viewer's eye to a specific prop or character.

### Motion Blur & Final Render Quality

- Open **Render 3D → Settings**.
- Toggle **Motion Blur** **ON**.
- Increase the **Quality** value.
- Result: significantly smoother and more cinematic 3D motion, described in the course as looking "better than 99% of the editing on YouTube."

> **Key Rule:** Motion blur is extremely GPU/CPU-intensive. Keep it **off** during all iterative work (rotating objects, adjusting lights, repositioning the camera). Switch it **on** only for the final render or preview playback.

![Chart at 03:18:02](screenshots/davinci-resolve-full-course-3-hours/frame_0206_03-18-03.png)

---

## Building a Multi-Object 3D Environment

### Core 3D Node Hierarchy

Every 3D scene in Fusion is built from three essential nodes:

| Node | Role |
|------|------|
| **Render 3D** | Renders all 3D objects and lights to a 2D composite frame |
| **Merge 3D** | Combines all 3D objects (meshes, shapes, lights) into a single 3D scene graph |
| **Camera 3D** | Defines the viewpoint; controls perspective, focal length, and position in 3D space |

**Wiring order:** `Camera 3D → Merge 3D → Render 3D` (all other objects feed into Merge 3D as well).

![Chart at 03:18:32](screenshots/davinci-resolve-full-course-3-hours/frame_0207_03-18-33.png)

### Adding & Texturing a 3D Object (Step-by-Step)

The instructor demonstrates the same five-step pattern for each prop (book, fish, gun, brain):

1. **Drag in** the 3D asset (FBX file or Shape 3D) and **connect** its output to the **Merge 3D** input.
2. **Size / Scale** the object down to fit the scene.
3. Open the object's **Transform** tab and **rotate** it to the desired orientation (e.g., rotate the book flat; set the fish Y-axis to −90°; set the gun Y-axis to 90° then −90° on the second instance).
4. **Duplicate a Blend node** (Cmd/Ctrl + Copy → Paste) and connect it between the object and its texture image.
5. **Drag in the texture image** that shipped with the FBX (or a downloaded image) and connect it to the **Blend** input.

> **Key Rule:** Every textured 3D object needs its own **Blend** node. Reuse the blend by copy-pasting rather than rebuilding the chain each time.

### Positioning the Camera

- Select the **Camera 3D** node.
- In **Transform**, rotate it **90° downward** (pitch) so it looks straight down at the scene—useful for a "desk layout" or "top-down" composition.
- Pull the camera **back** along its local Z-axis to frame all objects within the view.

![Chart at 03:19:03](screenshots/davinci-resolve-full-course-3-hours/frame_0208_03-19-04.png)

### Creating a Floor Plane

1. Drag in a **Shape 3D** node → connect to **Merge 3D**.
2. In **Transform**, rotate the shape **90°** on the X-axis so it lies flat (horizontal).
3. **Position** it below all other objects.
4. **Scale** it up to cover the entire visible area.
5. Connect a downloaded **rusty metal texture** image to the shape to give the floor a concrete/industrial look.

### Activating Lighting (The Critical Step)

Before adding lights, the scene will appear flat and unshaded. The instructor demonstrates that the scene "looks terrible" until the following sequence is performed:

1. Select **Render 3D**.
2. Set type to **Hardware render**.
3. Check **Enable Lighting** and **Enable Shadows**.
4. **Shift + Space** → add **Ambient Light** → connect to Merge 3D → raise intensity.
5. **Shift + Space** → add **Directional Light** → connect to Merge 3D → lower intensity → rotate Y-axis to taste.
6. **Shift + Space** → add **Spotlight** → drag it back → rotate to aim.

![Chart at 03:20:14](screenshots/davinci-resolve-full-course-3-hours/frame_0209_03-20-15.png)

### Common Traps & Troubleshooting

- **Objects appear flat / unlit:** Hardware rendering and the Lighting/Shadows checkboxes on the Render 3D node are still off.
- **Shadows are too harsh:** The directional light intensity is too high; lower it and re-angle the Y-axis.
- **A texture does not appear on a 3D object:** The texture image is not connected through a **Blend** node to that specific object—verify the node chain.
- **Performance drops to a crawl:** Motion blur or high render quality is enabled while you are still adjusting the scene. Disable them during iterative work.
- **Camera framing is wrong:** The camera has not been pulled back or rotated enough; adjust the Camera 3D Transform (position Z for distance, rotation X for pitch).

![Chart at 03:20:22](screenshots/davinci-resolve-full-course-3-hours/frame_0210_03-20-23.png)

## 3D Scene Construction in DaVinci Resolve – Merge 3D, Image Planes & Camera Animation

### Setting Up the 3D Scene with Merge 3D

The scene begins with a base 3D environment (a room with reflective surfaces). Once the base geometry is oriented (facing slightly downward), reflections become visible on surfaces. Depth of field is intentionally **deferred** to a later stage.

**Procedure:**

1. Drag the **camera** upward to create empty space above the scene for placing image planes.
2. Add a second **Merge 3D** node (Shift + Space → "Merge 3D") and connect it to the existing Merge 3D in the node graph.
   - > **Key Rule:** All child nodes connected to the secondary Merge 3D will render into the same 3D space as the primary scene, keeping the graph organized.
3. Drag an **Image Plane** node and connect it to the new Merge 3D.

`![Chart at 03:20:56](screenshots/davinci-resolve-full-course-3-hours/frame_0211_03-20-57.png)`

### Adding Image Planes with Embedded Text

An **Image Plane** is a flat rectangular surface in 3D space that accepts any source image or text as its texture.

**Steps for the first image plane:**

1. Drag your source image into the project and connect it to the Image Plane.
2. Select the Image Plane → go to **Transform** properties:
   - **Rotation X = −90°** (lays the plane flat or vertical, depending on context).
   - **Scale** the plane down to a manageable size before positioning.
   - **Position:** Drag the plane up into the open camera space.

3. Add a **Merge** node to the image (Shift + Space → "Merge") so a text layer can be composited on top.
4. Add the **"Letter Zoom In Text"** effect (search "PJT" in the effect library – part of a 60-text-animation pack).
5. In the text effect:
   - Type your content (e.g., a **serial number**).
   - Change the text color to a **darker gray** for subtlety.
   - Add a **Transform** node (Shift + Space) to fine-tune position and scale.
   - Choose a clean, legible font.

``

> **Key Rule:** Always add a Merge node between the image plane's source and any text/overlay effect. Without it, the text replaces the image rather than compositing on top.

### Duplicating and Repositioning Image Planes

To add a second and third image plane:

1. Select the entire first image-plane stack → **Cmd + C** (copy) → click in the node graph → **Cmd + V** (paste).
2. Drag the newly pasted Image Plane into the Merge 3D.
3. Delete the old image source; connect the new source image.
4. Adjust **Transform** values per plane:
   - Drag down to reposition.
   - **Rotate Y** slightly for a 3/4 angle.
   - **Rotate Z** to tilt the plane toward the camera.

`![Chart at 03:22:02](screenshots/davinci-resolve-full-course-3-hours/frame_0212_03-22-03.png)`

### Adding a Spotlight for Illumination

Because the image planes appear dark:

1. Drag a **Spotlight** node and connect it to the same Merge 3D.
2. Position the light above the planes and **rotate it downward** to cast light onto the surfaces.
3. In the Spotlight's **Controls** panel, **increase the cone angle** to soften the light pool so it partially covers the adjacent image.

``

> **Key Rule:** A wider cone angle on a spotlight reduces the hard falloff at the light's edges, producing a more natural, cinematic wash across multiple objects.

### Placing the Final Image (Book Placement)

1. Duplicate the image-plane stack again (Cmd + C / Cmd + V).
2. Reset all **Transform** values to **zero** on the new Image Plane.
3. Drag the plane **down** and position it directly on top of the book geometry in the scene.
4. Swap the image source for the final photo (e.g., "surgeon" image).
5. Change the embedded text to read **"Ken 1968"**.

`![Chart at 03:23:02](screenshots/davinci-resolve-full-course-3-hours/frame_0213_03-23-03.png)`

### Camera Keyframing and Animation

**Concept:** Animate the 3D camera to reveal the scene progressively, with the final framing showing the book and its image.

**Procedure:**

1. Go to **frame 1** of the timeline.
   - Drag the camera to the desired **starting position**.
   - Select the camera and **keyframe** its Position and Rotation.
2. Jump to approximately **frame 140**:
   - Move the camera all the way down.
   - Return **10 frames** (≈ frame 130) and **keyframe all position/rotation values** again. This creates a "holding" point before the final move.
3. Go to the **last frame** of the timeline:
   - Drag the camera further down and outward.
   - Adjust the **Rotation X** to tilt the view.

`![Chart at 03:23:12](screenshots/davinci-resolve-full-course-3-hours/frame_0214_03-23-13.png)`

### Smoothing Camera Movement with Splines

**Problem:** The camera path shows a visible **bend / kink** in the middle of the animation (around the midpoint of the timeline), caused by the keyframe holding point.

**Solution – Spline Smoothing:**

1. Open the **Spline** editor for the camera.
2. **Box-select** all keyframe points.
3. Press **S** to apply **Smooth** interpolation across the selected points.
   - > **Key Rule:** Smoothing with "S" blends the tangents of adjacent keyframes, eliminating sharp directional changes and producing a continuous, natural camera glide.

``

### Animating Text Entry via Spline

To time the text write-on effect:

1. Identify the frame in the timeline where the text should begin animating.
2. Open the **Spline** editor for the text effect (select the text widget in the node graph).
3. In the Spline panel, **select the text-animation keyframes**.
4. Hold **Option (Alt)** and **drag** the keyframes to the desired start frame.
   - > **Key Rule:** Option-dragging in the Spline editor moves the selected keyframe(s) while preserving the relative timing of the surrounding keys, letting you shift an entire text-animation window without breaking the curve.

`![Chart at 03:24:20](screenshots/davinci-resolve-full-course-3-hours/frame_0215_03-24-21.png)`

### Quick-Reference Table – Node Roles in This Scene

| Node | Role | Key Setting |
|---|---|---|
| **Merge 3D** (×2) | Shared 3D space for all geometry, lights, and image planes | Connect all children here |
| **Image Plane** | Flat surface carrying a source image + text | Rotation X −90°, scaled small |
| **Merge** (on image) | Composites text over the image texture | Insert between image and text |
| **Letter Zoom In Text** | Animated text overlay | Dark gray color, clean font |
| **Spotlight** | Illuminates the image planes | Wider cone angle for soft falloff |
| **Camera** (3D) | Reveals the scene over time | Keyframed position + rotation, smoothed via Spline "S" |

### Common Traps & Pitfalls

- **Forgetting the Merge node** between image and text causes the text to overwrite the image rather than layer on top.
- **Placing image planes before scaling them down** makes them enormous and hard to position in 3D space. Always scale first, then drag into position.
- **Sharp camera bends** at keyframe holding points look mechanical; always apply Spline smoothing (**S**) after laying down all keyframes.
- **Ignoring light cone angle** results in a harsh, circular patch of light that doesn't blend naturally across multiple objects.

## Animating a Text Plane in a 3D Scene (Camera Pan-Down)

### Keyframing the Image Plane

When the camera pans downward, the background text/image plane should twist and rise to maintain visual depth and dynamism.

**Steps:**

1. Select the **image plane** node in the Fusion graph.
2. Keyframe **all transform properties** (position, rotation, scale) on the first frame.
3. Move to the **last frame** and adjust:
   - Drag the image upward slightly.
   - Apply a rotation (yaw + tilt) so the plane appears to "twist" as the camera descends.
4. Optionally change the **font** (e.g., to *Rocky Billy*) on the text node to give the final look.
5. Scrub through the timeline to verify the image rises naturally as the camera comes down.

> **Key Rule:** Always keyframe the *starting* position first, then adjust the *ending* position. This prevents accidentally animating properties you intended to stay static.

![Chart at 03:24:40](screenshots/davinci-resolve-full-course-3-hours/frame_0216_03-24-41.png)

---

## Depth-of-Field Animation via Camera Focal Plane

### Enabling and Keyframing the Focal Plane

Before activating the render-node blur, the **focal plane** on the camera must be animated so the depth-of-field (DoF) effect tracks the correct subject across time.

**Steps:**

1. Select the **camera node** → open **Controls** → toggle **Focal Plane** ON.
   - A green bounding box appears; the **Focal Plane slider** controls its distance from the camera.
2. On the **first frame** (side-profile view): slide the focal plane up so the green box sits directly on the in-focus image.
3. At the frame where the camera **slows down** (~frame 45, where the image passes): keyframe the focal plane, then increase its value (lower it in side profile) so the box covers the full subject area.
4. On the **last frame**: adjust the focal plane so the green box is centered on the target image again.
5. Scrub the timeline and confirm the focal plane tracks the image continuously.

### Render-Node Blur Settings

| Property | Value Used | Purpose |
|---|---|---|
| **Enable** | ✔ | Turns on the render 3D node output |
| **Depth of Field** | Initially **unchecked** while adjusting blur | Lets you isolate the blur amount |
| **Blur** | ≈ **0.026** | Subtle blur; too high looks unnatural |
| **Quality** | Increased | Higher sample count for cleaner edges |
| **Depth of Field** | Re-checked | Applies the focal-plane-based blur |

> **Key Rule:** Adjust the scalar **blur** value *before* re-enabling depth of field. This prevents the focal-plane tracking from masking an overly strong blur.

### Playback Caching for Smooth Preview

After the DoF is set, the real-time render can stutter. To get smooth playback:

1. Go to the **Edit** page.
2. Navigate to **Playback → Render Cache → User**.
3. DaVinci Resolve displays a progress bar on top of the clip and renders the cache in the background.
4. Once the bar completes, playback is smooth.

![Chart at 03:26:57](screenshots/davinci-resolve-full-course-3-hours/frame_0217_03-26-58.png)

---

## Converting a 2D PNG into a 3D Object (Fusion)

### Concept

A flat PNG (e.g., a piece of paper or a character sheet) can be turned into a **3D-shape object** so it can be lit, rotated, and given parallax motion inside a Fusion 3D environment.

### Identification Criteria

- Source asset: a **PNG with a transparent background** (alpha channel preserved).
- The PNG was created via AI, had its background removed in **Canva**, and was exported as a transparent-background file.

### Execution Steps

1. In the **Effects** panel, drag a **Fusion Composition** clip onto the timeline.
2. Open the **Fusion** tab.
3. Drag a **Background** node → connect to **Media Out** → set its **Alpha** to 0 (transparent).
4. Drag a gray square (Media In 1, your PNG) → connect it; Fusion auto-creates a **Merge** node.
5. Select **Media In 1** → `Shift + Space` → add a **Transform** node.
6. Disconnect the transform from the merge; instead, build the 3D chain:
   - `Shift + Space` on the **Merge** node → add **Shape 3D**
   - Add a **Transform** node
   - Add a **Merge 3D** node
   - Add a **Render 3D** node
7. Connect **Render 3D → Media Out**.

![Chart at 03:27:45](screenshots/davinci-resolve-full-course-3-hours/frame_0218_03-27-46.png)

### Common Traps

- **Forgetting the alpha pass:** If the background node's alpha isn't zeroed, the 3D object will sit on a solid black plane instead of floating.
- **Missing the Transform node before Shape 3D:** Without it, the 2D texture won't map correctly onto the 3D geometry.
- **Not using a transparent PNG:** An opaque source file will produce a visible rectangular "sticker" in 3D space.

---

## Quick-Reference: Node Chain Summary

```
Media In 1 (PNG)
   └─► Transform
         └─► Shape 3D ──► Transform ──► Merge 3D ──► Render 3D ──► Media Out

Background (Alpha = 0)
   └────────────────────────────────────┘
```

> **Key Rule:** The **Render 3D** node is always the last node before **Media Out** in any 3D scene. It handles rasterization of the 3D geometry and composites it over the background.

## 3D Animated Page Effect in Fusion (Fusion Tab Workflow)

### Node Setup: Building the 3D Environment

The goal is to create a flat image (e.g., a newspaper or poster) that behaves as a **3D object** inside a Fusion composition, complete with perspective, rotation, and wind-like motion.

**Core Node Chain:**

| Node | Role |
|------|------|
| **MediaIn** | Source image (newspaper, lettering, etc.) |
| **Camera 3D** | Defines the virtual 3D viewpoint; connected to Merge 3D |
| **Merge 3D** | Combines the camera, the shape, and background into one 3D scene |
| **Shape 3D** (Cylinder) | Gives the flat image a curved, cylindrical surface so it bends like a page |
| **Transform (×2)** | One rotates around the shape's long axis; the other offsets the pivot for twisting |

**Step-by-step construction:**

1. `Shift + Space` → **Camera 3D**, connect its output to a **Merge 3D** node.
2. Open the **two-viewer layout** (top toolbar toggle). Select the Merge 3D's small dot to display it on the right viewer so you can see the 3D scene.
3. Add a **Shape 3D**, change its primitive from the default to **Cylinder**.
4. In the Shape 3D's **Transform** tab, rotate on the **Y-axis** (flip direction if the text appears mirrored) and **scale down** significantly so it reads as a thin sheet rather than a solid cylinder.
5. Open the **Shape 3D's node controls** to fine-tune **Radius** and **Height** until the curvature looks like a page, not a tube.

![Chart at 03:28:32](screenshots/davinci-resolve-full-course-3-hours/frame_0219_03-28-33.png)

> **Key Rule:** The more distorted the image looks at this stage, the more you need to adjust the cylinder's *radius* and *height* in the shape node's own controls—not in the 3D transform. The 3D transform handles position and rotation of the whole object; the shape controls handle the geometry.

### Using Two Transform Nodes for Realistic Twisting

The Shape 3D automatically comes with **two Transform nodes** in the graph. They serve distinct roles:

- **Transform A (front):** Rotates around the cylinder's central axis. Increasing the angle **twists the sheet around the sphere**, mimicking a page curling.
- **Transform B (behind):** Sits *behind* the shape. Under its **Pivot → Z-axis**, drag the value up until the pivot sits near the **center** of the object. This repositions the axis of rotation so the twist originates from the middle rather than the edge.

![Chart at 03:29:05](screenshots/davinci-resolve-full-course-3-hours/frame_0220_03-29-06.png)

### Keyframing for "Blowing in the Wind" Motion

To animate the page without manual per-frame work:

1. Select **Transform A**, place the playhead on the **first frame**, and **keyframe the Angle** (click the diamond next to the value).
2. Jump to the **last frame** of the clip and drag the Angle value to a new value (e.g., +90°).
3. Repeat with **Transform B**: keyframe its **Rotation (X, Y, Z)** on the first frame, then adjust on the last frame to a different combination.
4. Scrub the timeline—the page now appears to **billow and twist** as if caught in a breeze.

> **Key Rule:** The more independent keyframes you set across the two transform nodes, the more organic and "crazy" the motion becomes. Keep values moderate at first; layer complexity gradually.

![Chart at 03:29:56](screenshots/davinci-resolve-full-course-3-hours/frame_0221_03-29-57.png)

### Duplicating for Multiple Sheets (Quick-Clone Technique)

To create a second, differently-animating sheet without rebuilding the graph:

1. On the **Edit tab**, `Cmd/Ctrl + C` the entire Fusion clip.
2. `Cmd/Ctrl + V` to paste it on a new track.
3. Open the new Fusion composition → **delete its MediaIn**, replace with a different source image (e.g., a second newspaper).
4. Select the two Transform nodes and **re-keyframe** with different angle/rotation values so the two sheets move independently.

![Chart at 03:30:28](screenshots/davinci-resolve-full-course-3-hours/frame_0222_03-30-29.png)

> **Key Rule:** Anything connected downstream of the Merge 3D node will appear in the 3D environment. This means you can stack multiple shapes, particles, or images into the same scene before rendering.

---

## Compositing & Finishing on the Edit / Effects / Color Pages

### Adding a Grounding Drop Shadow (ResolveFX)

1. Drag the finished Fusion composition clip onto the timeline above your background plate.
2. Open **ResolveFX**, find **Drop Shadow**, and drag it onto the clip.
3. Set **Drop Distance** high (object appears to float), reduce **Blur** for a crisper shadow.
4. On the **Video tab** of the inspector, reposition the shadow layer so it sits naturally beneath the paper.
5. Repeat for the second sheet with a slightly different shadow offset for depth.

### Layering Atmosphere with an Adjustment Clip

Place an **Adjustment Clip** above all layers and stack these ResolveFX effects (order matters):

| Effect | Setting | Purpose |
|--------|---------|---------|
| **Fast Noise** → *Water Surface* | Contrast → 0 | Adds subtle granular texture so the background isn't too flat |
| **Zoom Blur** | Center Exclusion up, Blur low | Softens the outer edges of the frame, pulling focus to center |
| **Camera Shake** | Randomness Scale → 0, PTR Speed → ~0.03 | Gentle, slow drift that sells a handheld-camera feel without being distracting |
| **Vignette** | Softness raised slightly | Cinematic edge darkening |

![Chart at 03:31:16](screenshots/davinci-resolve-full-course-3-hours/frame_0223_03-31-17.png)

### Color Grade

On the **Color page**:

- Apply a **LUT** (the instructor's "favorite" LUT—any filmic or cinematic LUT works).
- Raise **Temperature** slightly for warmth.
- Increase **Contrast** and **Mid-Level Detail** to add punch without crushing the shadows.

![Chart at 03:31:42](screenshots/davinci-resolve-full-course-3-hours/frame_0224_03-31-43.png)

> **Key Rule:** The entire animated-page scene—from Fusion graph through final grade—can be assembled in roughly **five minutes** once the node pattern is memorised. The speed comes from cloning the composition and tweaking keyframes rather than rebuilding.

---

## "2.5-D" Depth Illusion Technique (Clouds & Lines)

### Concept

The instructor briefly demonstrates a shortcut for making **flat images of clouds and lines appear 3D** without modelling:

1. **Gather** several related flat images (cloud layers, line elements).
2. **Place** each on separate timeline tracks with a **Drop Shadow** effect to fake depth separation.
3. **Offset** shadows and slight parallax between layers to reinforce the illusion of distance.

> **Key Rule:** This is a compositing trick, not true 3D. It works best when the camera is locked-off or moves very slowly, so the parallax cues remain consistent.

![Chart at 03:31:46](screenshots/davinci-resolve-full-course-3-hours/frame_0225_03-31-47.png)

The instructor notes a full standalone tutorial exists for this multi-image parallax method; the same principles (drop shadows, layer offsets, subtle motion) carry over to any "fake-3D" composite scene.

---

## Quick-Reference Checklist

1. ☐ Camera 3D → Merge 3D → two-viewer layout
2. ☐ Shape 3D set to Cylinder; Y-rotate; scale down
3. ☐ Adjust Shape 3D radius & height (node controls, *not* transform)
4. ☐ Transform A – keyframe Angle (twist)
5. ☐ Transform B – reposition pivot Z to centre; keyframe Rotation
6. ☐ Clone composition for a second sheet; re-keyframe
7. ☐ ResolveFX Drop Shadow on each sheet (high distance, low blur)
8. ☐ Adjustment clip: Fast Noise → Zoom Blur → Camera Shake → Vignette
9. ☐ Color page: LUT + warm temperature + contrast + mid-level detail

## Polygon Line Creation in Fusion

### Concept
A **polygon line** is a freeform stroke drawn as a connected series of points. Unlike a polygon *shape* (a closed area), a polygon *line* is an open path—useful for underlines, dividers, hand-drawn accents, or animated strokes.

### Identification Criteria / Setup
- The line's color is inherited from the **Background** node it is connected to.
- To draw an open line (not a closed shape), you must **remove** the default polygon line segment before placing your own points.

### Execution Steps

1. **Create a Background node** → set its color to the desired line color (e.g., dark red).
2. **Shift + Space** → add a **Polygon** node and connect Background → Polygon.
3. **Right-click the Polygon** → *Remove Polygon Line 1* (removes the default closed shape, leaving a free-draw mode).
4. **Click points** sequentially to build a zigzag or any custom path; each click adds a vertex.
5. In the **Inspector**, increase **Border Width** (≈ 0.0018 for a thin line).
6. **Round the corners:** select the Polygon, click a corner handle, then click the small circular icon next to it to convert that vertex to a smooth/rounded joint. Repeat for each corner.

> **Key Rule:** The Background node's color = the polygon line's stroke color. Change the Background to recolor the entire line without touching the Polygon settings.

![Chart at 03:32:48](screenshots/davinci-resolve-full-course-3-hours/frame_0226_03-32-49.png)

---

## Adding a Drop Shadow for Depth

### Concept
A **Drop Shadow** node simulates a light source offset from the object, giving a flat 2D element a subtle sense of floating above the background.

### Execution Steps

1. Select the Background (or the node directly under the Polygon).
2. **Shift + Space** → add **Drop Shadow**.
3. In the Inspector, adjust:
   - **Distance** – lateral offset of the shadow (pull the handle to taste).
   - **Shadow Strength** – opacity/darkness of the shadow (drag upward for more pronounced depth).

---

## Animating the Polygon Line (Draw-On Effect)

### Concept
Keyframing the Polygon's **Length** parameter from 0 → 1 over the clip's duration creates a "line-draws-itself" animation.

### Execution Steps

1. Move the playhead to **Frame 1**, Polygon node selected.
2. In the Inspector, set **Length = 0** and insert a keyframe (click the diamond icon).
3. Move to the **last frame** of the clip.
4. Set **Length = 1** (full).
5. Open the **Spline editor**, select the keyframes, press **S** to apply a smooth ease-in/ease-out.

> **Key Rule:** Always smooth spline keyframes with **S** to avoid a mechanical, robotic draw speed.

---

## Converting a 2D Fusion Setup to a 3D Environment

### The Four-Node 3D Pipeline (Core Concept)
Any flat 2D composition can be promoted to a manipulable 3D scene by adding exactly four nodes in a fixed order:

| # | Node | Role |
|---|------|------|
| 1 | **Image Plane 3D** | Turns a 2D layer into a flat object with a position in 3D space |
| 2 | **Merge 3D** | Composites multiple 3D layers into one 3D scene graph |
| 3 | **Render 3D** | Rasterises the 3D scene graph to a 2D image (the actual camera render) |
| 4 | **Camera 3D** | Defines the viewpoint; you move/rotate this to "fly through" the scene |

### Execution Steps

1. Select your 2D merge (the node that composites your background + polygon).
2. **Shift + Space** → add **Image Plane 3D**. Disconnect the 2D merge for now.
3. **Shift + Space** → add **Merge 3D**.
4. Connect: Image Plane 3D → Merge 3D → **Render 3D** → Media Out.
5. **Shift + Space** → add **Camera 3D** and connect it to the Merge 3D.
6. Switch to **Screen / Viewport mode** and display the Merge 3D node to work in the 3D viewport.
7. Drag the Camera 3D handle to position the view (zoom in/out, pan).
8. To add more 3D layers (e.g., clouds, text, shapes):
   - **Shift + Space** → add another **Image Plane** (2D asset with alpha).
   - Connect it to the **Merge 3D**.
   - In the **Transform** tab, scale it down (a full-res image is far too large in 3D space).
   - Drag it in the viewport to the desired depth/position.
   - Duplicate extra layers with **Cmd/Ctrl + C → Cmd/Ctrl + V**, then drag the new instance onto the Merge 3D.

![Chart at 03:33:35](screenshots/davinci-resolve-full-course-3-hours/frame_0227_03-33-36.png)

### Animating the Camera Through the 3D Scene

1. Select **Camera 3D**.
2. Go to **Frame 1** → in the Transform tab, set the starting **Position X** (or Y/Z) and keyframe it.
3. Go to the **last frame** → set the ending Position and keyframe.
4. In the Spline editor, select both keyframes → press **S** for smooth easing.
5. Play: the camera glides through the 3D scene, revealing layers at different depths.

![Chart at 03:34:41](screenshots/davinci-resolve-full-course-3-hours/frame_0228_03-34-42.png)

> **Key Rule:** "Image Plane → Merge 3D → Render 3D → Camera 3D." Memorise this four-node chain; it is the fastest way to turn any existing 2D Fusion setup into a parallax / 3D fly-through with minimal extra work.

---

## Square (Instagram) Timeline with Gradient + Mask (Begin)

### Context
The instructor demonstrates a **square timeline** (1080 × 1080 or 4:5 crop) aimed at Instagram Reels, showing how to add a subtle four-corner gradient and a rounded-rectangle mask inside a Fusion composition.

### Steps Shown

1. Create a **square timeline** in the Edit page.
2. **Effects** → drag a **Fusion Composition** clip onto the timeline; trim to desired length.
3. Open the **Fusion** tab.
4. Add a **Background** node → connect to Media Out → set color to **white**.
5. Duplicate the Background (**Cmd/Ctrl + C, Cmd/Ctrl + V**), connect the copy.
6. On the duplicate, change it to a **Four-Corner Gradient** tool and select four slightly different shades of white.
7. Add a **Rectangle** mask; increase the **Corner Radius** for rounded edges.

![Chart at 03:35:57](screenshots/davinci-resolve-full-course-3-hours/frame_0229_03-35-58.png)

> **Note:** This section is the start of a new example; the transcript cuts off mid-demonstration of the rounded-rectangle mask setup.

---

## Quick-Reference Cheat Sheet

| Task | Shortcut / Action |
|------|-------------------|
| Add any node | **Shift + Space** |
| Duplicate a node | **Cmd/Ctrl + C → Cmd/Ctrl + V** |
| Smooth spline keyframes | Select keyframes → **S** |
| Remove default polygon line | Right-click Polygon → *Remove Polygon Line 1* |
| Promote 2D → 3D | Insert **Image Plane 3D → Merge 3D → Render 3D + Camera 3D** |
| Resize a 3D asset | Select Image Plane → **Transform** tab → drag Size down |

## Fusion Node Graph: Animated App-Icon Widget Assembly

### Core Node Architecture

The instructor builds a layered widget system using three key node types within the Fusion node graph:

| Node | Purpose in This Build |
|---|---|
| **Merge** | Layers multiple background elements (app icon, corner widgets) on top of each other |
| **Transform** | Provides a single global control point (rotation, scale, position) for an entire group of merged elements |
| **Rectangle Mask** | Defines the visible shape of a solid-color background; corner-radius parameter rounds it into an "app icon" silhouette |

> **Key Rule:** Place a **Transform** node *above* (downstream of) a **Merge** node so that one set of controls (angle, scale, position) drives every child element simultaneously. This is the principle that lets the instructor later rotate all four corner widgets as a single group.

### Building the Single App-Icon Widget

1. **Drop Shadow** – Select the main background, press **Shift + Space**, add a **Drop Shadow** node. Increase *blur*, decrease *strength* for a soft, subtle shadow.
2. **Global Transform** – Select the background, press **Shift + Space**, add a **Transform** node. Drag the shadow and background nodes so they feed *into* the Transform, making it the master controller.
3. **Merge + Rectangle Mask**
   - Select the background → **Shift + Space** → **Merge** node.
   - Drag a new **Background** node into the Merge's second input.
   - On that background, add a **Rectangle Mask**: drag *width* and *height* down to crop the shape, then drag **Corner Radius** to maximum for a rounded-rectangle "app icon."
   - Change the background **color** to **orange**.

### Bounce-In Animation (Width Keyframing)

The rectangle's **Width** is animated to simulate a springy "pop-in" before the widget is duplicated.

**Step-by-step keyframing (at 24 fps):**

| Frame Range | Width Position | Purpose |
|---|---|---|
| 0 – 8 | Drag width to **0** → set keyframe; at frame 8, overshoot *past* target width | Initial expansion with overshoot |
| 9 – 15 | Drag width back *slightly* below target; set keyframe | First undershoot |
| 16 – 22 | Drag width *slightly* above target; set keyframe | Second overshoot (smaller) |
| 23 – 28 | Drag width to final target; set keyframe | Settle |

- **Enable Motion Blur** in the node's Settings (toggle on, raise *quality*).
- **Spline smoothing:** Open the **Spline** editor, select the rectangle keyframes, drag a selection box over all of them, press **S** (smooth). Then drag the final control handle upward to create a fast-start / slow-end ease.

> **Key Rule:** After keyframing a bounce, always open the **Spline** view and press **S** to apply smooth interpolation; then adjust individual handles for ease-in/ease-out character. Without this, the motion looks robotic (linear).

### Staggering Four Corner Widgets (Copy / Paste / Rotate / Offset)

The widget is duplicated three more times, one per corner, using a **Copy → Paste → Transform-rotate → time-offset** workflow:

1. **Widget 2 (Purple):**
   - Select the existing merge + background stack → **Cmd + C / Cmd + V**.
   - Connect the new background to the new merge.
   - Add a **Transform** to the new background; set **Angle = +90°** (top-right corner).
   - Change color to **purple**.
   - **Time offset:** Select the new rectangle's keyframes in the spline, **Option-drag** the entire curve **4 frames to the right** so the bounce starts 4 frames after Widget 1.

2. **Widget 3 (Blue):**
   - Repeat copy/paste, **Angle = −90°** (bottom-left), color **blue**.
   - Offset keyframes an additional **4 frames** (starts at frame 8).

3. **Widget 4 (Green):**
   - Repeat copy/paste, rotate to the remaining corner, color **green**.
   - Offset keyframes by another **4 frames** (starts at frame 12).

> **Key Rule:** Because every widget is a *child* of the same parent merge, each copy inherits the bounce animation automatically. You only need to (a) rotate its Transform, (b) change its color, and (c) shift its keyframe timing—no re-keyframing.

### Final Group Rotation (Master Transform)

All four corner widgets now feed into one **Merge** node.

1. Drag the individual widget merges *behind* (upstream of) the master merge.
2. Select the master merge → **Shift + Space** → add a **Transform** node.
3. **Keyframe the Angle:**
   - Frame 0: set **Angle = 250°** (widgets scattered / rotated away).
   - ~Frame 26 (just after the last widget's bounce finishes): set **Angle = 0°**.
4. **Spline ease:** Open the spline, drag the first control handle *down* so the rotation starts fast and decelerates into a smooth stop.

> **Key Rule:** The master Transform on the merge is what lets you rotate *all four widgets simultaneously* as one rigid group. Without it, you would have to rotate each widget individually and keep their angles in sync manually.

### Quick-Reference: Shortcut Cheat Sheet

| Action | Shortcut |
|---|---|
| Add node to selected item | **Shift + Space** |
| Copy node (or node graph selection) | **Cmd / Ctrl + C** |
| Paste | **Cmd / Ctrl + V** |
| Smooth selected spline keyframes | **S** (in spline editor) |
| Offset keyframes (Option-drag) | **Option / Alt + drag** in spline view |
| Bring a node into the timeline | **Shift + drag** node into the timeline panel |

## Adding Quick Bevel for 3D Depth on Widgets

### Concept

A **Quick Bevel** node creates a pseudo-3D edge on flat graphic elements (text, shapes, logos) by simulating a lit bevel. In this section, it is applied to multiple UI "widgets" and the app logo in a Fusion composition to give them dimensional weight before animation.

### Steps

1. Open the node search (**Shift + Space**) and type **"Quick"** to locate the Quick Bevel node.
2. Connect the Quick Bevel node to the widget's output.
3. Adjust the two key parameters:
   - **Spread** – controls how wide/soft the bevel edge is. A lower value gives a sharp, thin line; a higher value gives a soft, rounded edge.
   - **Light Power** – controls the intensity of the simulated highlight along the bevel.
4. For the main widgets: keep spread moderate (soft look) and reduce light power slightly.
5. For the app logo: drag spread **all the way down** to create a thin crisp edge line, then lower light power for a subtle outline.

> **Key Rule:** Because the bevel sits *on top of* the Transform node, selecting the Transform node now animates the bevel, the widget graphic, and all downstream nodes simultaneously—one keyframe controls the entire stack.

### Copying the Bevel Across Multiple Widgets

- Select the fully beveled widget node group → **⌘/Ctrl + C**.
- Paste onto the next widget. The bevel parameters carry over automatically.
- Repeat for each remaining widget.
- Result: every widget now has the same 3D bevel treatment.

![Chart at 03:39:57](screenshots/davinci-resolve-full-course-3-hours/frame_0230_03-39-58.png)
![Chart at 03:40:13](screenshots/davinci-resolve-full-course-3-hours/frame_0231_03-40-14.png)

---

## Bouncy Keyframe Animation for the App Logo

### Concept

Rather than a simple scale-up, the logo "pops" in with a **bounce-ease** pattern: overshoot → undershoot → settle. This is achieved by keyframing the **Size** parameter on the Transform node at specific frame intervals.

### Keyframing Procedure (on the Transform node's Size parameter)

| Frame Offset | Size Adjustment | Purpose |
|---|---|---|
| Frame 1 | Very small (near 0) | Logo starts invisible |
| +9 frames | Overshoot slightly **above** 100 % | First bounce up |
| +8 frames | Drop **below** 100 % | Dip down |
| +7 frames | Rise **above** 100 % | Second bounce up |
| +7 frames | Drop to ≈ 100 % | Settle |
| +10 frames | Tiny upward nudge | Final micro-settle |

- After placing all keyframes: open **Settings → Motion Blur → Spline** and fine-tune the curve so the bounce feels organic rather than linear.

> **Key Rule:** Always keyframe on the **Transform** node (not on individual widget nodes) so the bevel, graphic, and any other stacked nodes scale in unison.

![Chart at 03:40:44](screenshots/davinci-resolve-full-course-3-hours/frame_0232_03-40-45.png)

---

## Matching Colored Background via Duplicate + Blur

### Concept

To create a soft colored backdrop that *syncs* with the widget animation without manually re-animating:

1. **Duplicate** the entire widget node group (⌘/Ctrl + C, ⌘/Ctrl + V).
2. Add a **Merge** node on the background layer.
3. Paste the duplicated group and connect its Transform into the Merge node.
4. **Scale the Transform** up very large so the colored shapes fill the frame.
5. Add a **Blur** node downstream of that Transform; increase blur size until the shapes read as a soft color wash rather than distinct graphics.

The result is a background that automatically matches the timing and color of the foreground widgets.

![Chart at 03:41:43](screenshots/davinci-resolve-full-course-3-hours/frame_0233_03-41-44.png)

---

## Smooth Mouse Animation with Curved Spline Motion

### Concept

A static mouse icon (PNG of an Apple Magic Mouse) is animated across the composition to "point" at widgets. The goal is **organic, curved movement** rather than a straight diagonal line.

### Step-by-Step Execution

1. **Drag** the mouse PNG into the Fusion page; connect it to the main Merge node.
2. Add a **Transform** node downstream; size the mouse down to the desired scale.
3. On **Frame 1**, position the mouse at the start location (off to the side).
4. **Keyframe** **Center X** and **Center Y** on Frame 1 (click the diamond).
5. Move to a later frame (≈ Frame 50); drag the mouse to its end position (facing a different direction, partly off-screen).
6. **Keyframe** **Angle** on Frame 50, rotating the mouse to its target orientation.
7. Go back to Frame 1 and **keyframe Angle** at the starting orientation.

> At this stage the mouse travels in a **straight diagonal line** (visible in the viewport).

### Creating Curved Motion (Spline Adjustment)

1. Open the **Center X / Center Y** keyframe strip.
2. Select the **midpoint keyframe** (around the halfway frame) and **drag it vertically** to introduce a dip or arc.
3. Select the surrounding spline handle and **reshape the curve** so the path bows outward rather than staying linear.
4. Repeat the process on the **Angle** keyframes: pull intermediate handles so the rotation eases rather than snaps.
5. Enable **Settings → Motion Blur → Spline** on the mouse Transform for smooth interpolated frames.

> **Key Rule:** Linear keyframes produce robotic, straight-line motion. Always insert at least one intermediate keyframe and reshape the spline handles to create a natural "swing" or "dip" in the path.

### Common Traps

- **Forgetting to keyframe Angle on Frame 1** – the mouse will jump in orientation at the start.
- **Scaling the mouse on the node itself instead of the Transform** – the bevel/blur stack will not follow the scale change.
- **Leaving Motion Blur off** – fast curved motion will show visible stepping between keyframes.
- **Blurring the background too little** – distinct shapes will compete visually with the foreground widgets; increase blur until the color reads as a wash.

## Mouse Cursor Click Animation (Keyframed Size)

### Concept
Simulate a realistic "click" by keyframing the **Scale** parameter of the mouse cursor and the target widget simultaneously, creating a brief press-and-release effect.

### Execution Steps

1. **Animate the mouse to the widget:** Keyframe the mouse's **Center X / Y** so it travels to the widget's position.
2. **Keyframe the mouse size (press):**
   - At the frame where the mouse touches the widget, keyframe the **Size** on the mouse's Transform node.
   - Move forward ~7–8 frames → reduce size (simulates pressing down).
   - Move another 5–6 frames → increase size back to original (simulates release).
3. **Keyframe the widget size (press):**
   - Select the widget's Transform node.
   - At the same "click-start" frame, keyframe the widget's **Size**.
   - 8 frames later → scale down (widget compresses).
   - 6 frames later → scale back up.

> **Key Rule:** Both the cursor and the widget must share the same keyframe start point so the press appears synchronized. The widget's scale-down/up uses the same 8-frame / 6-frame rhythm as the cursor for visual consistency.

![Chart at 03:43:34](screenshots/davinci-resolve-full-course-3-hours/frame_0234_03-43-35.png)

---

## Bounce-In Animation Technique

### Concept
A widget or element enters the frame with a spring-like overshoot: it expands past its target size, then oscillates back and settles. This is achieved by keyframing **Width** (or **Size**) with alternating increases and decreases.

### Execution Steps

1. **Duplicate the source clip** (Option/Alt + drag on the timeline) so the original background/animation remains untouched.
2. In **Fusion**, delete the duplicated background layers; keep only the element you want to animate.
3. **Reset** the Transform node, then navigate to the **last frame** where the element should be visible.
4. Un-keyframe all intermediate positions (use the "next keyframe" arrow repeatedly) so only the final position is locked.
5. On the **first frame**, drag the **Width** down slightly (element starts compressed).
6. Apply the bounce keyframe sequence:

| Frame Offset | Action | Purpose |
|---|---|---|
| +8 frames | Increase width past target | Overshoot (spring out) |
| +7 frames | Decrease slightly below target | Rebound |
| +7 frames | Increase back to target | Settle |
| +6 frames | Decrease slightly | Final micro-bounce |

7. **Enable Motion Blur:** Right-click the keyframe cluster → *Settings* → turn on **Motion Blur** and switch the interpolation to **Spline**. Adjust the spline curve for a more organic feel.
8. **Animate the mouse cursor separately:** Keyframe its Center X/Y over ~18 frames to drift downward, then smooth the path with the spline tool.

> **Key Rule:** The bounce sequence must always end at the element's final resting size. The number of oscillations decreases in magnitude (8 → 7 → 7 → 6 frames) to mimic a damped spring.

![Chart at 03:44:54](screenshots/davinci-resolve-full-course-3-hours/frame_0235_03-44-55.png)

---

## Text Animation Nodes

### Available Packs

| Node / Pack | Source | Notes |
|---|---|---|
| **Super Bouncy Words** | Bundled with the Bevel pack (linked in course description) | Search via `Shift + Space`; types text that bounces in. Fallback: standard **Text** node. |
| **PJT Text Pack** | Separate download linked in course description | Contains **60 pre-built text animations**. |

### Setting Up a Bouncy Text Element

1. `Shift + Space` → search **"super bouncy words up"** → add the node to the Fusion graph.
2. Drag the node output to your **Merge** node.
3. Type the desired text (e.g., *"aura lenses"*).
4. Change the text color to a muted/darker gray for contrast.
5. Add a **Transform** node above it → scale down and reposition within the composition.

---

## UI-Style Background Card

### Construction

1. Add a **Background** node.
2. Apply a **Rectangle Mask**:
   - Reduce **Width** and **Height** to frame size.
   - Set **Corner Radius** to maximum for a fully rounded card.
3. Change the background **Color** to blue (or brand color).
4. Add a **Transform** node → position the card.
5. **Animate the card bounce-in** using the same Width keyframe rhythm as the main widget (8 → 7 → 7 → 6 frames).
6. Add a text element (e.g., **"PJT"**) from the text pack, zoom in, and place it inside the blue card.

---

## Adding Images with Bounce-In and Outline

### Concept
Each product image slides/bounces into its card position, framed by rounded corners and a clean white outline for a polished UI look.

### Execution Steps

1. **Drag the image** into Fusion → connect to the **Merge** node.
2. Add a **Transform** node → scale the image down to fit the card.
3. **Rectangle Mask** on the image:
   - Increase **Width** and **Height** to crop the image to card proportions.
   - Increase **Corner Radius** to match the card's rounded corners.
4. **SM Outline node** (free, linked in the asset pack):
   - Shift-drag the node **underneath** the image in the node graph.
   - In **User Settings**, increase **Width** and **Height** of the outline to create a visible white border around the image.
5. Add a **Transform** node below the outline to fine-tune positioning.
6. Repeat for each image; apply the same **bounce-in keyframe sequence** (8 → 7 → 7 → 6 frames on Width) to make each image spring into place.

> **Key Rule:** The SM Outline node must sit *below* the image in the graph so the outline is visible around the masked edges. If placed above, the outline will be hidden.

---

## Quick-Reference: Bounce Keyframe Rhythm

| Parameter | Value |
|---|---|
| Overshoot frames | 8 |
| First rebound frames | 7 |
| Second rebound frames | 7 |
| Final settle frames | 6 |
| Interpolation | **Spline** (not linear) |
| Motion Blur | **On** |
| Symmetry | Apply the same rhythm to cursor, widget, cards, and images so the whole composition feels cohesive |

> **Key Rule:** Always use **Spline** interpolation + **Motion Blur** for any bounce animation. Linear keyframes produce robotic, mechanical motion; spline easing gives the organic "pop" that reads as professional UI motion.

## Animating UI Elements with Keyframed "Bounce-In" in Fusion

### Drop Shadow on a Transform Node

To give a flat UI graphic (e.g., an icon or panel) a subtle sense of depth:

1. Select the **Transform** node that sits atop the image.
2. Press **Shift + Space** → choose **Drop Shadow**.
3. Adjust the three parameters:
   - **Distance** – pull down (shorter offset = tighter shadow).
   - **Blur** – drag up (softer edge).
   - **Strength** – reduce slightly so the shadow doesn't overpower the graphic.

> **Key Rule:** Always apply the drop shadow to the *Transform* node, not the raw image node, so the shadow moves and scales with the transform in later keyframed animations.

![Chart at 03:47:01](screenshots/davinci-resolve-full-course-3-hours/frame_0236_03-47-02.png)

### Keyframed "Bounce-In" Size Animation

The goal is to make a UI element appear to *pop* into the scene with a spring-like overshoot.

| Frame (relative) | Action | Purpose |
|---|---|---|
| Frame 2 (first) | Keyframe **Size = 0 %** | Element starts invisible |
| Frame 10 (8 frames later) | Increase size **past 100 %** (overshoot) | Creates the "bounce" peak |
| Frame 17 | Decrease size back toward **100 %** | Spring settles |
| Frame 24 | Tiny additional overshoot / final settle | Natural damped oscillation |

After laying down all size keyframes:

- Open the **Fusion** settings panel and enable **Motion Blur** on the transform.
- Scrub or play back. The element should visually "bounce in" with a slight motion-blur smear during the fast frames.

![Chart at 03:47:33](screenshots/davinci-resolve-full-course-3-hours/frame_0237_03-47-34.png)

### Duplicating the Bounce for Multiple UI Elements (Staggered Layering)

When the scene contains several icons or panels that should appear one after another:

1. **Copy the entire node cluster** (image + transform + drop shadow) of the first element.
2. **Paste** into a new position on the canvas; reconnect the image input to the next graphic asset.
3. **Offset the keyframe timeline** so the second element's bounce starts a few frames *after* the first:
   - Select all keyframes on the new transform.
   - Hold **Option (⌥)** and drag the whole keyframe group to the right (e.g., +4 frames).
4. Repeat for a third element with an additional offset.
5. **Z-order / layering:** Place the duplicated elements *behind* the first (they should be layered back-to-front in the composite). Bring them in with **Shift + Paste** so they composite underneath.

> **Key Rule:** Stagger offsets of roughly **4 frames** between successive elements so the audience reads them as a sequential "cascade" rather than a simultaneous pop.

![Chart at 03:48:29](screenshots/davinci-resolve-full-course-3-hours/frame_0238_03-48-30.png)

### Adding the Animated Mouse-Cursor Click

1. Bring in a mouse-cursor image as its own node.
2. Position it off-screen, then **keyframe Transform → Position** so it travels to the target UI element.
3. On the arrival frame, keyframe **Size** slightly smaller (the "press" moment), then back to normal (the "release").
4. **Spline the position keyframes** for smooth easing into and out of the click point:
   - Select the position keyframes → right-click → **Spline** (or hold **Option** and drag to apply spline tangents manually).
5. **Layering fix:** The cursor must sit *in front* of every UI element.
   - Copy the cursor node, delete the original from its current (behind) position, and **paste it in front** in the node graph / composite order.

### Final Playback & Wrap-Up

- Play the full sequence from the beginning. You should see:
  - UI elements bounce in one-by-one with motion blur.
  - The cursor glides over, clicks each element in turn, and the whole interaction reads as a clean product-demo / explainer animation.
- At this point the project is essentially complete—no further compositing work is required for this segment.

### Quick Reference: Keyframe Offset Technique

| Step | Shortcut / Action |
|---|---|
| Select all keyframes on a transform | Click the transform's **time bar**, then **Edit → Select All** (or drag across the strip) |
| Offset the whole group | Hold **⌥ (Option)** + **drag** the selection left/right |
| Spline for smooth ease | **Right-click** keyframe → **Spline**, or hold **⌥** while dragging a single handle |
| Duplicate a node cluster | **⌘/Ctrl + C**, **⌘/Ctrl + V**, reconnect inputs |

> **Key Rule:** Always offset *after* connecting and naming the new node cluster. Offsetting an unconnected or mislabeled group makes debugging keyframe timing extremely difficult.
