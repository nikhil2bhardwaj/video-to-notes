# CLAUDE CODE FULL COURSE 4 HOURS: Build & Sell (2026)

Source: https://youtu.be/QoQBzR1NIqI

## Course Purpose and Learning Approach

Claude Code is presented as a general-purpose productivity tool—not only as a software-development assistant. The course is designed for beginners and assumes no technical background.

The teaching approach is **practical and incremental**:

- Begin with installation and basic setup.
- Introduce concepts gradually.
- Apply them by building a simple web app and hosting it online.
- Progress to advanced automation, project management, and deployment.

The instructor describes Claude Code as a productivity aid for both professional work and personal tasks, including as a kind of “second brain.” These are the instructor’s experience and estimates, not guaranteed results.

## Course Roadmap

The course covers the following areas:

| Stage | Topics |
|---|---|
| **Getting started** | Subscription, installation, and setup |
| **Development environment** | Integrated development environments (IDEs) |
| **Project setup and building** | `CLAUDE.md` as a project “brain”; building and hosting a simple web app |
| **Claude Code configuration** | The `.claude` directory, subagents, modes, and slash commands |
| **Working with larger projects** | Plan mode, context management, prompt structure, and avoiding context rot |
| **Automation and specialization** | Hooks, skills, and Model Context Protocol (MCP) |
| **Extended integrations** | Plugins, marketplaces, and Chrome DevTools integration |
| **Parallel work** | Subagents with scoped tool access, agent teams, worktrees, and session mobility |
| **Production and deployment** | Modal, webhooks, GitHub Actions, and Claude Code on the web |

## Access and Subscription

### Minimum requirement

The instructor states that Claude Code is unavailable on the free plan and requires at least a **Pro subscription**. The displayed price is approximately **$17 USD per month** in the example; prices and availability may change.

The subscription is the only paid setup requirement mentioned in this part. The instructor says the remaining setup is free.

> **Key Rule:** Check the current plan requirements and pricing before subscribing; the figures shown in a course may become outdated.

### Account setup

The initial account process involves:

1. Choosing whether to receive product-update emails.
2. Providing personal information.
3. Completing the subscription and payment flow.

## Installing Claude Code

### Use the official documentation

The instructor identifies the Claude Code documentation at `code.claude.com/docs` as the main reference for installation instructions and advanced features.

Because Claude Code and other AI tools change quickly, screens, wording, and instructions may differ from those shown in the course. The transferable skill is knowing how to locate the current instructions—not memorizing a specific interface.

![Chart at 04:53](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0001_00-04-54.jpg)

### Install through a terminal

A **terminal** is a text-based interface for running commands on a computer. The documentation provides installation commands appropriate to different environments, including macOS, Linux, WSL, and Windows.

General installation sequence:

1. Open the terminal or command prompt for your operating system.
2. Find the installation command for that environment in the official documentation.
3. Copy and run the command.
4. Wait for installation to complete.
5. Start Claude Code by entering `claude` in the terminal.

On macOS, the instructor opens Terminal through system search. On Windows, the suggested route is to search for **CMD** or **Command Prompt** using the Windows search bar.

The instructor demonstrates copying the native installation command for macOS, pasting it into the terminal, and running it. Installation may take longer if additional components need to be installed.

> **Key Rule:** Use the command recommended for your operating system. Do not assume that an installation command shown for macOS also applies to Windows.

### First launch and authentication

After installation, launch Claude Code by typing:

```text
claude
```

On the first launch, the user may need to authenticate. The transcript ends before demonstrating the authentication steps.

## Choosing a Way to Use Claude Code

The instructor introduces two access approaches:

- **Terminal:** The command-line method used for installation and launching.
- **Graphical user interface (GUI):** A visual interface that the instructor plans to demonstrate later.

Beginners who find the terminal unfamiliar can use the course’s GUI walkthrough, while learning basic terminal navigation remains useful for following installation and other setup instructions.

## Claude Code Authentication and Initial Setup

### Choose an Authentication Method

Claude Code can be connected in either of two ways:

| Method | How it works | Best suited to |
|---|---|---|
| **Claude subscription** | Sign in using an eligible Claude plan, such as Pro, Max, Team, or Enterprise. | Users who want a straightforward setup tied to a subscription. |
| **API usage** | Connect through a console account and pay based on API usage. | Users who prefer usage-based billing or need API-based integration. |

1. Start Claude Code and follow the sign-in prompt.
2. If authentication does not begin automatically, enter `\login`.
3. Select the subscription or API option and complete the sign-in process.
4. Return to the terminal and press Enter to continue.

> **Key Rule:** Authentication determines how Claude usage is billed; it does not change the basic terminal interface described here.

## Understanding the Terminal Interface

### What Claude Code Connects

Claude Code provides an AI chat interface inside a terminal. Its important capability is that it can interact with files in the **current working directory**, subject to the permissions and access settings in effect.

This enables tasks such as editing files, writing scripts, drafting text, and organizing project folders.

> **Technical clarification:** The transcript describes Claude Code as running the model locally. More precisely, the terminal application runs on the computer and can access permitted local files, while Claude’s model is generally accessed remotely. Local file access and remote model execution are separate concepts.

### Main Interface Elements

The terminal interface may display:

- **Claude Code version** — the installed application version.
- **Model** — the Claude model selected for the session.
- **Plan or account information** — the subscription or account context.
- **Current working directory** — the folder Claude Code is operating in.
- **Prompt area** — where the user enters instructions.
- **Mode and permission status** — indicates how Claude Code is allowed to act.
- **Status line** — configurable information, such as token usage or session details.

### Working Directory and Permissions

The **working directory** defines the project or folder context for a session. Before asking Claude Code to make changes, verify that it is operating in the intended location.

The transcript also describes **bypass permissions** mode. This mode may allow actions without the usual approval prompts, making it faster but potentially riskier.

- Use more restrictive permission settings when learning or working with important files.
- Confirm the working directory before authorizing file changes.
- Treat broad or automatic permissions as a meaningful safety trade-off.

> **Key Rule:** Give Claude Code access only to the files and actions necessary for the task.

## Reading Tokens and Context

### Tokens

A **token** is a unit of text processing used by the model. It is not identical to a word: a short sentence may use more tokens than it has words.

For rough estimation, tokens can be thought of as similar to words, but exact token counts depend on the text.

### Context Window

**Context** is the conversation history and related information available to the current session. The interface may show context usage as a percentage of the available capacity.

- As a session grows, it uses more of its context window.
- The transcript describes Claude Code as periodically compressing conversation history to preserve useful information while reducing its size.
- Context management matters because a crowded context window can limit how much relevant history is available to the model.

![Chart at 09:40](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0002_00-09-41.jpg)

### Session Status and Thinking Indicators

While processing a request, Claude Code may display:

- A changing activity label, such as “finagling.”
- The time spent on the request.
- Token-related information.
- Context usage.

These indicators describe session activity and resource use; they are not themselves measures of answer quality.

## Terminal Interface vs. an IDE

### What an IDE Is

An **integrated development environment (IDE)** combines several tools in one application:

1. A file and folder organizer.
2. A text or code editor.
3. An AI chat interface.

An IDE brings project files, editing, and AI assistance into a graphical interface rather than requiring all interaction to happen in a terminal.

### IDE Options Introduced

| IDE | Description in the course |
|---|---|
| **Visual Studio Code (VS Code)** | A mature, extensible editor developed by Microsoft, with broad support and a large ecosystem. |
| **Antigravity** | A newer, more AI-focused environment based on VS Code, described as more modern but with some features still in beta. |

The course recommends becoming comfortable with the terminal because it can support workflows such as running multiple sessions or using other command-line tools. An IDE offers a more visual, integrated workspace.

> **Key Rule:** The terminal and an IDE are different interfaces for working with projects; choose based on the workflow you need, and verify file scope and permissions in either environment.

## Setting Up the Development Environment

### Visual Studio Code

**Visual Studio Code (VS Code)** is a code editor that provides a file explorer, text editor, and interface for working with AI coding tools.

1. Download VS Code from its official source and select the version for your operating system.
2. Install the application.
3. Use **Open Folder** to open the project directory you want to work on.
4. Select files in the file explorer to view and edit them in the central text editor.

A project folder may contain files such as source code, configuration files, and `.gitignore`. You do not need to understand every file before using Claude Code, but knowing which folder is open helps you understand what project the AI can work with.

![Chart at 14:36](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0003_00-14-37.jpg)

### Install the Official Claude Code Extension

The built-in VS Code chat interface is not itself Claude Code. Claude Code must be installed separately as an extension.

1. Open the **Extensions** panel in VS Code.
2. Search for **Claude Code**.
3. Confirm that the publisher is **Anthropic** and that the extension is verified.
4. Install the extension using its setup wizard.

> **Key Rule:** Install extensions only from trusted, verified publishers. Unofficial extensions can pose security risks, including malware.

![Chart at 15:53](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0004_00-15-54.jpg)

## Using Claude Code in VS Code

### Choose the Interface

After installation, Claude Code can be opened from the VS Code agent interface. A separate Claude Code icon may also open it in a terminal.

For beginners, the integrated VS Code interface is generally simpler to use than managing a separate terminal window. The terminal interface and VS Code interface are different ways to interact with Claude Code; the course recommends starting with the integrated chat interface.

### Understand the Main Controls

The Claude Code panel includes:

- **Conversation history:** Access to previous conversations, where available.
- **Chat window:** The area for submitting instructions and receiving responses.
- **Permission mode:** Controls whether Claude must ask before making changes.
- **Context indicator:** Shows which open file is being supplied as context.

### Control File Context

An open file can be included as context for a request. For example, if `index.html` is selected, Claude Code can be directed to update its page title or change its styling.

However, an open file is not necessarily read in full immediately. Reading a large file can consume more context tokens and may increase usage costs. Be deliberate about which files you expose as context and what you ask Claude to inspect.

## Permission Modes and Safe Editing

### Permission Choices

Claude Code offers different permission modes, including:

| Mode | How it works | Best suited to |
|---|---|---|
| **Ask before edits** | Claude requests approval before changing local files. | Beginners or users who want close control. |
| **Edit automatically** | Claude makes edits without asking for approval each time. | Users prioritizing speed who understand the task and risks. |
| **Bypass permissions** | Reduces or removes approval checks. | Experienced users who accept greater risk. |

The instructor recommends approval-based editing as a cautious starting point, while noting that frequent prompts can slow work. More permissive modes may improve speed but reduce oversight.

> **Key Rule:** Use the least permissive mode that still supports your workflow. Greater automation increases the importance of reviewing changes.

![Chart at 17:42](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0005_00-17-43.jpg)

## Giving Claude Code Tasks

### From a Simple Edit to a Larger Refactor

Start with a specific, bounded request—for example, changing the title in `index.html`. For broader tasks, such as converting a page from dark mode to light mode, Claude Code may first analyze the project and prepare a plan.

A useful workflow is:

1. **Identify the target:** Specify the file or part of the project to change.
2. **State the desired result:** Describe the outcome clearly.
3. **Review the proposed plan:** Check the high-level steps before allowing a substantial change.
4. **Monitor execution:** Watch for progress and inspect the resulting edits.
5. **Interrupt if needed:** Use the pause control to stop work in progress and provide revised instructions.

![Chart at 19:32](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0006_00-19-33.jpg)

### Common Traps

- **Assuming VS Code chat is Claude Code:** Install the official Claude Code extension rather than relying on the generic chat panel.
- **Installing an unverified extension:** Check the publisher before installing.
- **Using permissive modes without review:** Automatic editing can save time but gives you fewer approval checkpoints.
- **Ignoring file context:** Confirm which file Claude Code is using before asking it to make changes.
- **Requesting broad changes without reviewing the plan:** For larger refactors, examine the proposed steps and stop execution if the approach needs correction.

## Using Claude Code Through a Graphical Interface

### Direct execution versus planning

In the VS Code interface, the instructor interrupts Claude Code’s current process, switches to **bypass permissions**, and chooses **“no plan”** so the agent makes changes directly.

This approach can be faster for small, well-defined edits, but it gives the agent less review before it acts.

1. Interrupt the current process if you want to change its approach.
2. Choose direct execution only when the task and workspace are clear.
3. Review the resulting code changes rather than assuming they are correct.

> **Key Rule:** Direct execution trades planning and review for speed. Use it cautiously, especially on important or shared code.

The interface shows code changes and the agent’s progress as it works. It also provides options for attaching files or folders and accessing commands. Treat progress indicators as a way to monitor activity—not as a substitute for checking the actual edits.

## Using Claude Code in Anti-Gravity

### Interface layout

Anti-Gravity presents a workspace with three main areas:

| Area | Purpose |
|---|---|
| Left | Browse project folders and files |
| Center | Read and edit file contents |
| Right | Interact with an AI agent |

Its layout is similar to VS Code, though the controls and visual styling differ.

![Chart at 22:36](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0007_00-22-37.jpg)

### Opening Claude Code

Anti-Gravity promotes Google’s Gemini models, so Claude Code may not appear as the default agent. The instructor’s workflow is to install the Claude Code extension, then select the Claude icon in the interface to open it.

The practical lesson is that the editor and the model are separate choices: a workspace can support different agents, and the interface may require extra setup to use a non-default agent.

![Chart at 23:11](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0008_00-23-12.jpg)

## Building a Website with Claude Code

### Scope and design expectations

The instructor begins with a full web page rather than only a **hero header**—the prominent section at the top of a page, often visible before scrolling. Design-inspiration galleries such as Godly.website can provide examples of visual styles and layouts.

Claude Code can accelerate website creation, but results depend on the brief, the project’s requirements, and the quality of review. The instructor’s estimate that polished sites can be built in minutes is an experience-based claim, not a guarantee.

![Chart at 24:23](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0009_00-24-24.jpg)

## Claude.md as Project-Level Context

### What Claude.md does

**Claude.md** is a project instruction file that provides persistent context to Claude Code. The instructor describes it as the workspace’s “brain”: its contents are supplied at the beginning of a conversation, before the user’s first request.

A simplified interaction therefore looks like this:

1. Claude Code receives the project instructions from Claude.md.
2. The user submits a task.
3. The model responds using both the project context and the current request.
4. The user can continue with additional instructions and feedback.

Because this context is present from the start, it can influence how the agent interprets later requests. It is distinct from an ordinary user message, which is entered during the conversation.

![Chart at 25:33](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0010_00-25-34.jpg)

### Why initial context matters

The instructor compares project instructions to setting a ship’s course. If the ship can only be steered a little during a long journey, its initial direction matters greatly. Likewise, clear project-level instructions can guide the agent’s work across many tasks.

Useful instructions should be clear and relevant to the workspace. If they are incomplete, ambiguous, or outdated, the agent may apply them inappropriately.

> **Key Rule:** Treat Claude.md as persistent project context: keep it accurate, and make important instructions explicit.

![Chart at 27:26](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0011_00-27-27.jpg)

## Workspace Detail: `node_modules`

The instructor notes a `node_modules` folder in the workspace. It is generated by the JavaScript package ecosystem when project dependencies are installed. Beginners generally do not need to edit its contents manually; focus instead on the project’s source files and configuration.

## Steering Claude Code with `CLAUDE.md`

### What steerability means

**Steerability** is the ability to narrow the range of plausible directions an AI might take. A small difference in its initial direction can lead to a substantially different result over a long interaction.

A project-level `CLAUDE.md` file helps steer Claude by providing persistent context and constraints at the start of a session. It can establish:

- The project’s purpose and scope
- Relevant conventions and preferences
- Guidance that should apply across conversations in that workspace

> **Key Rule:** Treat `CLAUDE.md` as the initial trajectory for sessions in a project: concise, specific guidance makes Claude’s responses more consistent.

### Writing effective project guidance

1. **Keep it concise.** Include information that meaningfully improves the work.
2. **Define the workspace’s bounds.** Explain what the project is for and what kinds of work belong in it.
3. **Use it for reusable conventions.** Put recurring instructions in the file rather than re-entering them in each conversation.
4. **Place it in the project directory.** Claude can then use it as shared context for sessions in that workspace, whether in the terminal or a graphical interface.

Without `CLAUDE.md`, the same guidance can be pasted into a conversation manually. The file’s main benefit is persistence and convenience.

## Three Approaches to Designing Websites with Claude Code

### 1. Rebuild from a reference design

Provide Claude with an existing design or site as a visual reference. Claude can create an implementation, capture screenshots, compare them with the reference, and refine the result over multiple iterations.

**Typical process:**

1. Supply the reference design.
2. Ask Claude to build an initial version.
3. Have it capture and inspect a screenshot.
4. Identify visual differences and revise.
5. Repeat until the result is sufficiently close.

This approach uses the reference to establish design fundamentals—such as typography, colors, layout, and button styles—while allowing the site’s content and purpose to differ.

### 2. Describe the site using a voice transcript

A voice-to-text tool can turn spoken requirements into a large block of text. This is useful for quickly communicating content, features, and preferences, then refining the result through conversation.

**Typical process:**

1. Speak the site requirements into a transcription tool.
2. Give the transcript to Claude as a specification.
3. Review the first version.
4. Clarify or revise requirements through follow-up prompts.

A transcript can accelerate specification, but it does not supply a visual reference. Expect to iterate on the design rather than assume one spoken prompt will produce a finished site.

### 3. Add components from a component library

Component libraries provide reusable interface elements. Some services offer a prompt that describes a selected component so it can be copied into Claude Code.

**Typical process:**

1. Find a component that suits the project.
2. Copy its prompt or implementation instructions.
3. Paste them into Claude Code.
4. Specify where and how to use the component.

Examples include animated backgrounds, buttons, sign-in elements, and cards.

![Chart at 33:23](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0012_00-33-24.jpg)

### Comparing the approaches

| Approach | Best for | Main input | Main limitation |
|---|---|---|---|
| Reference design and screenshot iteration | Establishing a visual direction quickly | Existing site or design | Requires repeated visual comparison and refinement |
| Voice transcript | Communicating requirements and content quickly | Spoken description | Does not provide a visual target |
| Component library | Adding specific interface elements | Component prompt or instructions | Components may need adaptation to fit the overall design |

The instructor favors starting from a reference design because it provides a concrete visual baseline for details such as fonts, colors, and sizing. The reference can guide the design without requiring the finished site to be a copy.

## Building Locally Versus Deploying

### The distinction

**Building locally** means creating and running a website, app, or automation on your own computer. **Deploying** means making it available over the internet so other people can access it.

| Stage | Where it runs | Who can access it |
|---|---|---|
| Build locally | Your computer | Primarily you |
| Deploy | An internet-accessible environment | Other people, depending on the deployment setup |

> **Key Rule:** A project that works locally is not automatically available to others; deployment is a separate step.

This part focuses on building. Deployment is introduced as the next requirement when a project needs to be shared online.

## Design-Reference Workflow for Website Recreation

### Prepare a Design Brief in `CLAUDE.md`

A `CLAUDE.md` file can provide Claude Code with reusable project instructions. For website recreation, it can include design principles, implementation guidance, and a workflow for comparing the generated site with a reference.

- Use an existing design resource or AI research to develop the brief.
- Give Claude Code a **high-level task** and relevant design guidance rather than relying only on repeated, ad hoc prompts.
- The specific tools used to create the brief are less important than the clarity of its instructions.

### Capture the Entire Reference Website

A screenshot of only the visible section may omit important elements such as lower-page sections, layout transitions, and footer content. Capture the full page when possible.

1. Open the reference site in a browser.
2. Open developer tools:
   - **Mac:** `Command + Shift + I`
   - Alternatively, right-click the page and select **Inspect**.
3. Set the viewport to a desktop widescreen size, typically **1920 × 1080**.
4. Open the developer-tools command menu:
   - **Mac:** `Command + Shift + P`
   - **Windows:** `Control + Shift + P`
5. Search for **screenshot** and select **Capture full size screenshot**.

![Chart at 36:32](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0013_00-36-33.jpg)

### Reduce the Screenshot File Size

Large reference images can consume more context and may run into upload limits. Resize the screenshot before adding it to Claude Code.

1. Use an image-resizing tool of your choice.
2. Reduce the image dimensions or scale, then check that text and layout details remain legible.
3. Aim for a file around **4–5 MB or smaller**, adjusting the size as needed to balance clarity and file weight.

![Chart at 37:43](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0014_00-37-44.jpg)

> **Key Rule:** Reduce image size enough to make it practical to use, but preserve the details Claude Code needs to interpret the design.

### Provide the Screenshot and Style Information

Use both visual and textual context where available:

- **Reference screenshot:** Shows page structure, spacing, typography, and visual hierarchy.
- **Copied styles:** Can provide concrete details such as colors, gradients, and button styling.

A practical workflow is to add the resized screenshot to Claude Code, then copy relevant styles from the reference page using the browser’s developer tools and include them with the prompt.

![Chart at 38:55](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0015_00-38-56.jpg)

## The Core Build-and-Verify Loop

### Task → Build → Verify → Improve

Claude Code should not be treated as a one-shot generator. Its output may be incomplete on the first attempt; much of its value comes from quickly iterating and checking the result.

1. **Task:** State the desired outcome and provide the relevant project instructions, reference image, and style notes.
2. **Build:** Let Claude Code implement the requested change.
3. **Verify:** Have it inspect the result:
   - For a website, compare a screenshot of the generated page with the reference.
   - For software, run appropriate tests or other verification checks.
4. **Improve:** Use the verification results to guide another round of changes.

> **Key Rule:** Do not stop at “give it a task and let it build.” Include a verification step so the system can identify and correct issues.

### Why Iteration Matters

The transcript’s central point is that AI’s advantage is **iteration speed**, not guaranteed perfection on the first attempt. A person may produce a more precise result in one pass, but the model can often reach a strong result through several rapid build-and-check cycles.

- Expect the initial version to need refinement.
- Make verification part of the workflow, not an optional final check.
- Use visual comparison for visual tasks and automated tests for software behavior.

![Chart at 41:28](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0016_00-41-29.jpg)

## Parallel Website Development with Claude Code

### Core Workflow

Claude Code can rebuild a reference design, adapt it with new content, and refine the result through an iterative **build–inspect–revise loop**. Multiple instances can work on separate versions at the same time, letting the user compare alternatives rather than committing to a single design direction immediately.

A productive workflow is:

1. **Establish a repeatable test-and-verify process.** Give Claude Code a clear way to inspect its output, such as taking screenshots and checking them against the intended result.
2. **Build an initial version.** Ask it to reproduce the design structure and visual style of a reference.
3. **Inspect the rendered page.** Review the screenshot or open the generated `index.html` in a browser.
4. **Provide targeted revisions.** Identify specific visual or functional issues rather than restarting the task.
5. **Repeat until the page meets the desired standard.**

In the demonstrated rebuild, Claude Code recreated elements such as the payment call-to-action, hero area, cards, reviews, and decorative components. It refined the page across multiple screenshots, showing the value of iterative visual verification.

![Chart at 42:07](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0017_00-42-08.jpg)

> **Key Rule:** A reliable screenshot-and-revision loop makes autonomous development more useful: the agent can detect visual gaps and improve the result incrementally.

## Running Multiple Design Variants

### Parallel Instances

Separate Claude Code instances can develop different versions of a website simultaneously. In the demonstration, two instances worked in separate windows: one continued refining an existing design while another began a new version.

Parallel work is useful when:

- You want to compare different design interpretations.
- The task can be divided into independent versions or components.
- You can review the outputs and select the strongest direction.

The practical limit depends on available tokens and computer resources. Running several instances also increases system workload; the demonstration notes that two concurrent instances placed noticeable demand on the computer. The speaker indicates that a more efficient terminal-management setup will be covered later, so multiple open windows are presented as a simple demonstration rather than the optimal orchestration method.

![Chart at 43:26](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0018_00-43-27.jpg)

### Comparing Variants

A workflow can be designed to produce several alternatives from the same brief:

1. Provide design inspiration, such as template examples or design-aggregation sites.
2. Specify how many distinct versions to create.
3. Include the website’s purpose, audience, and desired content.
4. Let each instance build and verify its version.
5. Compare the results and choose the preferred direction for further refinement.

For example, the agent could create three candidate sites, then present them for selection. This turns parallel development into a structured design exploration process.

> **Key Rule:** Keep parallel tasks independent enough that each instance can produce a distinct, reviewable result.

## Adapting a Reference Design to New Content

### Use the Reference for Style, Not as a Literal Clone

After producing an initial design, the speaker provides a personal business website as a source of content and inspiration. The instruction is to preserve the visual approach already developed while adapting the site’s information, images, and structure to the new business.

A strong adaptation brief should clarify:

- **What to reuse:** visual formatting, layout principles, and design elements.
- **What to change:** text, images, case studies, and business-specific content.
- **What to avoid:** copying the reference site exactly.
- **What quality to target:** a professional, minimal, high-end result.
- **How to verify:** continue the screenshot loop when needed.

This separates **design inspiration** from **content source**, giving the agent guidance without requiring a one-to-one clone.

![Chart at 44:40](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0019_00-44-41.jpg)

### Supply Adequate Context

The speaker suggests providing one or more sources of design inspiration, followed by the actual business information. This information can be supplied as written material or a spoken description covering the website’s purpose and its audiences.

A useful sequence is:

1. Provide examples of the desired design direction.
2. Explain the business, its audience, and the site’s goals.
3. Supply the content to incorporate.
4. Ask the agent to adapt the design rather than copy the source.
5. Inspect the page and correct content or layout issues.

## Reviewing Visual and Functional Output

### Inspect More Than Appearance

The generated site included business messaging, case studies, testimonials, profile images, navigation pages, and links. The speaker tested a call-to-action and confirmed that it opened the expected discovery page, while another button did not yet work.

This demonstrates two separate review tasks:

| Review area | What to check |
|---|---|
| **Visual quality** | Layout, typography, image framing, spacing, decorative elements, and consistency |
| **Functionality** | Buttons, navigation, links, media controls, and other interactive elements |

A page can appear polished while still containing inactive controls or awkwardly placed content. Review both dimensions.

![Chart at 47:10](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0020_00-47-11.jpg)

### Give Specific, Actionable Feedback

Once the broad design is in place, refine individual elements with precise instructions. The speaker’s feedback included:

- Reduce the logo size.
- Use a less-heavy hero heading treatment.
- Try a serif font in a specified section.
- Make a video control functional as a lightbox or remove it.
- Reframe profile images so faces are centered.

This style of feedback is more effective than a vague request to “make it better” because it identifies the element, the problem, and the desired change.

![Chart at 48:22](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0021_00-48-23.jpg)

> **Key Rule:** For final polishing, describe each change in terms of **element + issue + desired result**.

## Common Traps and Quality Checks

### Common Traps

- **Assuming a successful build is a finished site:** The first version may still contain misplaced text, poorly framed images, or incomplete details.
- **Reviewing only screenshots:** Visual inspection does not confirm that buttons or links work.
- **Giving vague feedback:** General requests can lead to unpredictable revisions; specify the elements to change.
- **Overlooking reference-site differences:** Use the source for relevant content and inspiration, but state whether the goal is adaptation or cloning.
- **Running too many instances without planning:** Parallel work consumes resources and is easier to manage when versions are clearly separated.
- **Treating agent progress notes as the main evaluation:** The speaker focuses on the rendered output and whether it meets the goal, not on understanding every internal design note.

## Practical Checklist

1. Define the website’s purpose, audience, and desired quality.
2. Provide clear visual references and content sources.
3. State whether the reference should be adapted or reproduced.
4. Use screenshots to inspect the rendered page.
5. Test interactive elements in the browser.
6. Issue specific revision instructions.
7. Run parallel versions only when comparison is useful and resources permit.
8. Continue the build–inspect–revise loop until both appearance and functionality are satisfactory.

## Parallel Claude Code Sessions

### Benefits and Costs

Running multiple Claude Code agents in separate tabs can increase throughput: while one agent works, you can give another a task. The trade-off is **context switching**—you must remember which agent is doing what and when it needs input.

| Benefit | Cost |
|---|---|
| More work can proceed concurrently | More attention is needed to track each session |
| Different tasks can be handled in separate windows | Too many sessions can leave agents waiting for instructions |
| Each session can be reviewed and redirected independently | Switching among complex tasks can become cognitively demanding |

### Managing the Number of Sessions

1. Start with a small number of concurrent sessions.
2. Monitor how often agents are idle because they are waiting for instructions.
3. Add sessions only if you can keep them productively supplied with work.
4. Adjust the limit based on the complexity of the tasks.

The instructor’s personal guideline is to use roughly **three or four tabs**, depending on the intellectual demands of the work. As a rough test, if agents are waiting for input more than **10–20% of the time**, there may be too many active tabs.

> **Key Rule:** More concurrent agents improve throughput only when you can coordinate them effectively.

### Using Notifications to Track Sessions

A notification hook, such as a chime assigned to each window, can signal when a session has finished. Distinct sounds can help identify which window needs attention, reducing the need to check every tab continuously.

> **Key Rule:** Parallel work requires a reliable way to notice when an agent is ready for review or further instructions.

## Iterating on a Generated Website

### Review and Refine the Result

Generated websites may include useful design choices the user did not explicitly request, as well as defects that need correction. Review the rendered page, keep the elements that work, and provide specific instructions for problems.

Examples from the demonstrated site included:

- Keeping a subtle vertical-line design and serif typography that improved its visual identity.
- Removing an unnecessary play button.
- Adjusting profile images that were cropped poorly.
- Removing a duplicate logo and retaining the text logo.
- Simplifying a blurry background effect.
- Centering a testimonial section and updating the copyright year.

![Chart at 50:54](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0022_00-50-55.jpg)

### Give Specific, Observable Instructions

When refining a design, state:

1. **What to change** — for example, remove an image logo.
2. **Where it appears** — such as the top-left corner.
3. **What the desired result is** — retain only the text logo.
4. **Any measurable adjustment** — for example, move a person’s image down by about 15%.

Specific requests are easier to verify than vague feedback such as “make it look better.”

![Chart at 51:32](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0023_00-51-33.jpg)

### Verify the Changes in the Browser

After the agent makes changes, reopen or refresh the local site and inspect the result. Test interactive elements—such as buttons and links—rather than relying only on appearance.

A practical review loop is:

1. Inspect the rendered page.
2. Identify visual or functional problems.
3. Give the agent targeted changes.
4. Review the updated page.
5. Test buttons, links, and other interactions.

> **Key Rule:** Treat the generated code as a draft until you have checked the rendered page and tested its interactions.

## Building from Visual References

### Start with a Design Reference

A design reference can come from a website gallery, an existing product, or another source of inspiration. The demonstrated approach is to begin with a visual direction, then have Claude Code implement and refine a site to match the user’s specifications.

This approach can be applied beyond websites, including:

- Apps
- Dashboards
- Internal tools
- Other software interfaces

### Design for the Target Device

The demonstration begins with a desktop design. The same reference-driven process can be used with a mobile screenshot. Regardless of the initial mockup, the finished website should be checked for **responsive behavior** so it works on phones as well as desktop screens.

When reviewing mobile layouts, look for:

- Images that are poorly positioned or cropped
- Content that does not fit the screen
- Sections or controls that become difficult to use

![Chart at 52:47](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0024_00-52-48.jpg)

## Verification as a Core Development Practice

### Build a Feedback Loop

The instructor describes development as steering the agent: provide direction, let it work, then verify the result. A **verification loop** may use browser screenshots, tests, or other checks to compare the implementation with the intended result.

The key idea is not to leave the agent’s output unchecked. Verification helps reveal whether:

- The design matches the reference.
- Requested changes were implemented.
- Buttons and links work.
- The page behaves appropriately on different screen sizes.

> **Key Rule:** If results are not meeting expectations, first check whether the workflow includes a reliable verification loop.

## The `.claude` Directory

### Hidden-Folder Convention

The instructor introduces the `.claude` directory as a folder used in the Claude Code workflow. In common programming conventions, a folder name beginning with a period is treated as hidden by many file explorers, so it may not appear in a standard folder listing.

The transcript begins explaining this convention but ends before covering the directory’s contents or functions. Therefore, this section establishes only the visibility convention: **a leading period can make a folder hidden in a file explorer**.

## The `.claude` Directory: Project-Level Customization

### Purpose and Location

A project’s **`.claude` directory** is a hidden folder in the project workspace. It provides a place to configure Claude Code beyond the basic instructions in a `CLAUDE.md` file.

It can contain settings, rules, agents, skills, and other configuration files. These are optional customization points—not a requirement to use every feature.

![Chart at 55:51](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0025_00-55-52.jpg)

### Common Files and Folders

| Item | Purpose |
|---|---|
| `settings.json` | Shared project settings, including permissions and hooks |
| `settings.local.json` | Machine-specific settings intended to remain local |
| `CLAUDE.md` | Project guidance for Claude Code |
| `CLAUDE.local.md` | Local-only project guidance |
| `rules/` | A collection of focused instruction files |
| `agents/` | A place for project-specific agent configurations |
| `skills/` | A place for reusable skills |
| `.mcp.json` | Configuration for MCP integrations |

> **Key Rule:** Add only the configuration your project needs. A fully populated `.claude` directory is an example of available options, not a recommended minimum setup.

### Shared and Local Configuration

The `.local` naming convention is used for settings or instructions intended to stay on one computer rather than be shared with the project.

In Git-based projects, local files should be excluded from version control when they contain machine-specific or sensitive information. This can help prevent credentials or personal configuration from being pushed to a remote repository.

| Configuration type | Intended use | Version-control consideration |
|---|---|---|
| Shared settings and instructions | Defaults for the project or team | May be committed when appropriate |
| Local settings and instructions | Personal or machine-specific configuration | Should be ignored by Git if they must remain private |

> **Key Rule:** A filename containing `.local` does not, by itself, guarantee privacy. Confirm that the file is excluded from Git and avoid storing secrets in files that may be shared.

## Organizing Instructions with Rules

### Why Split a Large `CLAUDE.md`?

A single `CLAUDE.md` can become lengthy and difficult to maintain. The `rules/` directory lets you divide instructions into smaller files organized by topic.

Possible rule categories include:

- **Workflow:** How Claude Code should approach and complete tasks.
- **Technical defaults:** Preferred tools, conventions, and implementation choices.
- **Code style:** How code should be structured and formatted.
- **Testing:** How and when to validate changes.
- **Security:** Requirements for protecting the codebase.
- **Design and frontend:** Interface, styling, or framework-specific guidance.

![Chart at 59:32](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0026_00-59-33.jpg)

### Converting Existing Guidance into Rules

A practical way to begin is to take a structured `CLAUDE.md` and ask Claude Code to separate its existing sections into appropriate rule files.

1. Review the current `CLAUDE.md` and identify its major topics.
2. Ask Claude Code to split those topics into files under `rules/`.
3. Specify that it should follow the Claude Code rule specification.
4. Review the resulting files for accuracy, duplication, and missing guidance.

For example, workflow instructions, technical defaults, and design guidance can become separate rules rather than remaining in one large file.

![Chart at 01:00:09](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0027_01-00-10.jpg)

### Benefits and Trade-Offs

| Benefit | Why it matters |
|---|---|
| **Easier maintenance** | Update one area without editing unrelated instructions. |
| **Better organization** | Small files are easier to inspect than a very large instruction file. |
| **More granular control** | Different contributors can work with specific areas, such as styling, without changing workflow guidance. |
| **Simpler auditing** | Unneeded or outdated instructions are easier to identify. |

The trade-off is that more files require more organization. Use rules when the instruction set is large enough to benefit from separation; a small project may be better served by a single `CLAUDE.md`.

> **Key Rule:** Split instructions according to meaningful areas of responsibility—not simply to create more files.

### Avoid Unreviewed Generic Rules

Asking Claude Code to invent general “efficient coding” rules may produce vague or low-value guidance. Prefer rules grounded in the project’s actual requirements and review any generated instructions before adopting them.

The instructor also recommends learning from experienced Claude Code users, while noting that newer models may already understand conventions that older configurations needed to spell out. Therefore, avoid carrying forward lengthy instructions automatically: retain guidance that is specific, useful, and not already handled reliably by the model.

## Other `.claude` Capabilities

### Agents and Skills

The `agents/` and `skills/` directories provide additional ways to extend Claude Code. They are organized separately from general project rules and can support more specialized or reusable workflows. Their detailed use is deferred to later course material.

### Practical Starting Point

A simple setup can begin with:

1. A project-level `CLAUDE.md` for core guidance.
2. A `rules/` directory if the instructions become large or need clearer separation.
3. Local configuration only when machine-specific settings are needed.
4. Agents, skills, hooks, or MCP configuration only when there is a concrete use case.

![Chart at 01:02:03](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0028_01-02-04.jpg)

## Claude Code Configuration Scopes

Claude Code can use guidance at multiple levels. These files help establish persistent instructions and context for the model.

### The Three Levels

| Scope | Typical location | Applies to |
|---|---|---|
| **Personal global** | `~/.claude/CLAUDE.md` | Workspaces used by that person |
| **Project or workspace** | A `CLAUDE.md` in the project, or project-specific `.claude` configuration | The current repository or workspace |
| **Enterprise-managed** | A centrally managed system-level configuration | Users or projects governed by an organization |

The `~` symbol refers to the computer user’s **home directory**, not the current project folder. Global configuration is therefore separate from configuration stored inside an individual workspace.

![Chart at 01:03:15](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0029_01-03-16.jpg)

Global guidance can define conventions shared across projects, while project-level guidance can describe the repository’s architecture and requirements. Enterprise-managed guidance provides another centrally controlled layer. The transcript identifies these levels but does not specify a complete precedence order for every configuration type.

> **Key Rule:** Put instructions that apply broadly in global configuration and instructions specific to one repository in that project’s configuration.

### Separating Shared and Project-Specific Rules

A team can use the different scopes to divide responsibilities:

- **Global rules:** Shared expectations, such as protected files, terminology, or organization-wide conventions.
- **Project rules:** Repository-specific architecture, design system, build process, deployment instructions, and other local details.
- **Enterprise rules:** Centrally managed requirements for organizations using enterprise controls.

This separation helps avoid repeating the same instructions in every project while preserving room for project-specific guidance.

![Chart at 01:04:30](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0030_01-04-31.jpg)

## Creating Project Guidance with `/init`

### What `/init` Does

When opening a repository that does not yet have a `CLAUDE.md`, run:

1. Open the project folder in Claude Code.
2. Enter `/init`.
3. Let Claude inspect the codebase and identify its structure and conventions.
4. Review the generated `CLAUDE.md`.
5. Edit it to correct or supplement the summary.

The generated file is typically placed at the **workspace root**. It is not automatically organized into a `.claude` folder, so adjust the file structure yourself if your project requires a different arrangement.

![Chart at 01:06:57](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0031_01-06-58.jpg)

A useful generated guide may cover:

- The project’s purpose
- Its architecture and important files
- Build and deployment procedures
- Design-system or coding conventions
- Relevant service or configuration details

For example, the transcript’s demonstration produces guidance for a marketing website, including its purpose, architecture, design system, and Netlify deployment configuration.

![Chart at 01:07:33](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0032_01-07-34.jpg)

### Why a Project Summary Helps

A concise `CLAUDE.md` gives Claude a reusable overview of the repository. Without one, Claude may need to inspect many files whenever it begins work. That repeated inspection can:

- Consume more tokens and increase usage costs
- Fill the prompt with detail that is not relevant to the immediate task
- Make it harder to keep the most important instructions prominent

A well-maintained summary can provide key context up front, reducing the need for repeated broad exploration. It should guide Claude, not attempt to reproduce the entire repository.

![Chart at 01:08:10](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0033_01-08-11.jpg)

## Writing Effective `CLAUDE.md` Files

### Recommended Practices

1. **Run `/init` when starting with a new repository.** Use its output as a draft, not as unquestioned documentation.
2. **Use short headings and bullet points.** Organize instructions so they are easy to scan.
3. **Favor high information density.** Keep details that materially help Claude work in the project.
4. **Review and update the file as the project changes.** Correct outdated architecture, commands, and conventions.

### Common Traps

- **Dumping transcripts or long prose into the file:** This creates noise instead of useful guidance.
- **Copying everything Claude can discover from the repository:** A summary should capture stable, important facts—not duplicate every source file.
- **Mixing global and local instructions:** Keep organization-wide rules separate from repository-specific details.
- **Treating generated documentation as automatically accurate:** Inspect and revise `/init`’s output before relying on it.

> **Key Rule:** Use `CLAUDE.md` to provide concise, durable context that Claude would otherwise have to rediscover—not as a repository dump or a substitute for reviewing the code.

## Writing Effective `CLAUDE.md` Files

A `CLAUDE.md` file provides Claude Code with persistent project instructions. Because it is loaded into context when a session starts, its contents affect both the model’s behavior and the session’s context and token use.

### Put Critical Instructions First

Claude tends to retain information from the beginning and end of a long instruction set more reliably than information buried in the middle. This is known as **primacy bias** and **recency bias**; the beginning generally has the stronger effect.

![Chart at 01:10:35](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0034_01-10-36.jpg)

1. Put **critical guardrails** at the top—for example, files that must never be deleted.
2. Follow with the project’s most important conventions and recurring requirements.
3. Keep less essential information lower in the file.

> **Key Rule:** Put instructions that must not be missed at the top of `CLAUDE.md`.

### Keep Instructions Relevant and Compact

Treat `CLAUDE.md` as **living project guidance**, not as a repository for every document Claude might need.

- Aim for roughly **200–500 lines**, and avoid exceeding 500 lines.
- Do not paste entire style guides, API references, or other large documents into the file.
- Instead, identify the specific API endpoints, conventions, or instructions needed for the project and include only those.
- Use `@include` to pull in another file when needed, but avoid adding numerous included files without a clear reason.
- Review and prune the file periodically. Instructions accumulated over time can become overly specific, redundant, or counterproductive.

Large reference dumps impose recurring context and initialization costs while potentially reducing output quality.

![Chart at 01:11:47](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0035_01-11-48.jpg)

### Make Rules Concrete

Vague aspirations are not actionable instructions. Phrases such as “be smart” or “make no mistakes” do not tell Claude what behavior to produce.

Prefer rules that specify:

- **The context:** which library, platform, API, or workflow the rule concerns.
- **The required behavior:** what Claude should do.
- **The constraint:** what it must avoid or preserve.

### Convert Repeated Mistakes into Rules

When Claude repeats the same project-specific mistake, capture the correction in `CLAUDE.md` so future sessions can apply it.

1. Notice a recurring error, such as incorrect use of a library or API.
2. Explain the correct behavior to Claude.
3. Ask Claude to add that guidance to `CLAUDE.md`.
4. Review the new rule to ensure it is useful and concise.

The speaker suggests considering this after Claude makes the same mistake more than two or three times.

> **Key Rule:** A recurring correction is a candidate for a persistent project rule.

### Find Current Practices Carefully

Claude Code practices evolve quickly. The speaker describes using recent posts on X, summarized with Grok, to identify current high-value patterns. Treat such summaries as **idea sources**: check that any suggested practice is relevant to the project before adding it to `CLAUDE.md`.

## Auto Memory

### What Auto Memory Does

In addition to `CLAUDE.md`, Claude Code can use a separate **memory file** to retain information across sessions. When asked to remember something, Claude writes it to this file; the saved information can then be available in a fresh session.

![Chart at 01:16:02](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0036_01-16-03.jpg)

The speaker demonstrates this with personal information: Claude initially does not know the user’s brother’s name. After being told to remember that the name is George, Claude can answer the same question in a new session.

### Memory Versus Project Instructions

| Feature | `CLAUDE.md` | Auto memory |
|---|---|---|
| Primary role | Provides instructions and constraints | Stores remembered information or notes |
| How it is populated | Written or maintained as project guidance | Can be updated when Claude is asked to remember something |
| Session use | Loaded as instruction context | Injected into new sessions as a separate memory source |
| Best suited to | Project conventions, required workflows, guardrails | Information worth carrying forward between sessions |

The transcript also refers to enterprise, global, and local `CLAUDE.md` files. Auto memory is separate from those instruction files and should not be treated as a replacement for project rules.

> **Key Rule:** Use `CLAUDE.md` to direct Claude’s work; use auto memory for information Claude should retain across sessions.

## Agents: Initial Orientation

Claude Code also includes **agents**, introduced in the transcript as a feature for more specialized workflows. The speaker points to an `agents` subfolder within the local `.claude` settings directory, but defers detailed agent development to a later part of the course.

![Chart at 01:17:18](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0037_01-17-19.jpg)

## Subagents: Purpose and Structure

A **subagent** is a specialized agent that a parent agent can delegate a task to. It runs with its own context and returns a result to the parent.

A subagent definition can specify:

- **Name and description** — what the agent is for.
- **Tools** — which capabilities it may use.
- **Model** — which model performs the task.
- **Maximum turns** — how long it may work autonomously.
- **Memory scope** — whether its memory is global or local.
- **Instructions** — how it should perform the task and report results.

![Chart at 01:17:55](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0038_01-17-56.jpg)

### Parent–Child Delegation

When a user asks the parent agent to use a subagent, the parent:

1. Identifies an appropriate available agent.
2. Creates a task for that agent.
3. Sends it the task instructions and relevant input.
4. Receives the subagent’s result.
5. Uses or relays that result to the user.

In the demonstration, the parent locates a “tell me the time” agent, asks it to determine the current time, and returns the answer along with the agent’s requested greeting.

![Chart at 01:18:31](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0039_01-18-32.jpg)

> **Key Rule:** Give a subagent a clear, bounded task. It generally cannot rely on conversation context that was not explicitly passed to it.

### Context Isolation

A subagent typically starts with its own context rather than inheriting the parent’s full conversation. This separation is useful when a task would otherwise add substantial material to the parent’s context.

For example, a research agent can gather information and return a concise summary. The research process may involve many tokens, but only the summary needs to enter the parent’s context.

This can reduce context usage and may allow a less expensive model to handle delegated work. The actual savings depend on the task, models, and amount of information returned; the figures given in the demonstration are illustrative, not guaranteed.

![Chart at 01:19:10](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0040_01-19-11.jpg)

## High-Value Subagent Roles

### Research Agent

A **research agent** gathers information on a defined topic and reports its findings to the parent.

**Good uses:**

- Researching a topic or trend.
- Consulting external sources or tools.
- Returning a concise summary rather than a large body of raw research.

**Workflow:**

1. Define the research question and scope.
2. Delegate the investigation to the research agent.
3. Ask it to return key findings and a summary.
4. Use the summary in the parent agent’s work.

**Common trap:** Delegating a vague research request. Without a clear question or desired output, the agent may return excessive or unfocused information.

### Reviewer Agent

A **reviewer agent** examines work created by another agent, ideally without inheriting the original agent’s reasoning context. Its independent perspective can help identify weak assumptions, unnecessary complexity, or potential security issues.

**Workflow:**

1. Have the parent agent create the code or other deliverable.
2. Send the artifact and review criteria to a separate reviewer.
3. Ask the reviewer to identify problems and recommend improvements.
4. Have the parent evaluate and apply the useful changes.

The reviewer’s value comes partly from its distance from the original implementation: it is less invested in defending the approach that produced the work.

> **Key Rule:** Treat a reviewer’s output as recommendations for the parent to evaluate, not as automatically correct changes.

### QA and Testing Agent

A **QA or testing agent** checks whether software behaves as expected by running or assessing defined tests. This can keep test-related work from consuming the parent agent’s context and attention.

**Good uses:**

- Running a set of tests against newly created code.
- Checking whether a tool or application meets specified criteria.
- Supporting automated testing or test-driven development workflows.

**Workflow:**

1. Define the expected behavior and test criteria.
2. Delegate testing or QA to the appropriate agent.
3. Return test results, failures, and relevant details to the parent.
4. Have the parent decide what to change and verify the result.

## Choosing Whether to Use a Subagent

A simple task does not automatically need a separate agent. In the demonstration, a time-telling agent illustrates how delegation works, but the parent may already be able to answer that kind of request directly.

| Task characteristic | Subagent fit |
|---|---|
| Requires extensive research | Strong fit: research can stay outside the parent’s context |
| Benefits from an independent review | Strong fit: a fresh context can challenge the original approach |
| Involves substantial testing | Strong fit: QA work can be delegated and summarized |
| Is trivial and easy for the parent | Often a weak fit: delegation may add unnecessary overhead |

## Practical Design Principles

1. **Match the agent to a recurring, distinct role.** Research, review, and QA are examples of useful specializations.
2. **Keep instructions task-focused.** A narrow assignment makes the agent’s work easier to assess.
3. **Request a concise return.** The parent usually needs findings or recommendations, not the subagent’s entire process.
4. **Use context separation intentionally.** Delegate work when isolation improves efficiency or provides a fresh perspective.
5. **Avoid unnecessary delegation.** For straightforward tasks, the parent agent may be sufficient.

> **Key Rule:** A subagent is most useful when its specialization, independent context, or delegated workload provides a clear benefit over having the parent do the work directly.

## Quality Assurance Agents

### Verifying Work Beyond Visual Design

A **QA agent** helps check whether a parent agent completed a task correctly. The verification method depends on the task:

- **Design work:** Review a screenshot and assess whether the result looks right.
- **Backend development:** Test whether the required behavior actually occurs.

> **Key Rule:** Define how success will be verified; completing the requested work is not enough if the result cannot be checked.

## Skills

### What Skills Are

**Skills** are reusable, high-level instructions that teach Claude Code how to perform a particular workflow. They can automate recurring knowledge work, especially when paired with tools such as spreadsheets or browser automation.

A skill is provided to the **parent agent** as instructions. It differs from a **subagent**, which operates as a separate agent.

| Feature | Skill | Subagent |
|---|---|---|
| How it works | Gives the parent agent a reusable procedure | Performs work as a separate agent |
| Best suited to | Repeatable workflows and operating procedures | Delegated tasks requiring independent execution |

![Chart at 01:26:25](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0041_01-26-26.jpg)

### Example: Amazon Shopping Skill

A `shop-amazon` skill instructs Claude Code to browse Amazon.ca using Chrome DevTools, compare products against the user’s criteria, and present options. Its instructions can specify required steps, including pausing for purchase approval.

The workflow demonstrated is:

1. The user describes the product need.
2. Claude Code uses the skill to search and inspect product pages.
3. It compares options and presents recommendations.
4. The user reviews the results and makes the purchase decision.

![Chart at 01:27:37](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0042_01-27-38.jpg)

This turns a website without a dedicated public API into a workflow Claude Code can operate through browser tools. Similar skills can support tasks such as lead research, Upwork applications, client welcome emails, and deliverable creation.

> **Key Rule:** Automate research and preparation freely when appropriate, but keep consequential actions—especially purchases—subject to user review and approval.

![Chart at 01:28:15](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0043_01-28-16.jpg)

## Creating and Improving Skills

### Build, Test, Refine

You do not need to write every skill from scratch. Claude Code can help draft one, but the result should be tested in a fresh instance that has not already been given the workflow’s context.

1. **Describe the workflow** you want to automate.
2. **Ask Claude Code to format it as a skill**, providing guidance on the expected skill structure if needed.
3. **Test the skill in a fresh instance** using representative requests.
4. **Identify errors or omissions** and provide specific feedback.
5. **Revise and retest** until performance is reliable.

The speaker describes this as an iterative process: measure the skill’s accuracy, correct failure points, and repeat. Reliability figures are presented as illustrative goals, not guaranteed outcomes; performance depends on the task, tools, and quality of testing.

> **Key Rule:** A skill is a maintained procedure, not a one-time prompt. Validate it against real use cases and refine it when it fails.

## Course Structure and Next Topic

The course has introduced Claude Code’s major project components: `CLAUDE.md`, local configuration, agents, skills, and rules. MCPs and `settings.json` are deferred to later lessons, with `settings.json` discussed alongside hooks.

The next topic is **permission modes**—controls over what Claude Code may do, including planning and editing behavior. Examples mentioned include Plan mode, asking before edits, and skipping permissions. The lesson begins by locating the permission-mode control in the interface.

![Chart at 01:31:14](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0044_01-31-15.jpg)

## Permission Modes in Claude Code

### Purpose and Scope

**Permission modes** determine how Claude Code handles approval before taking actions. A mode applies to the main agent and is generally passed to subagents, although subagents may override it in some situations.

The course identifies four main modes:

1. **Ask before edits** — the default approval-based mode.
2. **Edit automatically** — automatically accepts changes to existing files.
3. **Plan mode** — introduced here, with its workflow covered later in the course.
4. **Bypass permissions** — allows actions without the usual permission prompts.

![Chart at 01:31:53](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0045_01-31-54.jpg)

> **Key Rule:** Choose a permission mode according to the level of control and risk appropriate for the project. More autonomy means fewer interruptions, but also less protection against unintended actions.

### Ask Before Edits

**Concept:** Claude must request approval before changing files.

**How it works:**
- Claude identifies the file and proposed change.
- The interface displays the relevant section and asks what to do.
- The user can:
  1. Approve the proposed edit.
  2. Allow all edits for the current session.
  3. Reject the edit.
  4. Give Claude different instructions.

**Best suited to:** High-risk or sensitive codebases where every change should be reviewed.

**Trade-off:** Provides strong oversight but can interrupt work frequently.

### Edit Automatically

**Concept:** Claude automatically edits existing files, while still asking before creating new files.

**How it works:**
- Changes to pre-existing files proceed without an approval prompt.
- New-file creation still requires permission.
- Existing-file changes can be reverted through a follow-up instruction, as demonstrated in the course.

![Chart at 01:35:01](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0046_01-35-02.jpg)

**Best suited to:** Projects where faster iteration is important but new-file creation should remain controlled.

> **Key Rule:** “Edit automatically” does not mean unrestricted file creation; it specifically automates edits to existing files.

### Tool-Level Permissions

Claude Code also supports permissions configured by tool, rather than only through the main interaction mode. The course opens these settings with the `/permissions` command.

| Rule | Effect |
|---|---|
| **Allow** | The tool can be used without asking for approval. |
| **Ask** | Claude must request approval before using the tool. |
| **Deny** | The tool cannot be used. |

**Tools** are capabilities Claude Code can invoke, such as web fetching or **Bash** commands. Permission rules can be added for specific tools, allowing access to be controlled more precisely than with a broad interaction mode.

![Chart at 01:36:17](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0047_01-36-18.jpg)

### Delegate Mode

**Concept:** A coordination mode for an **agent team lead**.

- Allows the lead agent to delegate tasks to subagents.
- Restricts it to team-management tools rather than granting general tool access.
- The course notes that the agent-team feature is discussed in more detail later.

### Bypass Permissions

**Concept:** Allows Claude to proceed without normal permission prompts. As described in the course, it can edit files, create files, and perform other permitted actions without the usual confirmations.

![Chart at 01:37:30](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0048_01-37-31.jpg)

**Main risks:**
- A misunderstood request could lead to destructive actions, including deletion of important data.
- Unrestricted file creation can clutter or bloat a workspace.
- The fewer approval checkpoints there are, the less opportunity the user has to catch a mistake before it happens.

**Practical safeguard:** Review the workspace periodically and remove unnecessary files. Use bypass permissions only when the increased autonomy is appropriate to the project and its risk.

> **Key Rule:** Bypass permissions trades approval friction for greater autonomy—and greater responsibility to monitor Claude’s actions.

### Choosing a Mode

| Situation | Reasonable starting point |
|---|---|
| Every file change needs review | **Ask before edits** |
| Existing-file edits can be automated, but new files should be reviewed | **Edit automatically** |
| Work should be organized through an agent-team lead | **Delegate** |
| Maximum autonomy is appropriate and risks are understood | **Bypass permissions** |
| Work should be planned before execution | **Plan mode**; its operation is covered later in the course |

**Version note:** The transcript indicates that the availability and configuration of permission options may depend on the Claude Code version and setup.

## Workspace Hygiene and Permission Settings

### Keep the Project Workspace Lean

Claude Code may create files and dependencies while exploring different implementation approaches. Over time, unused libraries, temporary JSON files, and other artifacts can accumulate.

- Periodically review the workspace and remove files and dependencies that are no longer needed.
- Excessive clutter can slow down the computer and make the project harder for Claude Code to work with.
- Treat cleanup as part of project maintenance, especially after substantial experimentation.

> **Key Rule:** Remove only artifacts you have verified are unnecessary; avoid deleting files that may still be required by the application.

### Configure Permission Bypass Carefully

In VS Code, the permission-bypass option is controlled through the Claude Code extension settings:

1. Open the **Extensions** tab.
2. Find **Claude Code for VS Code** and open its settings using the gear icon.
3. Locate **Claude Code: Allow Dangerously Skip Permissions**.
4. Enable it only if you understand the security implications.

![Chart at 01:39:57](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0049_01-39-58.jpg)

The extension recommends this setting only for sandboxes without internet access. Enabling it in an internet-connected workspace is a deliberate risk decision. The instructor also notes that the option may not be available during a first-time setup.

Other settings—such as auto-save, new-conversation shortcuts, and disabling login prompts—are available, but the instructor does not routinely change them.

> **Key Rule:** Permission bypass reduces interaction friction, but it also reduces safeguards. Do not treat it as a default setting for an unrestricted, internet-connected environment.

## Plan Mode: Research Before Implementation

### What Plan Mode Does

**Plan mode** is a read-only exploration phase in which Claude Code can gather information and prepare a plan before changing the project.

It can:

- Read existing files in the workspace.
- Use web tools to research relevant information.
- Reason through the problem and possible approaches.
- Produce a plan document for review before implementation begins.

![Chart at 01:40:32](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0050_01-40-33.jpg)

Plan mode is especially useful for work more complex than a simple design task. It allows the developer and Claude Code to find gaps or flawed assumptions before those decisions become code.

### Why Planning Can Save Time and Tokens

Building before validating the approach creates rework. A cycle of implementation, testing, discovering a flawed approach, and rebuilding consumes both time and tokens.

The instructor gives an illustrative comparison:

| Approach | Illustrative sequence | Approximate result |
|---|---|---|
| **Build first** | Build for 15 minutes, test for 5 minutes, then rebuild for 15 minutes | About 35 minutes, before accounting for further retries |
| **Plan first** | Plan for about 5 minutes, revise the plan for about 5 minutes, then build for about 5–15 minutes | About 15–25 minutes |

The potential savings depend on the task and the quality of the plan. The broader principle is that revisions to a plan are generally cheaper than revisions to a partially built system.

![Chart at 01:43:37](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0051_01-43-38.jpg)

The instructor compares implementation to constructing with building blocks: if the design is wrong, the work may need to be dismantled and rebuilt. A blueprint or architecture plan is cheaper to revise than the finished construction.

> **Key Rule:** Validate scope, tools, and architecture before committing to implementation—particularly when a mistake would require substantial rework.

## Applying Plan-First Development to a Full-Stack Project

### Example: Proposal Generation Platform

The next project is intended to be a full-stack web application for creating and sending sales proposals. The proposed feature set includes:

- A front end and a back end.
- User authentication and login.
- Proposal generation and reusable templates.
- Client and colleague access.
- Electronic signing and payment capabilities.
- Functionality comparable in scope to document-proposal products such as DocuSign or PandaDoc.

This is substantially more complex than a landing page, making it a suitable candidate for planning before coding.

### Create a Project Specification

The first step is to capture the desired functionality in a **project specification**—a structured description of what the application should do.

1. List the product’s goals and desired capabilities.
2. Capture the initial requirements using a voice transcription tool.
3. Submit the rough transcript to Claude Code.
4. Ask Claude Code to organize it into a specification document.
5. Review and refine the specification before moving into implementation.

![Chart at 01:45:24](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0052_01-45-25.jpg)

The initial input does not need to follow a rigid formatting method. The important goal is to capture the requirements clearly enough that Claude Code can turn them into a reviewable scope.

> **Key Rule:** Use the specification as the starting point for planning. Do not treat an unreviewed voice transcript or generated plan as an approved implementation blueprint.

## Building an AI Proposal-Generation Platform

### Product Goal and Scope

The project begins with a plain-language product brief rather than a technical specification. The goal is to build a proposal-generation platform with capabilities similar to PandaDoc, while intentionally excluding a template-builder feature.

The intended workflow is:

1. A business user signs in and creates a proposal.
2. The user provides a brief description and pricing details.
3. AI generates a proposal using a supplied template.
4. The platform hosts the proposal at a shareable URL.
5. The client reviews it, signs electronically, and pays.

The design direction is **clean and Apple-inspired**, while the proposal itself should follow the supplied PDF template.

> **Key Rule:** Start by describing the product, user journey, and design goals in ordinary language. Let the coding assistant translate those into technical choices.

### Turning a Product Brief into an Implementation Plan

The assistant asks clarifying questions about the framework, database, pricing model, and signature requirements. When the user is unsure about technical choices, they can select a reasonable default and keep moving.

The assistant then produces a detailed plan covering:

- User flows and application pages
- Proposal sections based on the supplied template
- Database structure and application routes
- AI-generated content and proposal creation
- Client-facing proposal pages, signatures, and payments

![Chart at 01:47:51](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0053_01-47-52.jpg)

The implementation plan is reviewed at the **product and workflow level**. A nontechnical builder does not need to understand every database table or API route, but should confirm that the plan matches the intended experience.

> **Key Rule:** Review the plan for product correctness before implementation. Technical detail is useful, but the most important question is whether the proposed workflow serves the intended users.

### Supplying a Proposal Template

The existing proposal PDF is added to the project workspace and identified to the assistant. It provides both the content structure and a visual reference for generated proposals.

The template includes sections such as:

- Cover page
- Client problem areas
- Proposed solution
- Why the provider is a good fit
- Team information
- Working process
- Investment and contract details
- Signature and payment

The broader application interface can follow a separate design direction—in this case, a simple, minimal style—while generated proposals remain faithful to the supplied template.

![Chart at 01:48:29](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0054_01-48-30.jpg)

### Using Agents and Research

The assistant generates a comprehensive plan and delegates parts of the work to a **sub-agent** through its task mechanism. It also researches a referenced product to help inform the feature set.

This approach can help break a large build into focused tasks. However, delegation and research do not replace review: the builder should still check the final plan and test the application’s behavior.

![Chart at 01:49:05](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0055_01-49-06.jpg)

## Connecting External Services

### Supabase: Authentication and Data

**Supabase** is introduced as the service responsible for user authentication and application data. The setup process is:

1. Create a Supabase account or sign in.
2. Create a project for the application.
3. Locate the project’s API credentials.
4. Configure the application to use the appropriate credentials.

The plan uses Supabase for functions such as sign-in and storing proposal-related records.

![Chart at 01:50:53](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0056_01-50-54.jpg)

### Stripe: Payment Processing

**Stripe** is used to process payments. The demonstration creates a sandbox so payment flows can be tested without processing live transactions.

A safe setup sequence is:

1. Create a Stripe test environment.
2. Configure the application with the test credentials.
3. Test the proposal’s payment flow using test data.
4. Switch to live credentials only after the integration has been verified.

![Chart at 01:52:04](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0057_01-52-05.jpg)

### Credential Safety

API credentials grant access to connected services. They should be handled as secrets, not pasted into source code or exposed to users.

- Store private credentials in environment variables or a secure secrets manager.
- Use only the permissions and key types the application requires.
- Keep public client-side keys separate from privileged server-side secrets.
- Never include secret keys in public proposal pages, browser code, or a public repository.
- If a secret is accidentally exposed, revoke or rotate it.

> **Key Rule:** Use test credentials during development and keep privileged keys out of client-facing code. Allowing an assistant to proceed with fewer permission prompts does not make credential sharing safer.

## Practical Build Workflow

1. **Define the product in plain language:** Describe the users, core actions, required features, and exclusions.
2. **Answer clarifying questions:** Choose sensible defaults when technical preferences are unknown.
3. **Provide source material:** Add the proposal PDF and explain how its content and design should be used.
4. **Review the implementation plan:** Check the user journey, proposal sections, and integrations.
5. **Set up external services:** Configure Supabase and Stripe using appropriately protected credentials.
6. **Build and verify incrementally:** Test sign-in, proposal generation, sharing, signature capture, and payment in the test environment.

### Common Traps

| Trap | Better approach |
|---|---|
| Over-specifying technical implementation before defining the product | Begin with the desired user experience and let the assistant propose technical details |
| Accepting a plan without checking whether it matches the brief | Review the workflows and proposal sections before building |
| Treating a referenced competitor as a complete specification | Use it for context, but explicitly define what to include and exclude |
| Using live payment credentials too early | Develop and test with a sandbox first |
| Sharing privileged API secrets casually | Store secrets securely and limit their permissions |

## Planning and Delegating a Full-Stack Build

### Why Planning Improves Build Quality

A detailed plan gives the coding agent a stable reference for implementation rather than leaving it to explore multiple approaches while building. This can:

- Increase the chance of completing a substantial application in one pass.
- Reduce unnecessary exploration and token use.
- Make requirements easier to review and revise.
- Help the agent follow a consistent process, much like a human team using an SOP or checklist.

> **Key Rule:** For a large build, define the requirements and implementation plan before asking the agent to generate the application.

### Queueing Work and Parallelizing Time

Pressing **Enter** while the agent is working queues another message; it is handled after the current task completes. This lets the developer prepare follow-up instructions without interrupting the active build.

A long-running build does not require continuous observation. The developer can:

1. Submit a well-scoped task.
2. Let the agent work asynchronously.
3. Return when the task finishes or a completion notification arrives.
4. Review the output and address any items that require human action.

**Common trap:** Treating time spent watching the agent work as productive work. Use that time for other tasks, but return to review and test the result.

## Configuration and Deployment Requirements

### Separate Implementation from Setup

After generating the application, the agent requested several external setup items, including:

- A Supabase project URL and credentials.
- An Anthropic API key.
- Execution of a SQL migration.
- A Stripe webhook secret.
- Deployment to Netlify.

The developer chose to test locally before supplying all production-related details or deploying. This keeps early testing separate from external service configuration and deployment.

### Handle Credentials Safely

API keys and webhook secrets are sensitive credentials. The demonstration includes retrieving a key and entering it during setup, but keys should be treated as compromised if exposed publicly.

**Good practice:**

- Store secrets in environment variables, not in application source code.
- Avoid publishing credentials in recordings, screenshots, repositories, or chat logs.
- Revoke and replace any key that may have been exposed.
- Provide the agent only the credentials needed for the task.

> **Key Rule:** A credential shown or shared during development should be rotated if there is any chance it was exposed.

### Apply Database Migrations Deliberately

The application required a SQL migration to be pasted into the Supabase SQL editor and executed. The editor returned “Success, no rows returned,” which can be a normal result for a migration that changes database structure rather than returning data.

**Practical sequence:**

1. Review the migration and confirm it targets the intended project.
2. Execute it in the database provider’s SQL editor.
3. Check the reported result.
4. Test the application against the updated database.

**Common trap:** Assuming that “no rows returned” means the migration failed. Check the execution status and then verify the application behavior.

![Chart at 01:56:27](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0058_01-56-28.jpg)

## Local Testing and Iterative Product Feedback

### Test the User Journey, Not Just Whether the App Loads

The developer opened the local application and tested it from the user’s perspective, including signup, dashboard access, and proposal generation. This surfaced issues that a successful build alone would not reveal.

A useful first-pass test sequence is:

1. Sign up and check the confirmation or onboarding flow.
2. Sign in and verify dashboard access.
3. Navigate through the main workflow.
4. Submit realistic example data.
5. Observe whether the application clearly communicates its state.
6. Review the generated output for quality and layout.

![Chart at 01:57:03](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0059_01-57-04.jpg)

### Treat Email Confirmation as a Product and Configuration Issue

The signup flow indicated that the user needed to confirm their email, but no confirmation email arrived. The developer asked for clearer messaging and then disabled email confirmation to continue testing.

This highlights two separate concerns:

- **User experience:** Explain what the user should do after signup, such as checking their email.
- **Service configuration:** Confirm that email delivery is actually configured and working.

Disabling confirmation can be acceptable as a temporary testing choice, but it should not be assumed safe for production. Revisit the decision based on the application’s security and account-verification needs.

> **Key Rule:** When a flow depends on an external service, test both the user-facing message and the underlying service configuration.

### Improve Feedback During Long-Running Actions

Proposal generation took several seconds. A minimal loading indicator did not make it clear whether the request was progressing, stalled, or complete.

Better feedback could include:

- A clear “Generating proposal…” status.
- A disabled button to prevent duplicate submissions.
- Progress updates or meaningful processing stages, where available.
- A completion state that directs the user to the generated proposal.
- An error state with a useful next step if generation fails.

The developer’s feedback was specific: users need evidence that the action is underway, not merely a spinner.

![Chart at 01:58:50](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0060_01-58-51.jpg)

**Common trap:** Treating a loading animation as sufficient feedback for an action that takes noticeable time.

## Reviewing Generated Output and Giving Actionable Feedback

### Evaluate the Result Against the Intended Use

The generated proposal was reviewed for both content and presentation. The developer assessed the visual design and identified a specific layout issue: the text under “problem areas” was too narrow, while the benefit sections beneath items 01–04 were too wide.

This is more useful than generic feedback such as “make it look better.” Effective iteration identifies:

- **What is wrong:** A particular text region is too narrow or too wide.
- **Where it occurs:** Name the section or component.
- **What change is desired:** Give a directional adjustment, such as increasing a column’s width.

![Chart at 02:00:01](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0061_02-00-02.jpg)

### Separate Content Quality from Layout Quality

A generated document can have strong content and still need visual refinement. Review these dimensions independently:

| Review dimension | Questions to ask |
|---|---|
| Content | Does the proposal address the client’s problem and goals? |
| Clarity | Can the user understand the value and next steps? |
| Layout | Are text blocks, columns, and sections appropriately sized? |
| Feedback | Does the interface explain what is happening during generation? |
| Branding | Are typography, logo, and styling consistent? |

## Reusable Workflow

1. **Plan first:** Document requirements and intended behavior before implementation.
2. **Delegate asynchronously:** Let the agent work while using time for other tasks.
3. **Handle setup deliberately:** Complete only the integrations needed for the current test.
4. **Protect credentials:** Keep secrets out of public artifacts and rotate exposed keys.
5. **Test locally:** Exercise the full user journey with realistic inputs.
6. **Inspect state changes:** Verify that loading, success, and failure are communicated.
7. **Give precise feedback:** Identify the affected component and the desired change.
8. **Defer deployment:** Deploy after local behavior and configuration have been reviewed.

## Iterative Proposal-App Design and Testing

### Visual refinement

The proposal app was refined through short feedback loops: inspect the page, identify a specific issue, ask Claude Code to change it, and review the result.

Key design adjustments included:

- Standardize content widths and spacing across sections.
- Center the page content and constrain its width to reduce excessive desktop whitespace.
- Preserve responsive behavior while improving the desktop layout.
- Align text consistently with numbered items and other content.
- Place images deliberately and use high-quality assets.
- Adjust container boundaries, padding, and section widths to create a more cohesive layout.
- Shorten the confetti animation on the completion page.
- Replace a vague follow-up message with a direct calendar link for booking a kickoff call.

> **Key Rule:** Give the agent concrete visual feedback—such as “constrain the content width and add equal side padding”—rather than a general request to “make it look better.”

### Payment and end-to-end verification

The payment flow was tested in a sandbox environment before finalizing the experience.

1. Complete a test transaction using sandbox payment information.
2. Confirm that payment succeeds and that the confirmation screen appears.
3. Review the final page and adjust its messaging or animation.
4. Check that the resulting proposal remains accessible after payment.

![Chart at 02:01:52](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0062_02-01-53.jpg)

The proposal list was also checked to confirm that a user could reopen a proposal. A public proposal URL worked in a separate, unauthenticated browser session.

![Chart at 02:02:27](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0063_02-02-28.jpg)

> **Key Rule:** Test the complete user journey—not just the page design. Verify payment, confirmation, proposal access, and the experience for a visitor who is not logged in.

### Layout review: concept, criteria, execution, and traps

| Stage | Guidance |
|---|---|
| **Concept** | Use repeated visual review to improve page consistency and readability. |
| **Identification criteria** | Look for inconsistent widths, misaligned text, excessive whitespace, uneven padding, awkward image crops, and sections that do not align with their containers. |
| **Execution** | Describe the issue precisely, request a targeted change, then review the rendered page again. Use screenshots as references when available. |
| **Common traps** | Fixing one section’s width while making another too narrow; relying on mobile behavior to solve desktop spacing; accepting misaligned content or poorly cropped images without another review. |

![Chart at 02:04:51](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0064_02-04-52.jpg)

## Deployment and Integration

### Let the agent handle tasks it can perform

When Claude Code provides a list of manual steps—such as creating a repository or pushing code—ask whether it can complete those tasks directly. It may be able to perform some or all of the work, or explain which steps still require manual action.

> **Key Rule:** Treat an agent’s instructions as a starting point, not automatically as a list of tasks you must do yourself. Ask it to perform the work, then follow its guidance for anything it cannot complete.

### Deploying the app

The demonstrated deployment process involved:

1. Importing the existing project into a hosting provider.
2. Reviewing the detected build settings.
3. Adding the app’s environment variables from a local `.env` file.
4. Deploying the site and checking that the deployment completed successfully.
5. Configuring the Stripe webhook endpoint for the deployed app.

![Chart at 02:06:02](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0065_02-06-03.jpg)

The Stripe integration required adding a destination endpoint and selecting the relevant events. After configuration, the site and payment integration needed to be checked together.

![Chart at 02:06:38](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0066_02-06-39.jpg)

### Deployment checks and common traps

- Confirm that the deployed site is reachable at its public URL.
- Ensure required environment variables are present in the hosting environment.
- Confirm that the webhook endpoint matches the deployed application.
- Re-test the payment flow after deployment; a successful local or sandbox test alone does not establish that the deployed integration works.
- If an error appears, provide it to the agent and ask it to diagnose or fix the issue. When the agent cannot resolve it directly, use its instructions to complete the remaining steps.

> **Key Rule:** A deployment is not complete just because the site builds. Verify the live app and its connected services.

## AI as an Execution Partner

### Human agency and domain knowledge

The developer’s most valuable contribution is often deciding **what should be built** and **why it matters**, rather than manually performing every implementation step.

In the example, the proposal generator addressed a real business workflow: proposals were being created frequently and manually. Turning a voice transcript and prompt into a proposal page could reduce repetitive work. That business context came from the operator; Claude Code helped translate the idea into software.

A useful division of responsibility is:

- **Human:** Identify the problem, provide domain knowledge, set priorities, review results, and make decisions.
- **AI agent:** Implement changes, run available tasks, troubleshoot issues, and guide the user through steps it cannot perform.

### Plan mode and project steering

Using plan mode extensively helped organize the work and reduced the need for constant detailed intervention. Even when the agent handles much of the implementation, the developer still needs to steer the project by:

1. Defining the outcome and relevant business context.
2. Reviewing the agent’s plan and results.
3. Giving specific corrections.
4. Confirming that the finished workflow solves the original problem.

The session also highlights the importance of monitoring the agent’s context usage: the context indicator filled as work progressed. Long tasks can consume available context, so developers should pay attention to the agent’s working state and provide information in a focused, useful way.

## Finished App: Deployment and Validation

### Verify the Live Product

The completed proposal-generation app was deployed to a public URL and tested with an existing account. The speaker confirmed that:

- Sign-in worked.
- A previously created pipeline and its page remained accessible.
- The page layout was centered and usable.
- Strategy, setup, and fee information appeared in the intended positions.
- Signature functionality was available.

This end-to-end check established that the app was functional after deployment—not merely working in a local development environment.

![Chart at 02:09:41](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0067_02-09-42.jpg)

### Cost and Architecture

The project was a **full-stack application**, comprising a front end, back-end functionality, a database, and a login system. The speaker compared the resulting tool with a paid service and noted that hosting was available at no cost through the deployment provider, aside from the cost of using Claude Code.

A useful distinction is between:

- **Build cost:** The initial effort and AI usage required to create the application.
- **Operating cost:** Ongoing hosting, API, database, and maintenance expenses.
- **Usage cost:** Costs incurred when generating proposals or using other paid services.

A low-cost deployment does not eliminate the need to budget for security, maintenance, or future operating expenses.

## Security and Responsible Deployment

### Risks of Publishing AI-Built Applications

AI coding tools can accelerate development, but they do not guarantee that an application is secure. A public app may handle sensitive information—including usernames, passwords, email addresses, payment records, or client data—and may be discovered or probed by automated services soon after deployment.

The speaker therefore recommends caution before publishing an AI-built application, especially when it involves user accounts or sensitive data.

> **Key Rule:** A working application is not necessarily a secure application. Treat security review as a separate requirement from functional testing.

### Recommended Safeguards

1. **Limit exposure while the app is unreviewed.** Prefer internal or controlled use rather than immediately offering the application to the general public.
2. **Get an independent security review before charging users.** At minimum, have a qualified developer review authentication and the application’s handling of sensitive data.
3. **Protect user information.** Do not collect credentials, payment details, or other sensitive data unless the app has been appropriately reviewed and secured.
4. **Treat a non-obvious URL only as a minor exposure-reduction measure.** The speaker suggests avoiding simple, predictable URLs because automated scanning can discover public services. However, an obscure URL is **not** a security control and does not replace authentication, authorization, or a proper security review.
5. **Account for business and reputational risk.** A security incident can harm users as well as the person or organization operating the app.

### Common Traps

- Assuming that a polished interface means the back end is secure.
- Treating a hard-to-guess URL as protection against unauthorized access.
- Charging users before authentication and data handling have been reviewed.
- Assuming that fast, inexpensive development removes the need for ongoing security work.
- Using real consumer data in an application that has not been assessed.

## Context Management in Claude Code

### What the Context Window Measures

A **context window** is the amount of tokenized information a model can process at one time. It can include conversation history and other material used during the session. The speaker notes that context-window size varies by model and is separate from model performance: a larger window does not, by itself, mean a model is better.

In the example, Claude Opus 4.6 is described as having an approximately **200,000-token** context window. The speaker also notes that some other models have larger windows. These figures are model-specific and may change over time.

![Chart at 02:15:04](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0068_02-15-05.jpg)

### Context Compaction

When a conversation approaches its context limit, Claude Code may **compact** the conversation: compressing earlier material into a shorter representation so that more information can fit within the available context.

- Compaction can preserve important meaning while reducing token usage.
- Some detail may be lost or summarized.
- The resulting conversation may contain denser information than the original wording.
- Automated context management can occur without the user explicitly initiating it.

![Chart at 02:08:30](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0069_02-08-31.jpg)

> **Key Rule:** Compaction helps manage limited context; it does not increase the model’s underlying context-window limit.

### Inspecting Context with `/context`

The `/context` slash command displays information about what is consuming the current context window. In the demonstrated session, Claude Code reports approximately **26,400 tokens used**, or about **13%** of the stated 200,000-token capacity.

![Chart at 02:14:29](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0070_02-14-30.jpg)

The displayed usage can include more than the text the user has just typed. Therefore, a short command such as `/context` may reveal substantial existing usage from the broader session.

### Practical Context-Management Workflow

1. **Check usage with `/context`.** Use it to understand how much of the available window is occupied.
2. **Identify whether the session is becoming crowded.** A high usage level may leave less room for new instructions and project information.
3. **Use compaction when appropriate.** Compression can retain a useful summary while freeing room for continued work.
4. **Review the remaining context after compaction.** Confirm that essential project requirements and decisions are still represented.

The speaker introduces context management as a broader topic to explore through additional Claude Code commands and controls.

## Understanding Claude Code’s Context Budget

### Context Is More Than the User’s Message

Claude Code’s context includes the instructions, tools, and other information available to the model—not just the message you type. Much of this context may already be present before you submit a request.

Use the `/context` command to inspect what is consuming context in the current session.

> **Key Rule:** A short prompt can still run in a context-heavy session because system instructions and tool definitions may account for far more tokens than the prompt itself.

The transcript emphasizes that context usage may affect billed usage. Exact costs and token counts depend on the model, configuration, and current Claude Code implementation.

### Main Sources of Context

| Context source | What it contains | Who controls it |
|---|---|---|
| **System instructions** | Project and workspace guidance, rules, and memory content | Partly user-controlled |
| **System tools** | Built-in capabilities such as reading files or running shell commands | Primarily Claude Code |
| **MCP tools** | Tools added through Model Context Protocol servers | User-controlled |
| **User messages** | Requests and follow-up messages | User |

![Chart at 02:16:54](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0071_02-16-55.jpg)

The transcript describes system instructions as including global and local Claude Code guidance, individual rule files, and memory content. These instructions can accumulate across scopes, so inspect the files and layers active in a workspace rather than assuming only one instruction file is loaded.

## System Tools

### What System Tools Do

**System tools** are built-in capabilities that let Claude Code interact with files, commands, plans, and other functions. They are distinct from MCP tools, which users add themselves.

The speaker’s example showed system tools consuming roughly **16,800 tokens** at the time of recording. This is an illustrative snapshot, not a fixed amount: tool definitions and token costs can change over time.

Common tools and their purposes include:

| Tool or tool group | Purpose |
|---|---|
| **Task / task output** | Start sub-agents and retrieve their results |
| **Bash** | Run shell commands |
| **Glob** | Find files using patterns |
| **Grep** | Search file contents |
| **Read** | Read files |
| **Edit / Write** | Modify files or create and overwrite files |
| **Notebook edit** | Work with Jupyter notebooks |
| **Web fetch / web search** | Retrieve or search web content |
| **To-do write** | Maintain task lists |
| **Ask user question** | Present questions or choices to the user |
| **Enter / exit plan mode** | Switch between planning and execution modes |
| **Skill** | Coordinate the use of skills |
| **Task stop** | Stop a running task |

![Chart at 02:19:18](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0072_02-19-19.jpg)

### What You Can and Cannot Optimize

- Built-in tools form part of Claude Code’s operating environment; removing or changing them is generally not a normal user-level optimization.
- Tool availability and token overhead may evolve as the product changes.
- You can still manage **your own** context contribution by keeping project instructions focused and avoiding unnecessary additions.

> **Key Rule:** Do not assume that unused built-in tools are free of context overhead. Their definitions may be present even when your request does not use them.

## MCP Tools

### Definition and Context Trade-Off

**MCP tools** are capabilities connected through a Model Context Protocol server. Unlike built-in system tools, they are selected and configured by the user.

They extend what Claude Code can do, but their tool definitions also consume context. A large MCP integration may add many tool descriptions, even if only a few are useful for a particular task.

### Example: Browser Automation

The transcript demonstrates a Chrome DevTools MCP that lets Claude Code interact with a browser—for example, opening a site, navigating pages, and taking screenshots.

![Chart at 02:21:43](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0073_02-21-44.jpg)

This illustrates the value and cost of an MCP integration:

- **Benefit:** Claude Code gains a capability that may not be available through its built-in tools.
- **Cost:** The integration adds its own tool definitions to the context.
- **Decision:** Keep an MCP when its capabilities justify its context overhead.

### Selecting MCP Integrations

1. Identify the task the MCP is meant to support.
2. Check which tools it adds and how many are relevant to your workflow.
3. Prefer integrations with useful, targeted capabilities over ones that add many rarely used tools.
4. Recheck `/context` after adding or changing an MCP.

> **Key Rule:** MCP integrations are a context-budget choice as well as a capability choice.

## Practical Context-Audit Workflow

### Steps

1. **Run `/context`.** Review the current context breakdown before diagnosing a large token count.
2. **Separate fixed and user-controlled sources.** Distinguish built-in tools from instructions and MCP tools you have added.
3. **Inspect system instructions.** Review global guidance, workspace guidance, rule files, and memory content for duplication or unnecessary detail.
4. **Audit MCP tools.** Remove or disable integrations whose capabilities do not justify their context cost.
5. **Recheck after changes.** Compare the context breakdown to confirm whether the adjustment helped.

### Common Traps

- **Blaming the prompt alone:** The prompt may be only a small portion of total context.
- **Overlooking instruction layers:** Global, project-level, rule, and memory files can all contribute.
- **Treating MCP tools as costless:** Each integration may add definitions and increase context use.
- **Assuming token counts are permanent:** Built-in tools and their token overhead can change between versions or configurations.

## Managing Claude Code’s Context Window

### What Uses Context

Claude Code’s **context window** is the capacity available for the information used in a conversation. It includes messages and other working information, while some space may remain unused.

In the demonstrated session, the context window was **200,000 tokens**. Usage had risen from roughly **24,000 to 30,600 tokens** as the conversation continued.

| Context component | Role |
|---|---|
| **Messages** | Conversation history; in the example, messages used about 2.6% of the window. |
| **Memory and skill definitions** | Persistent or task-specific information loaded into the session; these examples used little space. |
| **Free space** | Remaining capacity available for future work. |
| **Auto-compact buffer** | Reserved space that allows Claude to summarize earlier context before the window is exhausted. |

![Chart at 02:23:32](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0074_02-23-33.jpg)

> **Key Rule:** Context usage grows as a conversation continues. Monitor it before the window becomes crowded.

### Thinking and Token Use

Claude’s visible response may include a separate **thinking** area when extended thinking is enabled. The speaker describes this working information as being used to produce an answer and then removed from the visible conversation. It may still incur cost even when it is not retained as ordinary visible message history.

## Compaction and Context Maintenance

### Automatic and Manual Compaction

**Compaction** compresses earlier conversation history into a shorter, information-dense summary. Claude Code can compact context automatically when it reaches its reserved buffer, or the user can request it manually with `/compact`.

In the example, automatic compaction was expected when roughly **33,000 tokens remained**. After compaction, the conversation was represented as a concise summary of prior messages and actions rather than the full history.

Compaction helps preserve important information while reducing the space consumed by older conversation. The speaker also describes **auto-compaction** as ongoing background compression of older messages, leaving a summarized trail behind the current conversation.

> **Key Rule:** Compacting reduces context size; it does not mean every detail of the original conversation will remain available in its original form.

### Practical Ways to Reduce Context Use

1. **Write concise, information-dense requests.** Remove unnecessary filler and repetition.
2. **Preprocess long voice transcripts.** Ask a less expensive model to turn a transcript into a concise request before sending it to the main Claude agent.
3. **Check usage proactively.** Use `/cost` to inspect current usage.
4. **Keep project instructions concise.** Periodically review and compress `CLAUDE.md` content.
5. **Use extended thinking deliberately.** It can involve more reasoning tokens while allowing a more concise final response; consider the cost trade-off.
6. **Review current guidance.** Recommended practices may change over time, so consult up-to-date documentation.

## Monitoring Context in the Terminal

### Status-Line Configuration

A **status line** is a persistent display in the terminal that can show session information, such as context usage, the current model, or the Git branch. The speaker demonstrates configuring one to display a bar representing used tokens.

In the example, the status line showed approximately **13%** context usage. The speaker notes that this feature is available in the terminal workflow rather than the graphical interface.

### Suggested Workflow

1. Open Claude Code in a terminal.
2. Configure the status line using `/statusline`.
3. Choose useful indicators, such as a context-usage bar.
4. Check `/cost` periodically and compact when appropriate.

> **Key Rule:** Use `/cost` for a direct usage check and a status line for ongoing visibility; use `/compact` when older history can be summarized.

## Token and Context Management

### Control Conversation Context

- Use **`/compact`** to summarize the current conversation when it grows large. Add instructions to prioritize information that will matter in later work.
- Use **`/clear`** when switching to an unrelated task. It removes the current conversation context, preventing irrelevant history from carrying over.
- Keep persistent project instructions concise. The transcript suggests keeping `CLAUDE.md` to roughly **200–500 tokens** and asking Claude to return succinct answers unless more detail is requested.

> **Key Rule:** Preserve only the context that helps with the current task. Compact when the work continues; clear when the task changes.

### Reduce Unnecessary Tool and Instruction Overhead

- **MCP servers** can consume substantial context because their tool descriptions are loaded into the session. A server with many tools may use a significant share of the context window before the task begins.
- Claude Code’s **advanced or automatic tool search** can reduce this overhead: when tool descriptions exceed a threshold, it searches for relevant tools and loads them as needed rather than loading every description at once.
- Move task-specific instructions out of `CLAUDE.md` and into **skills**. Skills load on demand, so their instructions do not occupy context unless the relevant task invokes them.
- Use **specific prompts** instead of broad requests. For example, identify the feature and file to fix rather than asking Claude to “improve the codebase.”

> **Key Rule:** Keep always-loaded context small; put specialized procedures in on-demand skills.

### Choose Models and Thinking Effort Deliberately

- Use a **smaller, less expensive model** for straightforward subagent tasks when its capabilities are sufficient. This can reduce the cost of routine work.
- Select the model and configure **extended thinking** according to the task’s difficulty. Thinking effort can be adjusted, increased, or disabled through the model controls.
- The instructor notes that agent teams may use roughly **seven times more tokens** than a standard session, especially when teammates each maintain their own context. Avoid them when minimizing token use is the priority.

### Plan Complex Tasks Before Building

1. **Specify the desired outcome** and the relevant feature, files, or constraints.
2. **Plan complex work before implementation.** A clear plan can reduce repeated tool calls, research, and rework.
3. **Front-load necessary research** during planning, then focus the implementation stage on building the solution.
4. Avoid unnecessary requests to external services or web pages, which can add large amounts of content to the context.

> **Key Rule:** A little more precision and planning upfront can reduce both token use and wasted implementation effort.

## Skills as Reusable Workflows

### What a Skill Is

A **skill** is a reusable, task-specific procedure that Claude can follow. It packages a person’s knowledge of how to complete recurring work—often as a checklist, supporting scripts, inputs, and task instructions.

Skills are most useful for work that is:

- Repeated regularly
- Made up of consistent steps
- Dependent on specialized operational knowledge
- Valuable enough that automating or standardizing it saves time

![Chart at 02:33:44](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0075_02-33-45.jpg)

### Structure of the Lead-Scraping Skill

The demonstrated lead-scraping skill includes:

- **Purpose and trigger:** Find, scrape, or build prospect lists for a specified industry or location.
- **Goal and inputs:** Define the source and information needed for the task.
- **Supporting scripts:** Provide tools the workflow can use.
- **Process checklist:** Specify the order of operations.

The example checklist proceeds through a **test scrape**, **verification**, **full scrape**, **language-model classification**, **Google Sheets upload**, and **email enrichment**.

![Chart at 02:34:57](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0076_02-34-58.jpg)

### Turning Expertise into a Skill

1. Identify a recurring task that currently requires manual work.
2. Break the task into a clear sequence of steps.
3. Document the goal, required inputs, completion criteria, and relevant tools or scripts.
4. Write the instructions in Markdown and provide a clear description of when Claude should use the skill.
5. Invoke the skill with a concrete request, such as finding a specified number of prospects in a defined market.

In the example, the workflow turns lead generation from a manual task that could take an hour or two into a documented process Claude can execute.

> **Key Rule:** A skill is more than a prompt: it is a reusable workflow that captures the steps and know-how needed to complete a recurring task.

## Claude Code Skills as Repeatable Workflows

A **skill** packages instructions, scripts, and reference information so Claude can carry out a recurring task more consistently than when asked to recreate the process from scratch.

The example is a lead-generation skill that finds dentists, evaluates sample results, gathers a larger set of leads, uploads them to Google Sheets, and enriches missing email addresses.

### Demonstrated Lead-Generation Workflow

1. **Run a small test scrape.** The skill first gathers 25 leads to check whether the search criteria produce suitable results.
2. **Evaluate the sample.** Claude reviews the leads and may perform background research to assess whether they match the user’s needs.
3. **Scale the search.** If the sample is acceptable, the skill starts a larger scrape. In the demonstration, four scrapers gathered 250 leads each, for roughly 1,000 leads total.
4. **Process and deliver the results.** The workflow classifies leads, creates or updates a Google Sheet, and enriches missing email information.
5. **Handle errors.** When a file-format issue arose because a filename contained spaces, Claude investigated the problem, consulted API documentation, and used an alternative upload approach.

The presenter reported that the scrape took **87 seconds** and replaced a process that had previously taken at least half an hour. This is a result from the demonstration, not a guaranteed performance level for other workflows.

![Chart at 02:37:22](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0077_02-37-23.jpg)

### Skill Structure

The example skill contains three main components:

| Component | Role |
|---|---|
| `scrape-leads/` | The skill’s main folder |
| `skill.md` | The **orchestrator**: instructions, checklist, decision points, and workflow logic |
| `scripts/` | Reusable programs, including Python scripts, that perform specific tasks |

![Chart at 02:39:09](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0078_02-39-10.jpg)

The speaker compares `skill.md` to a checklist given to a junior employee. It directs Claude through the workflow, while the scripts carry out defined operations. Claude supplies judgment and coordination: it checks outputs, selects the next step, and can respond to unexpected errors.

> **Key Rule:** Use `skill.md` to coordinate the task; use scripts to perform repeatable operations.

### Why Combine Instructions and Scripts?

- **Repeatability:** A recurring operation can be encoded once instead of reconstructed on every run.
- **Efficiency:** Claude can call existing scripts rather than manually performing every subtask.
- **Adaptability:** The workflow can include checks and alternate paths, while Claude handles situations that were not fully anticipated.
- **Learning from failures:** The presenter describes Claude correcting a problem and updating the skill so that future runs can avoid the same issue.

The scripts function like tools available to Claude: they encapsulate operations, while the skill specifies when and how to use them.

![Chart at 02:41:02](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0079_02-41-03.jpg)

### Building and Running a Skill

1. **Define the task and its sequence.** Specify the desired outcome, subtasks, decision points, and expected outputs.
2. **Create the skill instructions.** Write the workflow in `skill.md`, including how to validate results and what to do if a step fails.
3. **Create reusable scripts.** Put repeatable operations in the `scripts/` folder rather than relying on fresh, ad hoc execution each time.
4. **Test with a small sample.** Verify quality and relevance before running the full job.
5. **Run the larger workflow.** Use the sample results to determine whether scaling is appropriate.
6. **Inspect results and revise.** Check outputs, diagnose failures, and improve the instructions or scripts where needed.

### Common Traps and Safeguards

- **Scaling before validating:** A large scrape can amplify poor search criteria. Test and review a small sample first.
- **Assuming scripts never fail:** File formats, APIs, or other dependencies may cause errors. Include result checks and recovery steps.
- **Treating Claude as a rigid program:** The skill can use Claude’s judgment to investigate problems, but the workflow still needs clear instructions and verification.
- **Recreating routine work from scratch:** For repeated tasks, encode stable operations as scripts and coordinate them through the skill.
- **Assuming speed or cost will generalize:** The presenter’s run used a fast mode described as roughly 2.5 times faster at about three times the price. Consider the speed–cost tradeoff for the specific task.

## Other Skill Applications

The speaker also mentions a **literature-research skill** for carrying out review tasks, illustrating that the same structure can support work beyond lead generation. The recurring pattern remains: provide a defined process, use scripts for repeatable steps, and let Claude coordinate and evaluate the work.

## Reusable Skills as Repeatable Workflows

### What a Skill Provides

A **skill** packages instructions, tools, and workflow decisions so an AI assistant can perform a recurring task consistently. Unlike a one-off prompt, a skill can encode preferred data sources, query methods, output formats, and quality checks.

The literature-research skill described in the transcript:

1. Reads project context from `CLAUDE.md`.
2. Queries a specified research database, such as PubMed.
3. Runs a review or analysis script on the retrieved material.
4. Repeats or adjusts failed queries when necessary.
5. Produces a consolidated research result.

| One-off prompt | Reusable skill |
|---|---|
| Specifies a task for the current interaction | Encodes a recurring workflow |
| May rely on generic methods | Can use selected databases, scripts, and tools |
| Requires repeated setup and instruction | Reuses established procedures |
| Often handles one task serially | Can incorporate parallel work where appropriate |

> **Key Rule:** A checklist provides structure, but a useful skill must also allow recovery when individual steps fail.

### Orchestration and Failure Recovery

**Orchestration** is the coordination of a task’s steps, tools, and recovery actions. In the example, the first database query did not work as intended, so the skill tried again rather than treating the initial failure as the end of the task.

Design orchestration to:

- Define the intended sequence of work.
- Specify how errors or incomplete results should be handled.
- Allow reasonable retries or alternative methods.
- Return a consolidated result rather than a log of disconnected operations.

The value of a skill is not merely automation. It is the ability to preserve a workflow that has already been configured and refined.

## Building a Prospect-Website Skill

### Define the Task and Inputs

The example skill generates a customized website mockup for a business prospect. Its intended inputs and output are:

| Component | Specification |
|---|---|
| Task | Create a website mockup tailored to a prospect |
| Prospect data | Google Sheet URL, with an example dataset supplied during setup |
| Design reference | Screenshot of a selected website template |
| Additional design context | Template HTML used to inform the style |
| Images | Publicly available images, with Unsplash suggested |
| Output | Local HTML file |
| Purpose | A personalized mockup that can be presented to the prospect |

A concrete example is valuable because it helps the skill infer the expected shape of future input. The template screenshot communicates visual intent, while the HTML gives additional structural and stylistic information.

### Skill-Creation Workflow

1. **Describe the recurring job.** Explain what the skill should produce and how it will be used.
2. **Supply a design reference.** Capture a template that represents the desired style.
3. **Provide implementation context.** Include relevant HTML or other source material when available.
4. **Define the input format.** Specify how prospect information will be supplied and provide a sample.
5. **Set output requirements.** State where the result should be saved and what type of artifact to create.
6. **Clarify ambiguous choices.** Confirm details such as whether the result is a mockup of the prospect’s site or a page promoting the service provider.
7. **Generate and test the skill.** Run it on sample data, inspect the result, and refine it.

When the task is complex, planning can help surface missing requirements. In the demonstration, the assistant asked where to save the output, how prospect data would be provided, how images should be sourced, and what kind of page to create.

### Iterative Design Validation

The first generated website was considered too generic and insufficiently similar to the reference. The creator then requested closer visual matching and asked the assistant to compare screenshots. A later revision improved the design, but repeated images remained a problem, so the creator requested more varied imagery.

This illustrates a practical refinement loop:

1. Generate an initial result.
2. Compare it with the reference.
3. Identify specific mismatches.
4. Give targeted revision instructions.
5. Recheck the result for remaining issues.

![Chart at 02:48:15](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0080_02-48-16.jpg)

![Chart at 02:48:54](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0081_02-48-55.jpg)

> **Key Rule:** Treat the first generated artifact as a draft. Validate it against explicit criteria instead of assuming that a detailed prompt guarantees a finished result.

## Quality Control and Common Traps

### Common Failure Modes

| Trap | Why it matters | Better practice |
|---|---|---|
| Treating a checklist as infallible | Individual queries or tools may fail | Define recovery behavior and allow retries |
| Providing only a vague style description | The result may drift from the intended design | Supply a visual reference and, when useful, source HTML |
| Skipping a representative input example | The skill may misunderstand future data | Include sample prospect data during setup |
| Accepting the first website draft | The output may not match the template | Compare screenshots and request targeted changes |
| Reusing too few images | Repetition can make a page feel unfinished | Check image variety as part of review |
| Building a one-off prompt instead of a reusable process | The same setup must be repeated for each prospect | Convert recurring instructions into a skill |
| Adding unnecessary setup friction | Extra requirements can obstruct execution | Choose practical data and image workflows for the intended use |

### A Practical Validation Checklist

Before relying on a new skill, confirm that it:

- Uses the intended project context and data sources.
- Handles likely failures rather than stopping immediately.
- Accepts the expected input format.
- Produces the requested output type and location.
- Follows the supplied reference closely enough for the intended use.
- Uses varied, appropriate images.
- Can be run repeatedly without having to re-explain the workflow.

The broader lesson is that reusable skills make a proven process repeatable. They are most useful when the workflow is well specified, supported by examples, and improved through testing.

## Generating Customized Websites at Scale

### Workflow and Example

A website-generation skill can combine **AI flexibility** with **scripted procedures** to produce customized sites from structured lead information. In the demonstration, the same workflow is tested with a second business, Bennington Dental Center, and generates a site with customized content and images.

![Chart at 02:49:29](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0082_02-49-30.jpg)

The example illustrates a potential lead-generation service:

1. Collect business information, potentially using a scraper.
2. Pass each lead’s details to a website-generation skill.
3. Generate a customized website.
4. Combine the output with automated outreach or campaign skills.

The demonstrated site took about 30 seconds to generate. The speaker notes that parallel execution could increase throughput—for example, running 10 generations simultaneously.

> **Key Rule:** Treat throughput estimates as capacity assumptions, not guarantees. Actual generation speed depends on model latency, infrastructure, quality checks, and any external services used.

### Estimating Batch Time

If 10 sites are generated in parallel every 30 seconds, a batch of 10,000 sites contains 1,000 batches:

- 1,000 batches × 30 seconds = **30,000 seconds**
- 30,000 seconds ÷ 60 = **500 minutes**, or approximately **8 hours 20 minutes**

This estimate assumes the full batch of 10 can run concurrently and that each batch consistently takes 30 seconds.

### Common Traps

- **Misreading per-site time:** A 30-second batch of 10 does not necessarily mean each site independently takes three seconds. That is an average throughput calculation under parallel execution.
- **Image mismatch:** Without a suitable image source or API key, generated sites may use generic or irrelevant imagery.
- **Unverified scale claims:** High-volume generation still requires testing output quality, handling errors, and reviewing business-specific details.
- **Outreach risk:** Automated personalization should be checked for accuracy before sending to prospective customers.

## Model Context Protocol (MCP)

### What MCP Provides

**Model Context Protocol (MCP)** is a way to give an AI agent access to software tools or services through integrations built by developers. A useful mental model is that MCP servers expose tools the agent can call, while the underlying integration is maintained by someone else.

Examples include tools for:

- Controlling or inspecting a browser
- Searching or interacting with websites
- Connecting to external services that require credentials

MCP tools complement skills: skills define reusable workflows, while MCP servers provide access to external capabilities.

### Finding MCP Servers

MCP server directories and marketplaces can help locate integrations. However, these listings include third-party software and should not be treated as a guarantee of safety or quality.

![Chart at 02:51:55](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0083_02-51-56.jpg)

> **Key Rule:** Review an MCP server’s source, permissions, and maintainer before connecting it to sensitive accounts or data.

## Using the Chrome DevTools MCP

### Capabilities

The **Chrome DevTools MCP** lets a coding agent control and inspect a live Chrome browser. In the demonstration, the agent can:

- Read and summarize a webpage
- Take screenshots and describe page layout
- Navigate to websites
- Search for products and summarize options
- Interact with page elements, such as opening a GitHub link

![Chart at 02:52:33](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0084_02-52-34.jpg)

The speaker prefers this approach to some built-in browser tools for speed and procedural control. Performance will vary by task and setup.

### Installation and Execution

A typical setup process is:

1. Find the MCP server’s setup instructions.
2. Copy its configuration—often a JSON snippet—into the agent’s setup flow.
3. Choose the intended scope, such as the **local workspace**.
4. Install and run the server.
5. Authenticate if the integration requires an API key, token, or browser authorization.
6. Test it with a low-risk task before using it in a larger workflow.

### Browser Tasks Demonstrated

The agent is asked to open a website, take a screenshot, and describe its visual structure. It then searches Amazon.ca for affordable studio light boxes and summarizes possible products.

![Chart at 02:55:00](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0085_02-55-01.jpg)

The interface displays tool calls, including the MCP server and the specific tool invoked. This makes it easier to see when the agent is interacting with an external system.

### Common Traps

- **Third-party trust:** An MCP server may have access to websites, accounts, or data. Review its permissions and provenance.
- **Credential handling:** Some integrations require API credentials. Store and provide them securely; do not expose secrets in prompts, logs, or shared configuration.
- **Unreviewed actions:** Browser tools can click, navigate, and potentially submit information. Confirm consequential actions before allowing automation.
- **Tool output is not verification:** Screenshots and summaries can be incomplete or mistaken. Check important details directly on the source site.
- **Local versus broader configuration:** Select the intended installation scope deliberately; workspace-level setup limits where the integration is available.

## MCP Setup and ClickUp Integration

### Connecting an MCP Server

An **MCP server** connects Claude to an external application and exposes that application’s tools.

1. Provide the MCP configuration details. Claude checks for an existing configuration and creates one if needed.
2. Obtain the required API token from the service and complete the connection setup.
3. Select the workspace to connect when the service has multiple workspaces.
4. Reopen the Claude session after installing a new MCP server so the new tools become available.
5. Ask Claude to perform a small test action, then verify the result in the external application.

> **Key Rule:** Verify important changes in the connected application rather than relying solely on Claude’s confirmation.

### ClickUp Example

The demonstration connects a ClickUp MCP, asks Claude to create a content-idea task in the YouTube queue, and then changes the task’s status from **Archived** to **Record**.

![Chart at 02:57:59](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0086_02-58-00.jpg)

This illustrates that an MCP can do more than retrieve information: it can also create and update records in a connected service.

## MCP Context Costs

### Why Tool Definitions Matter

MCP tools consume **context-window capacity** even before a user sends a prompt. Their tool descriptions and schemas are loaded so Claude can decide which tools to use.

In the example, ClickUp tool definitions included:

- Search: about **1,600 tokens**
- Workspace hierarchy: about **419 tokens**
- Another tool: about **1,100 tokens**
- All MCP tooling combined: nearly **20,000 tokens**

With system tools, system instructions, memory files, and skills included, the initial context was estimated at roughly **45,000 tokens**—before the user’s message. In a 200,000-token context window, that is about **23%** of the total capacity.

> **Key Rule:** Evaluate an MCP not only by what it can do, but also by the context it consumes whenever it is available.

### MCPs Versus Skills

A **skill** is a reusable instruction or workflow that Claude can load when needed. Its compact metadata can be available in context without loading the entire skill.

| Feature | MCP | Skill |
|---|---|---|
| Primary role | Connects Claude to an external service and its tools | Packages a reusable workflow or procedure |
| Initial context cost | Can be high because tool definitions are loaded | Often low when only its front matter is loaded |
| Setup | Often quick: configure, authenticate, connect | May take longer to build |
| Best use | Rapid integration and testing; frequently used specialized integrations | Repeatable tasks where a lightweight, on-demand workflow is preferable |

A skill’s **front matter** typically contains its name, description, and allowed tools. Claude can use this summary to decide whether the skill is relevant; the full skill is loaded only when needed.

![Chart at 03:01:02](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0087_03-01-03.jpg)

This deferred loading helps preserve context for the user’s actual request and can reduce costs. The speaker notes Chrome DevTools MCP as an exception they use frequently.

## Practical MCP-to-Skill Workflow

### Use an MCP to Test Feasibility, Then Optimize

The recommended approach is to use an MCP as a fast prototype, then convert a successful workflow into a more efficient skill when appropriate.

1. Choose a task that requires an external service.
2. Connect the service’s MCP and test whether it can perform the desired action.
3. If the test succeeds, identify the underlying API endpoints and operations.
4. Build a script or other reusable implementation around those operations.
5. Package the repeatable process as a skill, so the workflow can be invoked without keeping a large set of MCP tool definitions in context.

> **Key Rule:** An MCP can be a convenient way to discover what is possible; it does not have to be the permanent implementation.

### Common Trade-Offs

- **Convenience versus efficiency:** MCP setup can be fast, while building a skill may require more initial work.
- **Broad capability versus context overhead:** A large collection of MCP tools may consume substantial context even when most tools are not needed.
- **Prototype versus production workflow:** Confirm that the MCP can complete the task before investing time in a custom skill.

## Example Task: Organizing a Personal Mailbox

### Concept

The proposed email workflow is to review a batch of messages and apply a consistent labeling scheme. The goal is to make an email manager’s work easier and create useful organization for later email-management tasks.

### Workflow

1. Ask Claude to suggest high-value labels for a personal mailbox.
2. Choose a labeling approach; the demonstration favors **action-based labels**.
3. Connect a Gmail MCP and test whether it can access and organize the mailbox.
4. If the test works, consider implementing the repeatable process as a skill rather than retaining a token-heavy MCP setup.

![Chart at 03:02:49](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0088_03-02-50.jpg)

At the end of the segment, the Gmail MCP is being researched and evaluated; the transcript does not show the email-labeling operation being completed.

## Credential and Verification Practices

- Treat API tokens as sensitive credentials and use the service’s intended authentication flow.
- Confirm that Claude is connected to the correct workspace or mailbox before requesting changes.
- Check the external service to verify created or updated records.
- Reopen the session after installing a new MCP server if its tools do not appear.

## Gmail Labeling: From MCP Workflow to a Reusable Skill

### Initial labeling with Gmail MCP

The instructor first connected Claude Code to Gmail through an **MCP server** and asked it to classify inbox messages. The initial run handled a small batch, then was expanded to **100 emails**.

The messages were organized into labels such as:

- **Action required** — messages needing a response or other follow-up.
- **Reference** — information worth keeping but not requiring immediate action.
- **Waiting on** — messages where the next step depends on someone else.

![Chart at 03:05:13](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0089_03-05-14.jpg)

### Turning the workflow into a skill

After confirming that the MCP-based workflow worked, the instructor asked Claude Code to create a reusable skill named `gmail_label`. The goal was to have the skill call the **Gmail API directly**, rather than relying on MCP tools for each operation.

The skill was also asked to follow existing skill-formatting examples. The setup included an authentication flow and permission to access Gmail; the instructor noted that the resulting authorization also included Sheets and Drive access.

> **Key Rule:** A skill can package a repeatable task into a compact workflow. Direct API calls may be more efficient than repeatedly invoking MCP tools, but the skill still needs appropriate credentials and permissions.

### Comparing the two approaches

| Dimension | Gmail MCP workflow | Gmail labeling skill |
|---|---|---|
| Method | Uses Gmail MCP server tools | Calls the Gmail API directly |
| Setup | Connect MCP and authorize access | Create the skill and complete authentication |
| Reported performance | Slower in this demonstration | Faster in this demonstration |
| Best fit | Exploring or performing tasks through available tools | Repeating a stable workflow efficiently |

The instructor reported that the skill fetched 100 emails in about **one second** and completed fetching, classification, and labeling in **36 seconds**—approximately **0.36 seconds per email**. The instructor estimated this was several times faster than the MCP-based run. These figures describe the demonstration, not a guaranteed performance benchmark.

![Chart at 03:07:05](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0090_03-07-06.jpg)

### Practical workflow

1. **Test the task on a small batch** to confirm that the classification scheme makes sense.
2. **Inspect the resulting labels** in Gmail and correct the scheme if needed.
3. **Package the repeated process as a skill** once the workflow is reliable.
4. **Authorize only the required access** and confirm which services the authentication flow enables.
5. **Run a larger batch and measure performance** before scaling to thousands of messages.
6. **Review results before adding further automation**, such as generating replies or processing messages in parallel.

### Common risks and limitations

- **Overbroad permissions:** The demonstrated authorization included Gmail, Sheets, and Drive access. Verify that the granted scope is appropriate for the task.
- **Incorrect classification:** Automated labels can misclassify important or ambiguous messages. Review results before relying on them for consequential actions.
- **Premature scaling:** A successful small test does not guarantee the same quality across thousands of emails.
- **Unverified speed comparisons:** The reported timing depends on the demonstration’s setup, account, network, and implementation.

## Claude Code Plugins

### What plugins provide

**Plugins** extend Claude Code with additional capabilities or workflows. The instructor noted that plugins are optional: vanilla Claude Code can work effectively without extensions.

The instructor accessed plugins through the customization and plugin-management interface. One installed plugin, described as `cloud-mem` in the transcript, records messages from Claude instances in a memory file that Claude can search later.

![Chart at 03:08:17](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0091_03-08-18.jpg)

### Examples discussed

| Plugin or category | Purpose described in the course | Instructor’s assessment |
|---|---|---|
| Memory plugin | Stores messages for later search | Potentially useful for recalling prior conversations |
| Front-end design | Aims to improve front-end design output | Results were viewed as mixed; the instructor preferred using external design references and screenshots |
| Context7 | Retrieves and condenses API documentation for use in Claude Code | Useful when working across multiple APIs or tools |

**Context7** was presented as a way to make external API documentation easier to use without manually navigating each source. It can provide documentation in a more compact, token-efficient form.

![Chart at 03:09:28](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0092_03-09-29.jpg)

### Official directory and community marketplaces

The course distinguishes between:

- The **official Claude Code plugin directory**, which lists supported plugins.
- **Open marketplaces**, where other contributors have assembled additional plugins.

Examples in the official directory included Agent SDK development, code review, and a C# language-server example. The instructor emphasized that these extensions are available options rather than prerequisites.

![Chart at 03:10:03](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0093_03-10-04.jpg)

> **Key Rule:** Install a plugin when it solves a concrete workflow problem. Do not assume that more extensions automatically produce better results; evaluate output quality and added complexity against the benefit.

## Subagents: Purpose and Trade-Offs

### What a subagent does

A **subagent** is a separate agent tasked with a bounded piece of work. A parent agent can delegate multiple tasks, let them run concurrently, and then combine their results.

Subagents are most useful when work can be **split into independent chunks**. They can reduce elapsed time, but they are not a general-purpose upgrade to the parent agent.

> **Key Rule:** Use subagents to parallelize well-defined work—not simply to create more agents.

### Benefits and limitations

| Benefit | Limitation |
|---|---|
| Independent tasks can run at the same time. | Subagents consume additional tokens and may increase cost. |
| Parallel work can reduce wall-clock time at scale. | A subagent may be less capable than the parent agent. |
| The parent can synthesize results from multiple agents. | Large or verbose outputs can overwhelm the parent’s context. |
| Delegation can make research and processing more efficient. | Parallelism does not guarantee a proportionate speed-up. |

The instructor notes that, at the time of recording, **agent teams** could use roughly seven times the tokens of a single thread. This is presented as a cost consideration, not as a universal figure for every subagent workflow.

## Choosing Between Skills and Subagents

### Use skills for reusable procedures

A **skill** packages a repeatable workflow, such as fetching, classifying, and labeling email. It provides a procedure the agent can follow.

### Use subagents for parallelizable work

A subagent is appropriate when the workflow can be divided into independent tasks—for example, classifying separate chunks of emails at the same time.

The instructor’s recommended pattern is to combine the two:

1. Use a skill to define the repeatable process.
2. Use subagents to apply that process to separate chunks in parallel.
3. Use the parent agent to merge results and handle the overall outcome.

> **Key Rule:** Skills define *how* to perform a recurring workflow; subagents help perform independent portions of that workflow concurrently.

## Example: Parallel Gmail Classification

### Concept

The existing Gmail-label workflow processed emails sequentially. The proposed change was to divide the workload into chunks and assign each chunk to a separate classifier subagent.

The parent agent would then collect and consolidate the results.

### Identification Criteria

A task is a good candidate for this approach when:

- It consists of many similar items.
- Each item or chunk can be processed independently.
- The results can be merged using a clear method.
- The parent agent can make the final decision or apply the consolidated results.

Email classification fits these criteria because different email batches can be classified separately before labels are applied.

### Execution

1. **Define the task and desired outcome.** Specify the workload, parallelism, and how performance should be measured.
2. **Have Claude Code research the subagent specification.** The example asks it to use the supported subagent format rather than improvising a structure.
3. **Create the subagent configuration.** In the demonstration, Claude Code created a subagent directory under the `.claude` folder.
4. **Start a fresh Claude Code instance if needed.** The demonstrated subagent configuration was generated in one instance and called from another.
5. **Divide the workload into chunks.** For the 1,000-email test, the work was divided into 10 chunks of 100.
6. **Run classifiers concurrently.** Each subagent processes its assigned chunk.
7. **Have the parent collect and merge results.** Keep the subagents’ returned data as compact as possible.
8. **Measure elapsed time and verify completion.** Compare runtime and output quality against the sequential workflow.

**Execution controls—not financial trade levels:**

- **Entry trigger:** Begin parallel processing once the workload is divided into independent chunks and the subagent instructions are ready.
- **Stop/rollback:** If outputs overflow the parent context or results are unreliable, stop the run, reduce returned output, and rerun or process results in smaller batches.
- **Target:** Complete the workload faster while preserving accurate classification and labeling.

![Chart at 03:13:05](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0094_03-13-06.jpg)

### Results and interpretation

- In the first test, 100 emails took about **36 seconds** in the prior workflow. The parallel version saved only about **six seconds**.
- The instructor then scaled the test to 1,000 emails, divided across 10 subagents.
- The first attempt ran into a context-length problem because each subagent returned lengthy text containing the emails.
- After changing the workflow so subagents did not need to return the full email text, a subsequent run labeled **987 of 989 emails**. The instructor estimated that the overall task took around a minute, but did not time it precisely.

The example illustrates that parallelism’s value can become more apparent at larger workloads, but the results are not a controlled benchmark: the 1,000-email run was not precisely timed, and its output did not cover every email.

![Chart at 03:14:17](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0095_03-14-18.jpg)

## Common Traps and How to Avoid Them

### 1. Returning too much information

**Problem:** Subagents returned large strings, including email text, which caused the parent prompt to exceed its context capacity.

**Remedy:** Return only what the parent needs to merge or act on—for example, compact classifications or structured results rather than full source content.

### 2. Expecting linear speed improvements

**Problem:** Parallelizing a small batch may deliver only a modest time saving. Coordination and merging still take time.

**Remedy:** Test with the actual workload size and measure elapsed time. Treat the 100-email and 1,000-email demonstrations as examples, not guaranteed performance benchmarks.

### 3. Delegating without a useful split

**Problem:** Creating many subagents for work that is not meaningfully independent adds complexity and token usage without ensuring faster completion.

**Remedy:** Split only work that can proceed independently and has a clear merge strategy.

### 4. Treating subagents as more capable than the parent

**Problem:** Subagents may be less capable than the parent agent. Delegating every decision can weaken the overall process.

**Remedy:** Reserve the parent for coordinating tasks, reviewing outputs, resolving inconsistencies, and synthesizing the final result.

> **Key Rule:** Delegate execution; keep coordination and synthesis with the parent.

## Practical Checklist

Before using subagents, confirm that:

1. The task can be divided into independent chunks.
2. Each subagent has a clear, bounded instruction.
3. The parent has a defined way to combine the results.
4. Subagent outputs are limited to necessary information.
5. The expected time savings justify the additional token cost.
6. The final result will be checked for completeness and accuracy.

## Designing Reliable Subagents

### Keep Task Definitions Narrow

Subagents are most reliable when assigned **simple, clearly bounded tasks**. Avoid asking one subagent to classify information, merge results, apply labels, and perform other downstream work all at once.

- Narrow tasks make outputs easier for the parent agent to inspect and combine.
- Parallel subagents can save time, but each additional task introduces another opportunity for failure.
- Subagent context is **self-contained and temporary**. If a task fails or returns unusable output, rerunning it may waste time and usage.

> **Key Rule:** Give each subagent one well-defined responsibility, and specify the output the parent agent needs.

### Account for Compounding Failure Risk

If each subagent has a success probability of \(p\), and their outcomes are independent, the probability that all \(n\) succeed is:

\[
P(\text{all succeed}) = p^n
\]

At a 95% success rate per subagent:

| Number of subagents | Probability all succeed |
|---:|---:|
| 3 | \(0.95^3 \approx 85.7\%\) |
| 10 | \(0.95^{10} \approx 59.9\%\) |
| 50 | \(0.95^{50} \approx 7.7\%\) |

These figures illustrate why adding many agents can reduce the likelihood of receiving a complete, usable result. The calculation assumes independent, equally reliable tasks; actual failures may be correlated.

### Balance Reliability, Cost, and Completeness

The instructor notes that a large multi-agent run had already incurred substantial additional usage. Cost is only one consideration:

- **Reliability:** More outputs must be correct and compatible.
- **Completeness:** The parent agent needs to collect and use every required result.
- **Rework:** A malformed or missing output can force the workflow to be repeated.
- **Usage:** More agents and retries can increase consumption.

## Three Useful Subagent Roles

The demonstrated setup adds three agents alongside an existing email-classification agent:

| Subagent | Primary responsibility |
|---|---|
| **Code reviewer** | Inspect code for defects, quality issues, and improvement opportunities. |
| **QA** | Generate and run tests, report results, and identify failures. |
| **Researcher** | Investigate a question using a specified research approach and preferred sources. |

After creating or changing agents, start a **new Claude Code instance** so the agents are available in its task definitions.

### Code Reviewer

A code reviewer provides an independent assessment of the implementation. In the Gmail-label example, it identified an opportunity to improve batch-fetching efficiency by using a larger supported batch size, as well as readability and commenting improvements.

### QA

The QA agent generates and runs tests, then reports results to the parent agent. In the example, most tests passed, while one test exposed an exception-related issue. The parent agent used the findings to make a correction.

### Researcher

A custom researcher can follow the developer’s preferred research process rather than relying on a generic search. It can be directed to:

- Prefer particular sources.
- Trust or prioritize selected websites.
- Consult official API documentation directly.
- Run multiple searches or requests in parallel.

The course notes that a general research subagent may already be available; customization is useful when its sources or method should match a specific workflow.

## A Repeatable Software Development Workflow

The proposed development process has four stages:

1. **Edit:** The parent agent writes or modifies the code.
2. **Review:** A code-review subagent inspects the changes.
3. **Fix and QA:** The parent agent addresses blocking findings; a QA subagent generates and runs tests. The parent agent resolves test failures.
4. **Ship:** Deliver the changes after review and testing.

> **Key Rule:** Use subagents to produce review and test evidence; keep the parent agent responsible for integrating that evidence and making the final changes.

### Example: Gmail-Label Skill

The instructor applies the workflow to a skill that classifies inbox messages and labels emails:

1. Read the skill and its scripts to understand the existing implementation.
2. Run the code reviewer on the scripts.
3. Run QA to generate and execute tests.
4. Run review and QA tasks in parallel where practical.
5. Feed both sets of findings back to the parent agent.
6. Have the parent agent improve the code and address test failures.

The review found that the code was generally correct and readable, while suggesting a more efficient batch-fetching approach. QA passed most tests but identified one exception-related failure, which the parent agent then addressed.

## When to Use This Workflow

### Higher-Value Situations

Multi-agent review and QA are especially useful when software needs to be:

- Secure and verifiable.
- Reviewed by both automated tools and people.
- Tested against a broad range of edge cases.
- Maintained in a large or high-stakes codebase.

### Lower-Value Situations

For personal internal tools or one-off projects, the full process may be unnecessary. The appropriate level of review depends on the consequences of a defect, the complexity of the software, and the resources available.

> **Key Rule:** Scale the amount of review and testing to the risk and importance of the software.

## Using a Research Subagent

The instructor demonstrates asking the researcher to find the best available MCP server for PandaDoc. The agent performs multiple searches and HTTP requests in parallel, then returns results.

A tailored research agent is useful when “best” needs a defined meaning—for example, prioritizing official documentation, trusted sources, or specific technical criteria—rather than simply returning general search results.

## Parallel Workflows in Claude Code

### Why Parallelize?

**Parallelization** means running independent tasks at the same time instead of completing them one after another.

If three independent searches each take one minute:

- **Serial execution:** Search 1 → Search 2 → Search 3 takes about three minutes.
- **Parallel execution:** All three searches start together and finish in about one minute, assuming similar runtimes and no major overhead.

![Chart at 03:24:35](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0096_03-24-36.jpg)

The benefit is greatest when tasks are genuinely independent. Parallel execution does not automatically make a workflow faster if tasks depend on one another, take significant time to coordinate, or require extensive result integration.

> **Key Rule:** Parallelize independent work; keep dependent steps in sequence.

### Choosing a Model for a Task

Model choice should reflect the task’s value and reasoning demands:

- Use a **less expensive model**, such as Sonnet in the example discussed, for high-volume or lower-ROI work such as reading large datasets and extracting information.
- Reserve more capable or costly models for tasks where stronger reasoning is likely to justify the added expense.

This is a practical cost-efficiency guideline, not a claim that one model is best for every task.

## Sub-Agents

### What They Are and When to Use Them

A **sub-agent** is a separate agent that a parent agent can call to complete a task. Its work runs in its own context, and its results return to the agent that invoked it.

Sub-agents are useful when a workflow can be divided into independent tasks—for example, having several agents perform separate classifications or investigations simultaneously. They can also serve as focused reviewers, such as:

- A **code reviewer** that evaluates the code without inheriting the parent agent’s assumptions.
- A **QA agent** that focuses on the implementation itself rather than the broader conversation.

Separate context can reduce inherited bias and allow a reviewer to assess the work from a fresh perspective.

### Practical Guidelines

1. Divide the work into tasks that can proceed independently.
2. Use sub-agents when the expected time saved or review value exceeds the overhead of starting and coordinating them.
3. Combine sub-agent results in the parent agent, which retains responsibility for the overall task.
4. Consider using sub-agents alongside **skills** to accelerate repeatable workflows.

> **Key Rule:** Do not use a sub-agent merely because the option exists. For a simple request, setup and coordination may take as long as doing the work directly.

## Agent Teams

### How Agent Teams Differ from Sub-Agents

**Agent teams** extend parallelization by adding a management layer. A team lead delegates work to agents, who may in turn divide their assignments into sub-tasks. The team lead then combines the results.

![Chart at 03:28:49](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0097_03-28-50.jpg)

This resembles a management hierarchy:

1. The **team lead** breaks down the overall task and assigns work.
2. **Team members** carry out their assignments.
3. Members can divide work further where appropriate.
4. The team lead synthesizes the results for the main workflow.
5. The user can monitor progress and redirect the team when needed.

### Sub-Agents vs. Agent Teams

| Feature | Sub-agents | Agent teams |
|---|---|---|
| Structure | A parent agent calls one or more child agents | A team lead coordinates a group of independent agents |
| Context | Each sub-agent has its own context; results return to the caller | Each teammate has its own context and operates independently |
| Communication | Results flow back to the calling agent | Teammates can communicate directly as well as report to the team lead |
| Best suited to | Bounded tasks delegated from one agent | Larger tasks that benefit from layered delegation or coordination |
| Main consideration | The parent agent integrates returned results | Coordination and cross-agent communication can consume additional tokens |

### Team Communication and Synthesis

Agent-team members can exchange information directly, potentially sharing useful findings or time-saving insights. This can improve the final result when one member’s discovery helps another member’s work.

However, cross-agent communication also uses more tokens. The team lead remains important because it is responsible for combining separate contributions into a coherent outcome.

![Chart at 03:30:38](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0098_03-30-39.jpg)

The team’s shared scratchpad functions like a message board where members can post what they are working on and ask questions. This supports coordination, but does not eliminate the need for synthesis.

> **Key Rule:** Use the team lead for coordination and integration; treat direct teammate communication as a possible aid, not a replacement for synthesis.

## Choosing Between Direct Work, Sub-Agents, and Teams

### Decision Guide

1. **Do the tasks depend on one another?**  
   If yes, preserve the necessary sequence rather than forcing parallel execution.

2. **Can the work be split into a few bounded, independent tasks?**  
   Consider sub-agents.

3. **Does the task need multiple levels of delegation or ongoing coordination between workers?**  
   Consider an agent team.

4. **Is the task simple or quick?**  
   Let the parent agent handle it directly; delegation overhead may outweigh the benefit.

5. **Will broader task context bias an evaluation?**  
   Consider a focused reviewer or QA agent with separate context.

## Common Pitfalls

- **Overusing agents:** More agents do not guarantee faster completion or better output.
- **Ignoring overhead:** Startup, coordination, and integration take time.
- **Parallelizing dependent tasks:** A task cannot benefit from running concurrently if it must wait for another task’s output.
- **Underestimating token costs:** Agent teams can use more tokens, especially when members communicate with one another.
- **Skipping synthesis:** Parallel results still need to be reconciled into one useful answer.
- **Choosing a model without regard to task value:** Match model cost and capability to the importance and reasoning demands of the work.

## Agent Teams: Purpose and Operating Model

### Agent Teams vs. Sub-Agents

Both approaches distribute work, but they differ in how agents coordinate and how much they cost.

| Dimension | Sub-agents | Agent teams |
|---|---|---|
| Best suited to | Focused tasks where one result is needed | Complex tasks that benefit from discussion or collaboration |
| Coordination | A main agent manages the work | Agents share a task list and coordinate with one another |
| Communication | Primarily through the parent agent | Agents can communicate with the parent and with other teammates |
| Cost | Relatively low | Much higher: each teammate is a separate Claude Code instance with its own context window |

The distinction between a “focused” task and a “complex” task is a guideline, not a precise rule. Choose the arrangement based on whether independent work is sufficient or whether agents need to coordinate and exchange ideas.

> **Key Rule:** Use sub-agents when the main need is parallel execution; use agent teams when collaboration among agents is part of the work.

### Shared Work and Direct Communication

Agent teams use a shared task list, similar in concept to a project-management board. The parent agent can assign or oversee work, while teammates can also coordinate with one another.

This enables a user to:

- Monitor individual agents’ progress.
- Switch to a teammate’s context and give it new instructions.
- Let agents work independently on separate parts of a larger task.

## Cost and Resource Management

### Why Agent Teams Cost More

Each teammate runs as a separate Claude Code instance and maintains its own context window. As a result:

- Token use generally increases with team size.
- Coordination and communication add overhead beyond each agent’s individual work.
- A large team can consume resources quickly; ten active agents may use roughly ten times the context of one agent, or more.

### Cost-Control Practices

1. **Keep teams small.** Add teammates only when parallel work or collaboration justifies the cost.
2. **Use focused spawn prompts.** Give each teammate a clear assignment; instructions included at startup also add to its context.
3. **Choose an appropriate model.** The course recommends Sonnet for teammates as a cost-conscious option.
4. **Set usage limits.** Limits help prevent unexpectedly high consumption.
5. **Shut down teams when finished.** Clean up or stop teammates once their work is complete.

Teammates automatically load their own project instructions, MCP servers, and skills. However, the text in each spawn prompt is added to that teammate’s initial context.

> **Key Rule:** Treat every teammate as a separate context and cost center.

## Enabling Agent Teams

### Experimental Availability

At the time of the demonstration, agent teams were an experimental feature and were disabled by default. Availability and configuration may change across Claude Code versions.

The demonstrated approach is to enable the feature through the relevant `settings.json` configuration using the `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` environment setting with a value of `1`.

![Chart at 03:34:51](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0099_03-34-52.jpg)

The instructor uses Claude Code to add and configure the setting, then confirms that the setting has been applied. The demonstration describes it as enabled in the global workspace.

![Chart at 03:35:28](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0100_03-35-29.jpg)

> **Key Rule:** Check the current Claude Code documentation before applying experimental settings; configuration details may change.

## Example: Generating Multiple Website Designs

### Goal and Team Structure

The demonstration asks a team to create three fundamentally different personal-website designs, then open them for comparison and feedback. The parent agent first researches the subject, then starts three teammates with distinct design directions:

1. **Design Minimalist**
2. **Design Dark**
3. **Design Warm**

Each teammate works on its own version in parallel. This is a useful pattern when the goal is to compare alternatives rather than combine all work into one output.

![Chart at 03:36:42](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0101_03-36-43.jpg)

### Monitoring and Switching Between Agents

In the terminal demonstration, the user can move between agent contexts using the up and down arrow keys, then select a teammate to inspect its work or provide instructions. The parent agent’s context shows which teammates have finished and which are still working.

![Chart at 03:37:19](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0102_03-37-20.jpg)

### Practical Workflow

1. **Define the outcome.** State what the team should produce and how the results will be evaluated.
2. **Divide work into distinct assignments.** Give each teammate a clear, independent direction.
3. **Let the parent agent coordinate.** It can perform preliminary research, create tasks, and track completion.
4. **Inspect work as it progresses.** Switch into individual teammates’ contexts when needed.
5. **Compare results and provide feedback.** Use the outputs to select or refine an approach.
6. **End the team when done.** Avoid leaving unnecessary agents active.

### Common Traps

- **Spawning too many teammates:** increases token use and coordination overhead.
- **Using vague assignments:** makes parallel results less distinct or useful.
- **Treating agent teams as always superior:** for a task with one clear deliverable, sub-agents may be simpler and cheaper.
- **Leaving teams running:** consumes resources after the work is complete.
- **Assuming the interface is fixed:** the recording describes both in-process and split-pane modes, but availability and behavior may vary by version. The instructor prefers in-process mode because split panes can consume substantial compute while rendering multiple views.

## Parallel Agents for Design Work

### How Agent Teams Differ from Sub-Agents

An **agent team** can give each worker its own full Claude Code instance, rather than limiting each worker to only the context explicitly passed down by a parent agent. Shared project guidance—such as a `CLAUDE.md` file containing brand or style rules—can help keep the workers aligned.

This makes agent teams useful for tasks that benefit from independent exploration, such as researching design conventions or producing alternative website concepts.

> **Key Rule:** Give parallel agents a clear shared brief, and provide project-wide guidance in `CLAUDE.md` when all workers need the same standards.

### Review and Shut Down Agents

After the first group of agents produced website concepts, the instructor compared their results and selected the preferred direction: a warm, narrative-led design. The agents were then shut down.

Leaving agents running after their work is complete can continue consuming compute and tokens without adding value.

> **Key Rule:** Check that finished agents have stopped; background work can incur ongoing resource costs.

![Chart at 03:38:31](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0103_03-38-32.jpg)

## Research-Driven Design Iteration

### Workflow

The selected design became the basis for a second round of work:

1. **Choose a promising starting concept.**
2. **Delegate research in parallel** across distinct areas:
   - Effective web and visual design principles
   - Conversion-focused copywriting
   - Examples from high-quality creator websites
3. **Wait for research to finish** and review the agents’ findings.
4. **Use the research to generate design variants**, each exploring a different style or conversion approach.
5. **Compare the variants** and identify what to refine next.

The research agents examined topics such as headline formulas, scannable web copy, and successful creator-site patterns. Their findings were compiled into research documents for the team lead to use in the next design round.

![Chart at 03:40:20](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0104_03-40-21.jpg)

### Monitor Costs and Completion

Each agent had its own token usage and status. The demonstrated workflow used cheaper models for research, reserving the more expensive model for the team lead’s work. Completed research was then brought back into the lead agent’s context, increasing its token usage as the findings were incorporated.

Monitoring also helps identify agents that are idle or taking too long. If a task has no clear end point, the team lead may need to stop or narrow it rather than allow it to consume resources indefinitely.

> **Key Rule:** Delegate research to appropriately priced models, monitor agent status and usage, and set boundaries for work that may not have a clear definition of “done.”

## Turning Research into Design Variants

### Using Principles and References

The research summaries included practical design concepts such as **Z-pattern** and **F-pattern** layouts, along with recommendations for navigation, calls to action, and color use. The agents also drew on recognizable website styles and creator-brand approaches, combining those references with different copy directions.

The purpose was not to copy a single source, but to use established patterns as inputs for new combinations.

### Creativity Through Combination

A useful way to think about AI-assisted creative work is as **structured recombination**: agents draw on existing design principles, examples, and copywriting approaches, then assemble them into variants that may not have appeared in that exact combination before.

This makes research valuable when it broadens the set of design ingredients available to the generation stage.

> **Key Rule:** Treat references as ingredients for exploration, then judge the resulting work on its own clarity, originality, and effectiveness.

## Reviewing and Refining the Generated Sites

### What to Evaluate

The next set of designs included a clear value proposition and a step-by-step path for visitors. These are useful review criteria:

- **Value proposition:** Is the intended audience clear, and is the promised outcome specific?
- **User journey:** Are the next steps understandable and logically ordered?
- **Visual hierarchy:** Can visitors quickly identify the main message and call to action?
- **Functional details:** Do buttons, links, and navigation behave as intended?
- **Brand fit:** Does the design match the selected tone and reference direction?

The generated sites showed how quickly parallel iteration can produce several distinct directions, but the results still required review.

### Common Traps

- **Assuming a polished appearance means the site works:** A page can look convincing while containing a broken or incorrect button.
- **Expecting research alone to guarantee quality:** Research informs the design; it does not eliminate the need to inspect the result.
- **Failing to provide the necessary tools:** If an agent cannot capture or inspect screenshots, it may miss visual issues that would otherwise be straightforward to catch.
- **Leaving agents running unnecessarily:** Idle work can continue to consume resources.

When a visual problem is found, update the project instructions or tool permissions and request a focused correction. In the demonstration, the instructor identified a button issue and noted that enabling screenshot-based inspection could help catch or resolve it.

![Chart at 03:44:29](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0105_03-44-30.jpg)

> **Key Rule:** Use agents to accelerate research and variation—not to replace final visual, functional, and factual review.

## Iterative Website Design with Agent Teams

### Explore Multiple Directions Before Committing

**Agent teams** can generate and compare several design alternatives in parallel. Rather than selecting the first acceptable website, the demonstrated process uses successive rounds of variation:

1. Generate several initial concepts.
2. Review the results and reject weaker options.
3. Choose a promising direction.
4. Ask agents to create further variations based on that direction.
5. Compare the new results and repeat as needed.

This approach searches a broader range of possible designs than a single build-and-revise cycle. It is useful when the goal is to discover a strong direction—not merely implement a design that has already been specified.

![Chart at 03:46:19](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0106_03-46-20.jpg)

### Refine the Selected Concept

Once a promising direction emerges, give agents specific changes to explore. The example requests included:

- Add real photos and other relevant visual assets.
- Update business statistics.
- Expand the site with more sections.
- Add an animation to the homepage.
- Preserve design elements already working well, such as the gradient.
- Generate additional versions to compare.

The results included sites with different styles, section counts, and image treatments. Reviewing completed alternatives helped the user decide which visual direction to keep.

![Chart at 03:47:31](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0107_03-47-32.jpg)

> **Key Rule:** Use parallel generation to explore options, then use a preferred result as the starting point for more focused iterations.

### Balance Visual Quality Against Resource Use

Agent-based iteration can produce polished results quickly, but each parallel run consumes tokens. The speaker estimated that the website work used roughly 150,000 tokens. That figure is an example, not a general cost estimate: actual expense depends on the models, workload, and pricing arrangement.

**Common traps**

- **Stopping too early:** A first viable design may not be the strongest available option.
- **Generating variations without a selection process:** Review outputs and explicitly eliminate weaker directions.
- **Ignoring resource limits:** More agents and more iterations increase token consumption.
- **Treating generated work as finished by default:** Inspect the results for missing content or assets; the speaker noted that a desired video page was still absent.

![Chart at 03:48:07](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0108_03-48-08.jpg)

## Applying Agent Teams to Existing Codebases

### Clone the Repository and Work Locally

The speaker shifts from generating websites to using agent teams for research on an existing open-source project. The repository is cloned to the local computer and opened in a code-editor environment described as similar to VS Code. From there, the work can be directed through the terminal.

This setup makes it possible for agents to inspect the project’s actual files and propose or make changes. The same general method can be applied to other open-source repositories and product-improvement tasks.

![Chart at 03:49:20](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0109_03-49-21.jpg)

### Parallel Security Review

The proposed security-review workflow is:

1. **Divide the codebase into logical areas.** Assign scanning work based on file groups or other useful boundaries.
2. **Run multiple scanners in parallel.** The example begins with a team of 10 agents reviewing different portions of the repository.
3. **Document and consolidate findings.** The prompt then calls for four agents to document security issues.
4. **Challenge the findings.** Two additional agents act as devil’s advocates, debating whether the reported issues are valid or adequately supported.
5. **Assign remediation separately.** After issues are identified, create one agent per issue to make a targeted change.
6. **Manage conflicts.** Tell agents to work only on their assigned issue and resolve overlap through communication.

The transcript describes this as a proposed workflow; the full security review and fixes were **not completed** during the demonstration.

![Chart at 03:50:31](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0110_03-50-32.jpg)

> **Key Rule:** Separate broad discovery from targeted remediation. First identify and validate issues; then assign narrowly scoped fixes.

### Extend the Method Beyond Security

The same multi-agent structure can support product research:

- Ask separate agents to propose different product ideas or improvements.
- Use debate agents to challenge assumptions and identify weaknesses.
- Consolidate the discussion into a better-supported set of recommendations.

This can make research more thorough, but agent agreement should not be mistaken for proof. Important findings still need human review, testing, and validation.

## Managing Cost, Context, and Coordination

### Treat Agent Scale as a Budget Decision

The example’s parallel scan covered a large codebase, with different agents assigned portions of varying sizes. The speaker reported token usage reaching about **1.3 million tokens** during the scan and cautioned that large deployments—especially those involving dozens or hundreds of agents—can cost thousands of dollars.

**Common traps**

- **Launching too many agents without a budget:** Estimate and monitor usage before scaling up.
- **Assuming equal-sized file groups mean equal work:** File count or line count may not reflect complexity.
- **Allowing agents to modify the same areas freely:** Overlap can create conflicts; assign explicit ownership and coordinate changes.
- **Skipping review and tests:** Parallel analysis can accelerate discovery, but it does not replace verification.

> **Key Rule:** Scale agent teams according to the value of the task and the available token budget; parallelism is not free.

## Security Audits with Agent Teams

### Parallel analysis and adversarial review

A security audit can be divided among specialized agents, each responsible for a defined risk category. In the demonstrated workflow, agents investigate:

- Command injection and code execution
- Authentication and authorization
- Path traversal, server-side request forgery (SSRF), and information disclosure
- Cryptography, race conditions, and configuration
- Whether reported findings are genuine issues or false positives

Two additional agents take opposing positions:

1. **Devil’s advocate 1** argues that findings are not real issues.
2. **Devil’s advocate 2** argues that findings are real and need fixing.
3. The agents exchange evidence and counterarguments.
4. A team lead monitors the discussion and reviews the outcome.

The aim is to pressure-test findings rather than accept an initial report at face value. Adversarial review can improve the quality of analysis, but it does not guarantee correctness; findings still require human verification.

![Chart at 03:54:05](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0111_03-54-06.jpg)

### Cost, control, and shutdown

Agent teams can turn money into time: the instructor reports using approximately **1.3 million Sonnet 4.5 tokens** and spending about **$80** on a short security investigation. The trade-off may be worthwhile when speed matters, but it is not automatically economical.

| Benefit | Cost or risk |
|---|---|
| Parallel investigation can reduce elapsed time | Multiple agents can consume tokens quickly |
| Specialized agents can examine separate risk areas | Results still need validation |
| Debate can expose weak or unsupported findings | Agent activity may continue after a shutdown request |

> **Key Rule:** Set a token or spending budget before starting a large agent-team task, and monitor usage while it runs.

Stopping a team may not halt consumption immediately. Agents already processing a query can continue until that work finishes. In the example, the audit identified 15 potential flaws and was about to spawn fixer agents, but the instructor cancelled the work to avoid further token use.

**Practical control steps:**

1. Define the audit scope and the categories agents should investigate.
2. Decide in advance whether agents may make code changes or only report findings.
3. Set a spending limit appropriate to the value of the task.
4. Review intermediate results rather than waiting for every agent to finish.
5. If stopping the work, allow for some additional usage while active queries wind down.

## Git Worktrees for Parallel Development

### What a worktree is

A **Git worktree** is a separate working directory connected to the same Git repository and history. It lets developers or agents work on different tasks in separate directories without directly changing the main working directory.

This workflow predates the agent-team setup demonstrated earlier. It supports parallel work by assigning separate tasks—such as a hotfix, development task, or new feature—to separate branches and working directories.

![Chart at 03:56:28](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0112_03-56-29.jpg)

### Branches, worktrees, and merges

A **branch** represents a line of development in Git. A **worktree** provides a directory in which a branch can be checked out and edited. These concepts are related but not interchangeable.

| Concept | Purpose |
|---|---|
| **Branch** | Keeps a distinct sequence of changes for a task |
| **Worktree** | Provides a separate directory for working on a branch |
| **Merge** | Integrates changes from one branch into another, commonly the main branch |

When work is complete, its changes can be merged into the main branch. A merge applies the changes from the task branch; if changes overlap or conflict, the merge may require careful resolution.

> **Key Rule:** Parallel branches isolate development work, but they do not remove the need to review and resolve integration conflicts.

### Example: building several website pages

The instructor uses a website project and asks for separate **About**, **Contact**, and **Services** pages alongside the existing homepage. Project instructions in `Claw.md` describe the intended worktree approach: each worktree is an isolated working directory that shares Git history, allowing multiple Claude Code instances to work on different tasks in parallel.

The workflow creates separate task directories, such as:

- `leftclick-agency-about`
- `leftclick-agency-contact`
- `leftclick-agency-services`

Each directory supports work on a different page. The instructor uses agent-team functionality to coordinate the parallel work, noting that the main project directory is not being edited directly during this stage.

![Chart at 03:57:40](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0113_03-57-41.jpg)

![Chart at 03:58:15](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0114_03-58-16.jpg)

### Worktrees compared with agent teams

| Aspect | Git worktrees | Agent teams |
|---|---|---|
| **Primary role** | Isolate code changes in separate working directories and branches | Coordinate multiple agents working on separate tasks |
| **Isolation** | Keeps task work separate from the main working directory | Depends on the team’s setup and how tasks are assigned |
| **Integration** | Changes must ultimately be merged | Team coordination may manage task results, but code changes still require integration |
| **Best use** | Parallel development where separate working directories are valuable | Delegating and coordinating concurrent work |

The approaches can be combined: worktrees provide filesystem and branch isolation, while agents perform or coordinate the work within those isolated areas. The key advantage emphasized in the demonstration is that worktrees keep parallel changes out of the main folder while tasks are underway.

## Parallel Development with Git Worktrees

### What Worktrees Solve

A **Git worktree** is a separate working directory associated with a repository, commonly used to check out a different branch without switching the main directory. It lets multiple agents work on separate tasks at the same time.

In the example, the project has a main folder and separate worktrees for the About, Contact, and Services pages. Each agent is instructed to work in its designated folder and avoid unrelated files.

![Chart at 03:59:26](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0115_03-59-27.jpg)

**Agent conflicts** can occur when agents working in the same project modify overlapping files or shared code. Files are not always cleanly separated by feature: one page’s work may involve code or functions used elsewhere.

Worktrees help by isolating each agent’s working directory. This reduces the chance that agents will directly overwrite one another’s in-progress changes.

> **Key Rule:** Isolate parallel work by task and directory, then integrate the results deliberately.

### A Worktree-Based Workflow

1. **Divide the project into bounded tasks.** For example, assign separate agents to the About, Contact, and Services pages.
2. **Create a branch and worktree for each task.** Keep each agent’s changes in its own directory.
3. **Give each agent explicit scope.** Specify which files to create or modify and which files to leave untouched.
4. **Review each result.** Check the generated pages and test their behavior before integration.
5. **Merge the branches.** Bring the completed work together and resolve any conflicts or inconsistencies.
6. **Test the integrated project.** Separate worktrees reduce overlap, but they do not guarantee that the combined result will function correctly.

The demonstrated prompts specify the relevant worktree and page, and, for example, tell the agent to create `services.html` without modifying `index.html`.

![Chart at 04:00:38](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0116_04-00-39.jpg)

### Benefits and Limitations

| Worktrees help with | Worktrees do not guarantee |
|---|---|
| Keeping agents’ in-progress edits in separate directories | That agents will never touch related or shared code |
| Reducing direct interference between parallel tasks | That branches will merge without conflicts |
| Giving each agent a clearer task boundary | That separate components will work together without review |
| Making parallel development more manageable | That the merged project will be correct or consistent |

> **Key Rule:** Worktrees provide isolation during development; merging and testing are still necessary integration steps.

## Deploying Small APIs and Automation Endpoints

### What an Endpoint Enables

A **web endpoint** is a URL that accepts a request and returns a response or triggers functionality. The course demonstrates using the Modal service to deploy a small birthday-check API.

The example returns a different message depending on whether it is the creator’s birthday. It is first tested with a `curl` request and authorization credentials, then changed to allow a simple browser-accessible GET request.

![Chart at 04:03:40](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0117_04-03-41.jpg)

### From Local Code to a Public URL

1. **Describe the desired behavior.** Define what the endpoint should do and what response it should return.
2. **Build the endpoint.** Use a deployment platform such as Modal to turn the code into an accessible service.
3. **Test the response.** Send a request with a tool such as `curl` and confirm the returned message.
4. **Choose an access model.** Decide whether requests require authentication or whether the endpoint should be public.
5. **Connect it to other tools.** Use the URL directly, or integrate it with applications that support API calls or webhooks.

A **webhook** is a mechanism by which one application sends information to another—often to notify it of an event or trigger an action. Public endpoints can also be connected to no-code automation platforms such as Zapier or Make.

![Chart at 04:04:17](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0118_04-04-18.jpg)

### Endpoint Uses

- Returning a simple response from a URL
- Adding functionality to a website or web application
- Triggering workflows through webhooks
- Connecting applications to no-code automation platforms
- Logging visits or events for campaigns and other processes

The same deployment approach can be applied to more than a small API: a web-accessible URL may expose a specific function, or serve a site or application, depending on the platform and implementation.

### Security and Access

Removing authentication makes an endpoint easier to access, including from a browser, but also makes it available to anyone who can reach the URL. Public access should be intentional.

> **Key Rule:** Do not remove authentication merely for convenience. Make an endpoint public only when its behavior and data are safe for unrestricted access.

![Chart at 04:04:53](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0119_04-04-54.jpg)

## Practical Takeaways

- Use **worktrees** to organize parallel agent tasks and reduce direct editing conflicts.
- Specify each agent’s scope, working directory, and files it must not change.
- Treat **merging and integration testing** as required parts of parallel development.
- Use deployment platforms to turn small pieces of functionality into accessible endpoints.
- Test endpoints with requests before connecting them to websites, webhooks, or automation platforms.
- Choose authentication and public access settings according to the endpoint’s purpose and risk.

## Deploying Claude Code Workflows with Modal

### Account Setup and Credits

**Modal** is a cloud platform for running workflows and hosting lightweight web applications or API endpoints.

1. Create an account, for example by signing in with Google.
2. Complete the onboarding questions.
3. Review any credits offered during signup. The demonstration account received **$5** and indicated that additional onboarding steps could provide more.

The instructor reported that occasional API requests used little of the available credit. Actual costs depend on the workload and platform pricing, so check current rates before deploying a production service.

![Chart at 04:06:05](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0120_04-06-06.jpg)

### Create and Configure an API Token

A **server-side API token** lets the project authenticate with Modal.

1. Create a new token in Modal.
2. Configure the project to use the token, following the project’s setup instructions.
3. Test the deployment and confirm that it is running under the intended account.

> **Key Rule:** Treat API tokens as secrets. Store them in a secure environment-variable or secrets manager—not in source code, shared instructions, or a public repository. Rotate a token if it is exposed.

![Chart at 04:06:40](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0121_04-06-41.jpg)

## Turn a Skill into a Web Workflow

### Organize the Skill

A **skill** is a reusable workflow that describes how to perform a task. The demonstration places the existing `scrape-leads` skill in a dedicated skills folder, making it easier to manage as the project grows.

A typical project structure might resemble:

```text
project/
└── .claude/
    └── skills/
        └── scrape-leads/
```

The exact folder and configuration conventions depend on the project.

![Chart at 04:07:54](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0122_04-07-55.jpg)

### Specify the Web Interface and Output

The instructor asks Claude Code to deploy the skill behind a URL. The resulting workflow is intended to:

1. Open a form when a user visits the URL.
2. Collect the search criteria, such as:
   - Business category
   - Geographic area
   - Number of results
3. Run the lead-scraping workflow.
4. Return the results as a downloadable CSV file.

This turns a reusable skill into a simple web application that can be used without directly interacting with the development environment.

## Run and Review the Workflow

### Demonstration: Lead Scraping

The instructor tests the deployed page by requesting dentists in the United States and setting a small result limit. After processing, the application offers a CSV file containing the requested leads and associated data.

![Chart at 04:09:06](screenshots/claude-code-full-course-4-hours-build-sell-2026/frame_0123_04-09-07.jpg)

### Practical Validation Checklist

Before using a deployed workflow for business purposes:

1. **Verify the inputs:** Ensure the form captures the required parameters and validates them.
2. **Check the output:** Confirm that the CSV has the expected columns, usable values, and requested number of records.
3. **Handle failures:** Provide clear feedback for invalid inputs, timeouts, or incomplete jobs.
4. **Protect access:** Decide whether the endpoint should be public, private, or restricted to authorized users.
5. **Review data-use obligations:** Ensure collection and use of lead data comply with applicable laws, platform terms, and privacy requirements.

> **Key Rule:** A working URL is not proof of a production-ready workflow. Validate its data quality, security, reliability, and permitted use.

## Business Applications

### Internal Tools and External Services

A deployed workflow can support different use cases:

| Use case | Example |
|---|---|
| **Internal tooling** | A team uses a form to trigger a recurring research task. |
| **External tooling** | Customers access a web page to submit requests and receive results. |
| **API endpoint** | Another application sends a request to trigger the workflow programmatically. |

The central idea is to package a repeatable task behind an interface that suits its users: a form for people or an API for other software.

## Key Takeaways

1. Modal can host lightweight applications and workflow endpoints.
2. Claude Code can help connect an existing skill to a web form and downloadable output.
3. A simple interface can make a technical workflow accessible to nontechnical users.
4. Keep credentials secure and review the legal and privacy implications of any data-collection workflow.
5. Technical capability is only one part of building a service; customer discovery, delivery, and reliability matter as well.

### Monetizing the Work

The course closes by identifying custom application development and workflow building as potential services. A practical path is to identify a customer problem, build a focused solution, and deliver it reliably. The instructor also promotes a separate 90-day program intended to help participants find their first customer; this is a course promotion, not a technical requirement.
