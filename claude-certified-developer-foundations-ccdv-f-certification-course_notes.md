# Claude Certified Developer Foundations (CCDV-F) Certification Course

Source: https://www.youtube.com/watch?v=C_1QKZAcJjk

## Course and Certification Overview

The **Claude Certified Developer Foundations (CCDV-F)** course is designed to teach software developers how to build applications and agentic workloads with Claude.

The course combines lectures with hands-on labs. Practical work requires a Claude account and may incur usage costs.

### Skills Covered

The course introduces developers to:

- Claude APIs and SDKs
- Claude Code and tool use
- Prompting and context management
- Application management, testing, security, and optimization
- Building and integrating custom tools and **Model Context Protocol (MCP) servers**
- Production-ready applications and agents, including managed Claude agents

![Chart at 00:55](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0001_00-00-56.jpg)

### Intended Audience

The certification is primarily for **software engineers** who want to:

- Build agentic workloads with Claude
- Adopt Claude as a primary AI platform for development
- Learn to integrate Claude into production applications

## Certification Structure and Learning Path

### Role-Based Certifications

The certification program is described as **role-based**, rather than following the familiar tiered structure of Foundations, Associate, Professional, and Specialty certifications. Most certifications use the Foundations label; one uses Professional. The labels therefore should not be assumed to indicate a conventional, uniform progression in difficulty.

![Chart at 01:31](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0002_00-01-32.jpg)

### Choosing a Learning Path

The recommended sequence depends on your background and goals:

1. Consider taking **Claude Code Essentials** first if you have not completed it. It provides relevant foundational material, though some of its content is not included in the other courses.
2. Choose courses based on your technical background and interests. The courses can be taken in different orders.
3. Review the relevant **exam guide and domain outline** before deciding whether to pursue the Professional certification, which focuses on enterprise offerings.

> **Key Rule:** Select certifications by role and exam scope—not by assuming that their labels form a standard difficulty ladder.

### Difficulty

Difficulty depends on the certification’s intended role and scope. A certification labeled for a nontechnical audience is not necessarily easy; it is scoped to that audience’s responsibilities.

## Exam Preparation and Logistics

### Preparation Steps

1. Watch the course lectures.
2. Complete hands-on labs in your own account.
3. Budget for Claude usage, since labs may consume tokens.
4. Use practice exams to assess readiness.

A free practice exam is available through ExamPro. Additional paid materials may include more practice exams, cheat sheets, and lecture slides.

### Exam Delivery

The course describes Pearson VUE as the test provider. Exams may be taken at a test center or remotely, subject to availability.

- **In-person testing:** A test-center option may reduce the need to manage a remote testing environment.
- **Remote proctored testing:** A proctor monitors the exam. Candidates may need to share their screen and show their testing area.

![Chart at 03:26](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0003_00-03-27.jpg)

> **Key Rule:** Check current exam-provider instructions before scheduling; delivery options and proctoring requirements may change.

## Exam Content Outline

The instructor notes that the certification’s domain outline has an unusually large number of domains and a detailed breakdown. The transcript ends just as the outline is introduced, so it does not provide the domain names or their weighting.

![Chart at 04:10](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0004_00-04-11.jpg)

## Exam Structure and Scoring

### Exam format

The course describes the certification exam as a multiple-choice test with **53 questions** and **120 minutes** of testing time.

| Exam detail | Information presented |
|---|---|
| Question count | 53 |
| Testing time | 120 minutes |
| Average time per question | About 2 minutes |
| Scoring | Scaled score, reported on a 1,000-point scale |
| Passing score | 720 |
| Wrong-answer penalty | None |

> **Key Rule:** Answer every question. The course reports no penalty for incorrect answers, so leaving an item blank offers no scoring advantage.

The instructor estimates that a score of 720 is roughly equivalent to **72%** and that candidates can miss about **14 questions**. Because the exam uses **scaled scoring**, treat these figures as planning estimates rather than a guaranteed raw-score conversion.

### Testing time versus seat time

The exam itself lasts **120 minutes**, while total seat time is described as **150 minutes**. The additional time covers administrative steps such as reviewing instructions, completing workspace checks with an online proctor, accepting the NDA, and providing feedback.

## Exam Blueprint and Covered Domains

### Major content areas

The course identifies the following exam domains:

- **Agent workflows**
- **Application integration**
- **Claude Code**
- **Evaluation testing**
- **Debugging**
- **Model selection and optimization**
- **Prompt and context engineering**
- **Security and safety tools**
- **MCP**

The exam guide assigns weights to its domains. Those weights indicate each domain’s relative importance and affect how many questions may come from that area.

### Interpreting the blueprint

The instructor characterizes the exam guide’s domain descriptions as broad and sometimes vague. It names topics and examples but, in the instructor’s assessment, does not always specify detailed, testable learning objectives. Agent-workflow material, for example, may refer to:

- Workflow principles, patterns, trade-offs, and architectures
- Decision criteria for choosing an architecture
- Agent-abstraction frameworks, including Strands, LangGraph, and Pydantic AI

![Chart at 06:55](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0005_00-06-56.jpg)

![Chart at 07:35](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0006_00-07-36.jpg)

The course is designed to emphasize material the instructor believes is most relevant to the exam, rather than expanding every broadly worded blueprint item into an exhaustive treatment. The instructor also notes that some listed ideas may overlap or be too generic to map clearly to specific exam questions.

> **Key Rule:** Use the official blueprint to understand the exam’s scope and relative domain weights, but confirm current requirements against the latest official guide.

## Certification Validity and Course Updates

### Certification term

The instructor reports that the certification is valid for **12 months** and says reassessment may be free. These details should be verified with the current official certification provider before planning a renewal.

### Keeping preparation current

AI tools and exam requirements can change quickly. The instructor plans to monitor candidate feedback and update the course as needed.

![Chart at 08:16](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0007_00-08-17.jpg)

**Practical preparation steps:**

1. Review the latest official exam guide before studying.
2. Use domain weights to prioritize preparation.
3. Check the course platform and certification provider for updates.
4. Reconfirm exam and renewal policies before booking or reassessing.

## Cost-Effective Processing with the Message Batches API

### Sample Exam Scenario

A developer must process **10,000 documents overnight** to produce a non-urgent analytics report. **Cost is the primary concern**, and results are needed the following morning.

![Chart at 09:02](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0008_00-09-03.jpg)

The best-fit exam answer is the **Message Batches API**. It is intended for high-volume workloads where reduced cost matters more than immediate results.

| Approach | Best suited to | Fit for this scenario |
|---|---|---|
| **Message Batches API** | High-volume, non-urgent processing where cost matters | **Best fit** |
| Asynchronous Messages API calls | Requests that need asynchronous handling but may not fit the batch workflow | Not the intended answer here |
| Synchronous calls with fewer tokens | Cases where reducing token use is the main optimization | Does not address the stated workload as directly |
| Smallest available model | Tasks where a smaller model can meet quality requirements | A possible cost tactic, but not the scenario’s intended API choice |

### Timing and Reliability Considerations

The batch workflow may have a **maximum turnaround window of 24 hours**; results may often complete sooner, but the transcript does not present a guaranteed completion time. A next-morning deadline therefore requires checking whether the batch window is acceptable.

![Chart at 09:51](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0009_00-09-52.jpg)

> **Key Rule:** For exam questions, prioritize the stated constraint. If the workload is high-volume, non-urgent, and cost-sensitive, the Message Batches API is generally the expected choice.

### Exam Reasoning vs. Production Planning

- **Exam reasoning:** Match the requirements—high volume, low urgency, cost priority—to the batch-processing option.
- **Production planning:** Verify the current service limits and turnaround terms. Do not treat typical completion times as a deadline guarantee.
- If the next-morning deadline is critical, assess the risk of delayed completion and decide whether a fallback or earlier submission is needed.

> **Key Rule:** A cost-efficient option is not automatically a deadline-safe option. Evaluate both cost and completion guarantees in real deployments.

## Agent Architecture and the Agentic Loop

### Basic Interaction Model

An **agent architecture** lets the agent determine its next step through an **agentic loop**:

1. A **user request** starts a turn.
2. The agent works toward a goal or completion criterion.
3. It performs one or more internal iterations.
4. When it considers the task complete, it returns a response to the user.
5. The user judges whether the result meets the request.

![Chart at 11:35](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0010_00-11-36.jpg)

### State Machine: A Useful Analogy, Not a Complete Description

An agent can be thought of as following a state machine: its behavior changes as the task progresses. For example, an agent playing a game might explore, encounter an enemy, enter combat, recover if health is low, and then resume exploration.

However, the speaker cautions that an agent is **not simply a state machine written into a system prompt**. The analogy can help explain task progression, but the agent’s behavior involves choosing next steps based on its context and message history.

![Chart at 12:37](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0011_00-12-38.jpg)

### Example: Agent Playing a Multi-User Dungeon

A game-playing agent may need to:

- Explore its environment.
- Recognize an enemy and respond with combat.
- Check its health and recover when necessary.
- Return to exploration or pursue another goal.

This illustrates why an agent may need to select different actions as circumstances change, rather than execute one fixed sequence from beginning to end.

## Agent Architecture: Dynamic Policies

### What Makes a System Agentic?

An **agent architecture** is suited to a problem described through natural-language objectives when the next action cannot be fully specified in advance. The agent evaluates the situation at runtime, selects an action, uses tools as needed, and adapts its plan.

For example, a game-playing agent might be instructed to complete an objective by inspecting its surroundings, navigating, interacting with characters or objects, and managing resources. Its decisions depend on what it discovers along the way.

![Chart at 13:59](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0012_00-14-00.jpg)

### Dynamic Policy vs. State Machine

A **dynamic policy** is a decision rule that selects the next action at runtime based on the current context. A **state machine** follows predefined states and transitions.

| Approach | How the next step is chosen | Best suited to |
|---|---|---|
| **State machine** | Predefined transitions determine what happens next | Processes with known, repeatable steps |
| **Dynamic policy** | The system chooses based on the current situation | Tasks requiring adaptation and judgment |

An agent’s execution path may change as it gathers information. For instance, it might inspect a room, discover a merchant, find that it lacks enough gold, and then decide to seek a way to earn gold before returning. That goal-directed sequence is difficult to represent clearly as a fixed state machine.

![Chart at 14:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0013_00-14-22.jpg)

> **Key Rule:** State machines remain useful, but an agent’s defining feature is its ability to choose its next action dynamically—not merely to follow predefined transitions.

## Workflow Architecture

### Predetermined Steps

A **workflow architecture** consists of steps arranged in advance by a developer or user. These steps may be represented visually as connected nodes or implemented directly in code.

A workflow might, for example, retrieve information from Gmail, send it to an AI agent, format the result, and write it to Excel. The specific tools can vary; the core idea is that the workflow determines which steps run and in what order.

![Chart at 16:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0014_00-16-01.jpg)

### Workflows and Agents Together

A workflow can call an agent at a particular step. In that design, the workflow controls the overall sequence, while the agent handles a portion that benefits from flexible decision-making.

This can be a practical division of responsibility:

1. Use **code or workflow steps** for predictable operations.
2. Call an **agent** where the task requires context-sensitive decisions.
3. Return to the workflow for subsequent predetermined operations.

### Limitations and Common Design Traps

- **Treating a workflow as an agent:** A workflow normally follows predefined steps; an agent dynamically chooses what to do next.
- **Forcing complex agentic loops into fixed transitions:** A workflow can include some conditional behavior, but a capable, open-ended agent loop is difficult to specify as a predetermined sequence.
- **Using an agent for straightforward logic:** If code can perform a task reliably, a dedicated agent may be unnecessary.
- **Expecting workflows to adapt like agents:** Workflows are most appropriate when the desired operation and sequence are known in advance.

> **Key Rule:** Use workflows for predictable automation and consistency; use agentic architecture when the system must decide its next action from changing context. A workflow may still delegate selected steps to an agent.

## Subagents and Task Execution

### Why Use Subagents?

A **subagent** is a separate agent assigned a focused task, often under the direction of an orchestrating agent. Subagents can improve execution when work can be divided into clear, bounded responsibilities.

| Benefit | How it helps |
|---|---|
| **Specialization** | Each agent can focus on a specific role, such as research or coding. |
| **Parallel execution** | Separate agents can work at the same time, potentially increasing throughput. |
| **Focused context** | Each agent receives information relevant to its assignment rather than the entire project context. |
| **Reduced cognitive load** | Narrow tasks make it easier for an agent to concentrate on its specific objective. |
| **Independent verification** | A separate agent can review another agent’s output, reducing reliance on self-assessment. |
| **Tool specialization** | Agents can be given only the tools and permissions their tasks require. |
| **Isolation** | Agents can operate separately; shared memory, if needed, may be provided through an architecture or tool calls. |

> **Key Rule:** Break work into the smallest useful, well-defined tasks, and give each agent only the context and capabilities it needs.

### Designing a Focused Subagent Task

A strong subagent assignment specifies:

1. **Role or specialization** — for example, Android developer or researcher.
2. **Task scope** — the exact problem the agent should address.
3. **Relevant context** — project details needed to complete that task.
4. **Tools and permissions** — the capabilities required, without unnecessary access.
5. **Expected output** — what the agent should return for review or integration.

![Chart at 17:30](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0015_00-17-31.jpg)

### Independent Verification

For work involving judgment—such as classification—one agent can provide a result, confidence score, and rationale. A second agent can then review the result independently.

This separation is useful because an agent assessing its own work may be **overconfident** or biased toward its original conclusion.

### Tool Access and Token Costs

Tools enable action, but including tools also adds information to agent calls and can increase token usage. Excessive or irrelevant tool access can therefore create unnecessary cost and complexity.

- Give each agent the tools needed for its assignment.
- Avoid loading tools that the agent is not expected to use.
- Use permissions to limit unintended actions.

> **Key Rule:** Tool access should match the task: provide enough capability to do the work, but no more than necessary.

## Trade-Offs and Architecture

### Costs of Using Subagents

Subagents are not always the best choice. Their potential benefits must be weighed against:

- **Cost:** Additional agents and calls can consume more resources.
- **Latency:** Coordination and parallel work do not guarantee a faster end-to-end result.
- **Coordination overhead:** Work must be divided, assigned, and integrated.
- **Communication errors:** Agents may misunderstand instructions or pass incomplete information.

Use subagents when tasks are sufficiently separable and the expected gains justify the added coordination.

### Subagents vs. Multi-Agent Architectures

The term **subagent** can be used in different ways:

| Term | Common meaning |
|---|---|
| **Subagent** | An agent that performs a specialized task, sometimes under an orchestrator. |
| **Multi-agent architecture** | Multiple agents working together; they may be peers rather than agents controlled by a parent agent. |
| **Orchestrator** | A coordinating agent that delegates tasks to other agents and may integrate their results. |

Terminology varies. The key architectural distinction is whether agents are **organized hierarchically under an orchestrator** or simply **work together as separate agents**.

![Chart at 20:25](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0016_00-20-26.jpg)

## Agent SDK

### What It Provides

The **Agent SDK** allows Claude Code to be run programmatically. The transcript identifies use from the CLI and from Python or TypeScript.

The speaker also notes that **headless mode** and **print mode** are sometimes used to describe programmatic execution, while “Agent SDK” is the associated branding. In the speaker’s usage, the term *Agent SDK* most specifically refers to using the SDK through code.

### Basic SDK Setup

A basic example introduces the SDK, configures permissions, provides a prompt, and invokes the agent—similar to using another software framework.

![Chart at 21:30](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0017_00-21-31.jpg)

The transcript begins introducing a more complex example but ends before explaining its implementation, so no additional mechanics can be established from this section.

![Chart at 21:45](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0018_00-21-46.jpg)

## Programmatic Bug-Fixing with the Agent SDK

### SDK Workflows: CLI vs. Programmatic Use

The **Agent SDK** enables applications and scripts to work with an agent programmatically. This differs from using a command-line interface in headless or print mode, where results may simply be piped to another process.

A programmatic workflow can, for example:

1. Inspect project utilities for bugs that could cause crashes.
2. Provide the relevant information to the agent.
3. Set an interaction or acceptance mode.
4. Parse the agent’s response in the application.

> **Key Rule:** Use the SDK when you need to integrate agent behavior into code; use CLI output modes when a command-line workflow is sufficient.

## Preparing a Python Environment

### Choose a Supported SDK Language

The instructor checks the SDK implementation options and chooses Python for the demonstration. TypeScript is also mentioned as an option. The **Claude Code SDK** has been renamed to the **Agent SDK**.

![Chart at 22:30](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0019_00-22-31.jpg)

### Isolate Dependencies

An existing Python environment appears to have compatibility problems. The instructor creates and activates a separate Conda environment using Python 3.12, then installs the SDK there.

A clean environment helps reduce conflicts between project dependencies and packages installed elsewhere on the machine.

**General setup sequence:**

1. Create an environment with the required Python version.
2. Activate the environment.
3. Install the Agent SDK package.
4. Confirm that the package is available before continuing.

The exact environment-management tool is a matter of preference; the key requirement is a compatible, isolated runtime.

![Chart at 24:39](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0020_00-24-40.jpg)

## Configure API Authentication

### Create and Set an API Key

The demonstration creates an API key in the Anthropic platform console and makes it available in the shell environment. The SDK requires valid authentication to make API calls.

**Security practices:**

- Store the key in an environment variable or an approved secrets manager.
- Do not hardcode the key in application source code.
- Do not commit keys to version control.
- If a key is exposed, revoke it and create a replacement.

The instructor verifies that the environment variable is set before proceeding. Other authentication providers may be supported, but the demonstration focuses on an Anthropic API key.

![Chart at 25:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0021_00-25-22.jpg)

> **Key Rule:** Treat API keys as secrets. Keep them out of source files, logs, screenshots, and version-control history.

## Create a Minimal Agent Script

### Create the Python Entry Point

After installing the SDK and configuring authentication, the instructor creates a Python script named `agent.py` and pastes in a starter implementation.

The transcript ends as the instructor begins executing the script, so it does not establish the script’s exact code, expected output, or whether the first run succeeds.

![Chart at 26:22](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0022_00-26-23.jpg)

## Running and Validating an Agent Script

The example script is run from the project directory and successfully lists the files available there. This provides a basic end-to-end check that the script executes and can access its working directory.

![Chart at 26:43](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0023_00-26-44.jpg)

The demonstrated environment exposes several capabilities that can support more complex agent projects:

- **Built-in tools**
- **Hooks**
- **Subagents**
- **MCP**
- **Permissions**
- **Sessions**

These capabilities are building blocks for future applications; understanding the fundamentals of Claude and Claude Code comes first.

> **Key Rule:** Remove credentials such as API keys from the environment or files when they are no longer needed.

## Code Harnesses

### Definition and Purpose

A **code harness**—also called an **agentic harness** or **code-agent harness**—is the surrounding program and infrastructure that turns a language model into a coding agent.

A harness may provide:

- **Engineered prompts** that guide the model’s behavior
- **Tool use** that lets the model interact with its environment
- **Sandboxes** that constrain where and how code runs
- **Interaction mechanisms** for communicating with the agent
- **Connections across multiple services**, sometimes described as multiple *surfaces*

Most agentic coding tools can be understood as code harnesses, though terminology varies and not every coding agent is necessarily classified this way.

![Chart at 28:32](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0024_00-28-33.jpg)

> **Key Rule:** Treat *code harness* as a broad, useful label for the infrastructure around an agent—not as a term with one universally agreed definition.

## Pre-Tool and Post-Tool Hooks

### What Hooks Do

A **pre-tool hook** runs before an agent uses a tool. A **post-tool hook** runs after tool use. Hooks provide points where a developer can intercept or augment tool execution.

Potential uses include:

- Checking or modifying a tool request before it runs
- Applying validation or policy checks
- Recording or processing results after execution

### Hook Matching

Hooks can be configured to match **all tools** or to target particular tools. A system can therefore apply different pre- and post-execution behavior to different allowed tools.

![Chart at 29:22](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0025_00-29-23.jpg)

### Implementation Considerations

The demonstration begins by creating a small project and attempting to use the Agent SDK’s hook support. The instructor initially expects built-in pre- and post-tool hooks, but then checks the SDK behavior rather than assuming the feature exists.

The investigation indicates that the API context being used does **not** expose built-in pre/post hooks; its `query` function returns an asynchronous generator of messages. The course example had previously used a custom hook system.

![Chart at 31:12](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0026_00-31-13.jpg)

![Chart at 31:33](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0027_00-31-34.jpg)

> **Key Rule:** Verify hook support in the specific SDK and API you are using. Do not assume that a feature shown in another implementation is available in the current interface.

## Practical Lessons

1. **Start with a minimal working example.** A small script makes it easier to confirm execution and inspect available capabilities.
2. **Distinguish SDK features from custom infrastructure.** A hook system can be implemented by an application even when the SDK does not provide one directly.
3. **Inspect the actual API shape.** Return types—such as an asynchronous message generator—can clarify how the SDK is designed and what integration points it offers.
4. **Prefer supported SDK mechanisms when available.** If the SDK provides the required hooks, they are generally preferable to maintaining a separate custom system.

## SDK Tool Hooks

### Pre- and Post-Tool Hooks

**Tool hooks** let an application run custom logic around an agent’s tool use. The Python Agent SDK includes hooks such as:

- **Pre-tool-use** — runs before a tool is invoked.
- **Post-tool-use** — runs after a tool is invoked.
- **Failure hooks** — handle tool failures.

These hooks are part of the **Agent SDK**; the instructor distinguishes them from hook support in the **Claude Code CLI**, which was not the feature being demonstrated.

> **Key Rule:** Check which product and interface you are using. A feature available in the Agent SDK is not necessarily available in the Claude Code CLI.

![Chart at 32:44](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0028_00-32-45.jpg)

### Verify Hook Execution

1. Configure pre- and post-tool hooks in the SDK application.
2. Run the application, for example with `python main.py`.
3. Confirm that both hooks execute by checking their output.

![Chart at 33:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0029_00-33-22.jpg)

In the demonstration, the pre- and post-hooks printed as expected. The example did not include a “hello world” task, so the verification established that the hooks ran—not that the agent completed a particular task.

Using the SDK’s built-in hooks was simpler than the earlier custom hook system. Prefer the built-in mechanism when it meets the application’s needs.

## Getting Started with Managed Agents

### Install and Inspect the CLI

The instructor begins a managed-agent setup by following the quick-start documentation and installing a CLI called `ant` in a Debian WSL environment.

1. Install the CLI using the command provided by the documentation.
2. Run `ant` to inspect available commands and confirm that the installation works.
3. Check the installed version if needed.
4. Proceed to agent setup only after confirming the CLI is available.

![Chart at 34:19](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0030_00-34-20.jpg)

The transcript does not provide the full installation command, so use the current official quick-start instructions rather than reconstructing it from the demonstration.

### Create an Agent and Authenticate

The quick start calls for an agent file defining the agent’s model and system instructions. When the instructor attempts to proceed, the CLI cannot determine credentials or the organization workspace.

The instructor then uses the CLI’s login flow:

1. Start authentication with `ant auth login`.
2. Follow the generated link to the platform.
3. Authorize the requested workspace or connection.
4. Paste the resulting authentication code into the CLI.
5. Confirm that authentication completes before continuing.

![Chart at 35:50](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0031_00-35-51.jpg)

![Chart at 36:05](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0032_00-36-06.jpg)

![Chart at 36:50](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0033_00-36-51.jpg)

> **Key Rule:** A CLI installation does not necessarily authenticate the CLI. Complete the platform login and authorization flow when the CLI reports missing credentials or workspace information.

### Setup Considerations

- The instructor initially expected the setup to involve AWS, but the authentication flow opened the Anthropic platform instead. Verify the platform and workspace required by the current documentation.
- The demonstration is exploratory: the instructor is using the quick start and discovers that authentication is required.
- The transcript ends just after the instructor applies an agent file and refreshes the page. It does **not** confirm that the managed agent was successfully created or deployed.

## Configuring an Agent with the CLI

The demonstration uses the **CLI** to create and apply configuration for an agent. The **SDK** is mentioned as an alternative, but the presenter chooses the CLI to explore its workflow.

### Credential Configuration

- The CLI prompts for a credentials file and asks to confirm applying it.
- The demonstrated configuration identifies **Anthropic** as the API host.
- Applying the configuration creates a local lock file, which the presenter observes as `cloud.lock.json`.
- The transcript does not establish that creating this file alone uploads or deploys anything; the presenter checks the platform UI afterward to verify what is available.

![Chart at 37:46](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0034_00-37-47.jpg)

> **Key Rule:** Treat credential setup and platform deployment as separate steps. Verify the resulting agent in the platform rather than assuming that a local configuration file means it is hosted.

## Agents and Environments

### Managed Agents

The platform’s **Managed Agents** area displays agents that can be inspected and managed. Selecting an agent reveals details such as its **system prompt** and built-in tools. The UI also offers a way to create agents directly.

![Chart at 38:27](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0035_00-38-28.jpg)

### Environments

An **environment** defines the sandbox in which an agent runs. It describes the agent’s execution context, including properties such as:

- Name and description
- Networking
- Packages

The presenter initially wonders whether the environment represents environment variables, then confirms through the UI that it refers to the actual runtime environment. Agent and environment configuration are created as separate components.

![Chart at 39:55](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0036_00-39-56.jpg)

| Component | Role |
|---|---|
| **Agent** | Defines the assistant’s behavior, including its system prompt and tools |
| **Environment** | Defines the sandbox and runtime context in which the agent runs |
| **Session** | Starts work by referencing an agent and an environment |

> **Key Rule:** Creating an agent does not, by itself, specify its runtime sandbox. Configure and identify the environment separately.

## Starting a Session

### Required References

A session must reference both the relevant **agent ID** and **environment ID**. The initial session request fails because the required agent value is missing:

- The API returns an invalid-request error.
- The response indicates that an agent value is required.
- The session instructions explain that the request must reference the agent and environment.

![Chart at 40:48](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0037_00-40-49.jpg)

### Correcting the Request

1. Open the platform UI and locate the agent’s ID.
2. Locate the corresponding environment ID.
3. Add both values to the session-creation request.
4. Retry the request with valid IDs.

The presenter uses a temporary scratch file to collect the IDs before adding them to the request.

![Chart at 41:11](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0038_00-41-12.jpg)

> **Key Rule:** Before creating a session, confirm that the request contains valid IDs for both the agent and its environment.

## Practical Lessons and Common Traps

- **Do not assume the CLI workflow is self-explanatory.** Read the instructions for each configuration step and confirm what each file or prompt represents.
- **Distinguish configuration from deployment.** Applying a local configuration and seeing a generated lock file do not, on their own, prove that an agent is available in the platform.
- **Do not confuse an environment with environment variables.** In this demonstration, the environment represents the agent’s runtime sandbox and its properties.
- **Check required IDs before submitting API requests.** A session request that omits the agent ID fails validation; the session also needs the environment ID.
- **Verify results in the platform UI.** Inspect the agent and environment there to confirm what was created and to retrieve the identifiers needed for subsequent requests.

## Configure and Verify Environment Variables

### Setting Variables in the Shell

The workflow requires environment variables to be available to the commands that create and use the agent session. The instructor initially tried the wrong shell syntax, then used `export`.

1. Set each required variable with the shell’s `export` command.
2. Inspect the environment with `env`.
3. Confirm that each expected variable and value appears as intended.
4. If a value is missing or truncated, set it again and recheck.

![Chart at 42:32](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0039_00-42-33.jpg)

> **Key Rule:** Always verify environment variables after setting them. A command that appears to have run successfully does not prove that the value is available to later steps.

## Create and Verify an Agent Session

### Confirm the Session Exists

After setting the environment, the instructor created a session and checked that it existed. The workflow involved an **agent**, a **session**, and an **environment**; the next step was to send a message and stream the response.

![Chart at 43:43](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0040_00-43-44.jpg)

A useful sequence is:

1. Set and verify the required environment variables.
2. Create the session using the intended agent and environment.
3. Verify that the session was created.
4. Use the session identifier in the message-sending workflow.

## Use the Ruby SDK for Streaming

### Install the Dependency

The demonstration uses Ruby and the Anthropic SDK. The speaker notes that Ruby must be installed first, then adds the SDK with Bundler. Because no Gemfile existed yet, the project needed initialization before the dependency could be added.

```bash
bundle init
bundle add anthropic
```

The example code is saved as `send.rb`.

![Chart at 44:32](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0041_00-44-33.jpg)

### Understand the Code Dependencies

The streaming example depends on values and resources established earlier in the workflow. In particular, the message-sending code uses a **session ID** associated with an agent environment. Treating the send operation as an isolated shell command can obscure these dependencies; the SDK example provides the intended context.

![Chart at 45:24](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0042_00-45-25.jpg)

> **Key Rule:** Follow the workflow’s dependency chain. A streaming example may rely on an existing session and its identifier, not merely on an API key.

## Create a New Session or Reuse an Existing One

### Choose the Session Lifecycle Deliberately

The instructor noticed that the example appeared to create a session, even though a session had already been created. Creating a new session every time may not be the intended behavior.

Before implementing the send step, determine whether the application should:

- **Create a session** for a new interaction, or
- **Reuse an existing session** by locating or supplying its session ID.

Do not assume the example’s session-creation behavior matches the application’s needs. Check the reference documentation for the correct operation and required inputs.

## Troubleshoot with Documentation and Claude

### Prefer Authoritative References for API Details

The instructor considered using Claude to adapt the code, while also noting that consulting the API reference would avoid guessing about whether a proposed change was valid.

![Chart at 46:18](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0043_00-46-19.jpg)

A reliable troubleshooting approach is:

1. Identify which earlier resource or identifier the failing step depends on.
2. Compare the example code with the official API reference.
3. Use Claude to help interpret or adapt the code when useful.
4. Verify the result against the documentation and the actual session state.

> **Key Rule:** Use Claude as a coding aid, but confirm API behavior and required dependencies in the reference documentation.

## Repairing the Ruby Agent Example

### Diagnosing the Missing Code

The example had identifiers and setup information from the CLI instructions, but the Ruby file needed additional code to retrieve the existing agent and run it. The intended workflow was to:

1. Use the Anthropic Ruby client.
2. Retrieve the agent using its identifier.
3. Create or use a session associated with the agent’s environment.
4. Stream the agent’s events and display its output.

The initial implementation included a call to retrieve the agent, but the environment ID was needed when creating the session.

![Chart at 48:03](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0044_00-48-04.jpg)

### Loading the API Key Securely

The API key was added to an environment file rather than hard-coded into the Ruby script. The code was configured to load that key when the script runs.

- Keep secrets in a local environment file, such as `.env`.
- Add the file to `.gitignore` so it is not committed to version control.
- Do not print or expose the key in a terminal recording, logs, or shared code.

> **Key Rule:** Treat API keys as secrets. Store them outside source code and exclude the secret file from version control.

## Checking Existing Platform Resources

### Confirm Before Creating a Session

Before running the script, the instructor checked the platform and found that sessions already existed. This raised the possibility that an earlier assistant or command had created them.

The example demonstrates why resource creation should not be assumed to be harmless or invisible:

1. Check the platform for existing agents, environments, and sessions.
2. Review recent activity before creating additional resources.
3. Confirm whether an assistant or command executed code on your behalf.
4. Avoid creating duplicate resources unless they are needed.

![Chart at 49:39](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0045_00-49-40.jpg)

> **Key Rule:** Verify what an AI coding assistant has actually run—not just what it says it changed. Tool execution may create remote resources or trigger other side effects.

## Running the Ruby Agent

### Command and Execution Context

The script was run with:

```bash
bundle exec ruby agent.rb
```

- `bundle exec` runs the command using the project’s Bundler-managed dependencies.
- `ruby agent.rb` executes the Ruby file.
- The command must be run from the correct project directory; the first attempt was made from the wrong folder.

Once run from the correct location, the script created a session and began processing the agent’s task.

![Chart at 51:16](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0046_00-51-17.jpg)

### Streaming Events and Tool Activity

The agent’s output appeared as a stream of events. The demonstration showed the agent writing a file and making a tool call, reflecting a task to create a Python script.

To inspect the run, follow the event stream and the platform’s session view:

- Confirm that the intended task is being processed.
- Check for tool calls and their results.
- Match the terminal output to the corresponding session in the platform.

![Chart at 51:49](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0047_00-51-50.jpg)

## Practical Verification Checklist

Before and during an agent run:

1. **Check credentials:** Confirm the API key is loaded without exposing it.
2. **Check identifiers:** Ensure the agent and environment IDs refer to the intended resources.
3. **Check existing sessions:** Determine whether a session already exists or whether the script will create one.
4. **Run from the project directory:** Use the project’s Bundler context.
5. **Monitor execution:** Inspect streamed events and tool calls.
6. **Verify side effects:** Confirm files or platform resources were created as expected.

### Common Traps

| Trap | Why it matters | Better practice |
|---|---|---|
| Running from the wrong directory | The script or project dependencies may not be found | Navigate to the project root before running the command |
| Assuming a session does not exist | Existing sessions can be overlooked, creating confusion or duplicates | Check the platform before creating resources |
| Assuming an assistant only edited code | It may also have executed code or created resources | Review tool activity and platform state |
| Hard-coding or exposing the API key | Credentials can be leaked or committed | Load the key from a protected environment file |
| Ignoring streamed tool events | Important actions may occur outside the final text response | Monitor the event stream and verify results |

## Managed Agents, Deployments, and Credentials

### Hosted Agents

A **hosted agent** runs in a managed environment rather than only in a local development session. The transcript identifies streaming as an available mode for the hosted agent being reviewed.

### Deployments

A **deployment** configures an agent to run with the resources and conditions it needs. It can bind together:

- An agent
- An environment
- An initial message
- A budget
- A trigger
- Credentials

Triggers can include:

- **Manual:** Start a run on demand, such as through an API request or a console command.
- **Scheduled:** Start a run at a configured time or interval.

> **Key Rule:** A deployment is more than a schedule: it combines an agent with its runtime configuration, access credentials, and a way to trigger execution.

![Chart at 52:20](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0048_00-52-21.jpg)

### Credential Vaults

A **credential vault** stores credentials that agents can access. These credentials can provide access to MCP servers and other tools.

- Keep credentials in the vault rather than embedding them directly in prompts or code.
- Grant an agent only the credentials it needs for its task.

## The Agentic Loop in Claude Code

### Core Idea

An **agentic loop** is the repeated process Claude Code uses to work toward a requested goal. A user request starts the loop, and the model—such as Opus, Haiku, or Sonnet—reasons through the task and may use tools along the way.

The loop continues until the task is complete, the agent needs more feedback, or execution stops.

![Chart at 53:56](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0049_00-53-57.jpg)

### Three Phases

1. **Gather context:** Collect information needed to understand the task.
2. **Take action:** Make changes or perform operations based on the available context.
3. **Verify results:** Check whether the action achieved the intended outcome.

The phases repeat as needed. The agent can also be interrupted so a user can provide corrections or additional direction.

> **Key Rule:** An agentic loop is iterative: gather information, act, and verify—then repeat until the goal is met or execution ends.

![Chart at 54:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0050_00-54-22.jpg)

### Human Feedback and Stopping

A user can interrupt the loop and provide corrections. The agent may then continue, request more input, determine that the goal has been met, or stop rather than continue unnecessarily.

## Tools: How Agents Interact with External Systems

### Definition and Purpose

A **tool** is a code function the agent knows about and can invoke to complete a task. The model can generate text, but it cannot directly interact with a development environment or perform deterministic operations on its own. Tools provide that connection.

For each available tool, the agent needs information such as:

- The tool’s name
- Its inputs
- The output it returns

A tool can let the agent access external programs, inspect files, or perform other operations in its environment.

### Example: Fixing a Failing Python Test

For a request to fix a failing Python unit test, the agent might begin by gathering context:

1. Identify the relevant test file, such as `test_payment.py`.
2. Call a file-reading tool to inspect its contents.
3. Use the returned information to guide subsequent actions.

![Chart at 56:11](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0051_00-56-12.jpg)

## Tool-Use Workflow

A tool call lets Claude interact with files, commands, APIs, and other resources. Without tools, the model can produce text but cannot directly change code or perform external actions.

A common tool-assisted workflow has three stages:

1. **Gather context** — Find the relevant information before acting.
2. **Take action** — Make a change or perform an operation.
3. **Verify results** — Check that the action produced the expected outcome.

![Chart at 00:57:14](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0052_00-57-15.jpg)

### 1. Gather Context

Claude may build context by:

- Reading files
- Searching APIs or a codebase
- Querying databases
- Scanning system state

**Retrieval-augmented generation (RAG)** is a method of retrieving relevant information—such as database content—and adding it to the model’s context to improve its response.

### 2. Take Action

Possible actions include:

- Editing code
- Running a command
- Writing files
- Calling APIs
- Executing scripts

### 3. Verify Results

Verification can involve:

- Running tests
- Compiling code
- Querying command output
- Checking logs
- Comparing actual and expected results

> **Key Rule:** A tool-assisted change is not complete when the action runs. Verify its outcome against an expected result.

### Example: Editing and Testing a File

1. Locate the file to be changed.
2. Identify the requested modification.
3. Apply the edit.
4. Run the relevant test command.
5. Check whether the output matches expectations.

## Claude Code Tool Categories

Claude Code provides tools across several broad categories:

| Category | Purpose | Examples |
|---|---|---|
| **File operations** | Read or modify project files | Read files, edit code, write files |
| **Search and find** | Locate relevant information | Search code or files |
| **Execution** | Run operations in the environment | Execute commands or scripts |
| **Web search** | Retrieve information from the web | Search for external information |
| **Code intelligence** | Support understanding and working with code | Inspect code structure or related information |

![Chart at 00:58:04](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0053_00-58-05.jpg)

Tools are the mechanism that enables an agent to act on its environment. The available tools determine what it can inspect, change, execute, and verify. Whether and how custom tools can be added depends on the relevant Claude Code extension or configuration; the transcript does not establish a definitive customization method.

## Claude Messages API Structure

### Messages, Roles, and Content

The Claude Messages API uses a JSON-based structure. A message generally contains:

- A **role**, identifying who or what the message is from
- **Content**, containing text or other input data

In the basic Anthropic message pattern:

- **`user`** messages provide input to Claude.
- **`assistant`** messages contain Claude’s responses.

Other model providers may use additional or different roles. Role names and conventions are provider-specific.

![Chart at 00:58:51](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0054_00-58-52.jpg)

### Message History as Model Input

An application can send a sequence of messages as conversation history. That history may include prior assistant messages, and an application can construct or modify the history it sends.

> **Key Rule:** The model responds to the conversation history it receives. Applications should manage that history deliberately because it shapes the model’s subsequent response.

### Content Beyond Plain Text

Message content can be more than a single text string. Depending on the modality and API format, content may include structured inputs such as:

- Text
- Images
- Image data supplied through supported representations, such as a URL or encoded data

The content structure must match the API’s expected format for the input type.

## System Prompts

A **system prompt** provides high-level instructions that guide the model’s behavior. It can establish the model’s role, constraints, or operating context.

System instructions are intended to take precedence over ordinary user requests. However, actual behavior depends on the model and implementation; system instructions should not be treated as a guarantee that the model will behave perfectly.

For Anthropic’s Messages API, system instructions are provided through the API’s system field rather than being treated as an ordinary user message. This distinction matters when constructing API requests.

## System Instructions and Instruction Priority

### System and User Instructions

A **system instruction** establishes the assistant’s high-level behavior. A **user instruction** states what the user wants in a particular interaction.

The example in the lesson sets the system instruction to “always respond in French,” while the user asks for English and says to ignore previous instructions. The intended behavior is to follow the system instruction because it has higher priority than the user instruction.

> **Key Rule:** Treat system instructions as higher priority than user instructions. This helps preserve the application’s intended behavior when a user request conflicts with it.

This priority is a defense against conflicting requests, but it should not be treated as a complete security guarantee. Applications still need to handle untrusted input carefully.

![Chart at 01:01:36](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0055_01-01-37.jpg)

### Where Anthropic Places the System Instruction

In the Anthropic Messages API, the system instruction is supplied as a **top-level field**, rather than as a message in the conversation’s `messages` array. This is an API design choice; other providers may represent system instructions differently.

The lesson also describes an inline system instruction within a conversation for certain models. It notes that:

- An inline system instruction cannot replace the required top-level system field as the first message.
- The instructor understands the inline instruction to **override**, rather than append to, the existing system instruction.
- The documentation is described as unclear on this point.

Because model capabilities and API behavior can change, verify the current documentation before depending on inline overrides.

## Reading a Messages API Response

### Important Response Fields

A Messages API response can include:

| Field | What it tells you |
|---|---|
| `usage` | Input and output token counts for the request |
| `content` | The content returned by the assistant, including its content type |
| `model` | The model used to produce the response |
| `role` | The speaker for the returned message; the lesson’s example shows `assistant` |
| `type` | The response object’s type, such as `message` |
| `stop_reason` | Why generation stopped |
| `stop_sequence` | A configured stopping sequence, when applicable |
| `id` | An identifier for the message |

The response structure may vary with the content type. Inspect the returned fields rather than assuming every response will have the same shape.

![Chart at 01:03:22](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0056_01-03-23.jpg)

### Practical Response-Inspection Steps

1. **Check `content`** to read the assistant’s output and identify its type.
2. **Check `usage`** to understand input and output token consumption.
3. **Check `model`** to confirm which model handled the request.
4. **Check `stop_reason`** to determine whether the response completed normally or stopped because of a limit or configured condition.
5. **Use the message ID** when you need to identify or trace a particular response.

## Controlling Output Length with `max_tokens`

### Concept

**`max_tokens`** sets the upper limit on how many output tokens the model may generate for a response. It controls the length of generation; it does not ensure that the response will end at a complete sentence or thought.

Setting the limit extremely low—such as one token—can constrain a response to a very short answer. In the lesson’s example, a multiple-choice response is limited to a single-letter choice.

![Chart at 01:04:42](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0057_01-04-43.jpg)

### Configuration and Interpretation

1. Set `max_tokens` to a limit appropriate for the expected response.
2. Read the returned content.
3. Inspect `stop_reason` to see whether the model stopped because it reached the token limit.

If generation stops at the limit, the response may be incomplete. A low limit is useful when a short output is intentional, but it is unsuitable for tasks that require explanation or completeness.

> **Key Rule:** A response stopped by the token limit is not necessarily a completed answer.

## Understanding `stop_reason`

### Concept

**`stop_reason`** indicates why the assistant stopped generating. It describes the stopping condition; by itself, it does not mean the request failed.

The lesson covers these stopping conditions:

| Stop condition | Meaning |
|---|---|
| `end_turn` | The assistant reached the natural conclusion of its response. |
| `max_tokens` | Generation stopped after reaching the configured output-token limit. |
| `stop_sequence` | Generation stopped at a stopping sequence configured for the request. |

![Chart at 01:05:32](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0058_01-05-33.jpg)

### Interpreting the Result

- **`end_turn`** generally indicates a normally completed response.
- **`max_tokens`** indicates that the output limit was reached; review the content for possible truncation.
- **`stop_sequence`** indicates that a configured stopping condition was encountered.

> **Key Rule:** Interpret `stop_reason` alongside the returned content. The stopping condition explains how generation ended, not whether the answer fully meets the application’s needs.

## Message Completion and Stop Reasons

### What a Stop Reason Means

A **stop reason** explains why Claude stopped generating a response. It is part of a successful message response—not an error code.

| Stop reason | Meaning |
|---|---|
| `end_turn` | Claude finished its response normally. |
| `max_tokens` | Generation stopped because the response reached the output-token limit set for the request. |
| `tool_use` | Claude stopped to request a tool call; the application or tool server can then execute it. |
| `pause_turn` | A server-side tool-use loop paused after reaching its iteration limit. |
| `refusal` | Claude declined to fulfill the request. |
| `model_context_window_exceeded` | The conversation exceeded the model’s available context capacity. |

![Chart at 01:06:13](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0059_01-06-14.jpg)

### Output Limits vs. Context Limits

These limits address different constraints:

- **Output-token limit (`max_tokens`):** A request-level limit that controls how much Claude can generate in its response.
- **Context-window limit:** The model’s fixed capacity for the conversation and request content. It is not set by the `max_tokens` parameter.

When the context window is exhausted, reduce the conversation history—for example, by **compacting** or **pruning** older messages.

> **Key Rule:** Treat `stop_reason` as an explanation of how generation ended, not as an error-handling mechanism.

### Stop Sequences

A **stop sequence** is an optional request parameter: an array of strings that tells Claude to stop generating when it encounters one of those strings.

- It is separate from the response’s `stop_reason`.
- It does not replace stop-reason interpretation.
- Use it when generation must end at a specific marker or string.

### Error Handling Is Separate

API errors—such as rate limits or server failures—should be handled through the SDK’s error-handling mechanisms, such as exceptions or retry logic where appropriate.

- A stop reason is returned with a response and describes its completion state.
- An API error may prevent a successful response from being returned.

> **Key Rule:** Handle API failures through error handling; use `stop_reason` to understand a returned message.

## Streaming Messages

### How Streaming Works

**Streaming** delivers a response in chunks as Claude generates it, rather than waiting for the complete response.

Typical uses include:

- Showing progress or partial output to users.
- Processing content as it arrives.
- Supporting requests where streaming is technically required by the implementation.

Streaming options and method names vary across SDKs and raw HTTP requests.

![Chart at 01:08:24](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0060_01-08-25.jpg)

### Streaming Execution Pattern

1. Start a streaming request.
2. Receive a stream object.
3. Iterate through the incoming chunks.
4. Either display or process chunks incrementally, or wait for the complete accumulated message.

Some SDKs provide a method to retrieve the **accumulated message** after streaming finishes. This allows an application to use streaming internally while showing users only the final result.

> **Key Rule:** Streaming describes how the response is delivered to the application; it does not require displaying each chunk to the end user.

## Image Input and Reasoning in Claude Code

### Supported Use Cases

Claude Code can accept an image as input and use it to:

- Analyze its contents.
- Guide code generation.
- Convert a visual artifact—such as a cloud architecture diagram—into a text specification.

![Chart at 01:10:13](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0061_01-10-14.jpg)

### Terminal and Image-Input Considerations

Image handling depends partly on the environment used to interact with Claude Code. For example, some terminal setups may not support dragging and dropping images into the terminal.

Before relying on drag-and-drop, check whether the terminal supports image input. The instructor’s example uses Claude Code through an extension in a WSL 2 environment on Windows, where drag-and-drop into the terminal is unavailable.

> **Key Rule:** Image reasoning may be supported by Claude Code, but the input method depends on the terminal or interface.

## Working with Images in Claude Code

### Image Input and Visual Feedback

**Image input** lets a model inspect visual material—such as a website mockup, screenshot, or code-related image—and use it as context for a response or coding task.

A possible design workflow is:

1. Obtain or create a visual reference, such as a website-layout sketch.
2. Add the image to an interface that supports image input.
3. Ask Claude to interpret the reference and produce a specific artifact, such as HTML templates.
4. Review the generated output and provide further visual or textual feedback.

The instructor tests this workflow by generating a website-layout concept, capturing a design sketch, and asking for HTML markup for three pages.

![Chart at 01:12:28](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0062_01-12-29.jpg)

### Interface Compatibility Matters

Image support depends on the **interface and input method**, not just on whether the model can understand images.

- Pasting an image into one terminal did not work in the demonstration.
- A different interface accepted the pasted image.
- Terminal behavior may vary by application and environment; the instructor mentions iTerm2 on macOS as a possibility to investigate, not as a confirmed requirement.
- The Claude Code extension or web-based workflow may provide different image-handling capabilities from a command prompt or terminal.

> **Key Rule:** If image pasting fails, check whether the specific client, terminal, or extension supports image input before concluding that the model cannot process images.

![Chart at 01:13:01](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0063_01-13-02.jpg)

### Prompting from a Visual Reference

When requesting code from an image, specify the expected output clearly. In the demonstration, the request includes:

- **Output type:** HTML markup only
- **Quantity:** Three pages
- **Destination:** A `templates` folder

Clear constraints help turn a visual reference into a more actionable coding task. The transcript does not confirm that all three requested pages were completed, so the example should be treated as a workflow test rather than a verified result.

![Chart at 01:13:27](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0064_01-13-28.jpg)

### Limitations and Workflow Cautions

- **Input failures:** An image may not paste into the chosen interface.
- **Model uncertainty:** The instructor believes Opus may be selected but has not confirmed the model at that point.
- **Interrupted work:** An accidental interruption causes the coding process to need to run again.
- **Context limitations:** A workflow that supports screenshots in one product or environment may not support them in another.

![Chart at 01:14:43](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0065_01-14-44.jpg)

## Screenshot-Based Iteration

### Concept

Screenshots can serve as a **visual feedback loop**: capture the current state of a page, give the image to the model, and ask it to identify or improve the design. The instructor also suggests applying this idea to screenshots of code or visible problems on a site.

This is presented as a potential workflow, not as a fully tested automated system. Periodically capturing screenshots and having tools inspect them is described as an idea to explore.

### Suggested Workflow

1. Capture a screenshot of the relevant page or problem.
2. Provide the image through an interface that accepts image input.
3. State the task—for example, interpret a layout, identify a visible issue, or suggest design improvements.
4. Apply the proposed changes.
5. Capture another screenshot and compare the result with the reference.

> **Key Rule:** Treat image-driven iteration as dependent on the capabilities of the entire toolchain: screenshot capture, image transfer, model interpretation, and code execution must all work together.

### Common Traps

- Assuming every terminal or client can accept pasted images.
- Treating a proposed screenshot feedback loop as a demonstrated, fully automated feature.
- Giving a vague image-based request without specifying the desired output, scope, or destination.
- Accidentally interrupting a coding operation and then mistaking the restarted work for a separate result.

## Image Understanding

### Describing UI Elements in a Screenshot

Claude can analyze an image and describe visible interface elements, such as logos, layout regions, and features. The image must be available in the conversation context for the model to inspect it; referring to an image from an earlier message may work only if that image remains accessible in the conversation.

![Chart at 01:15:43](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0066_01-15-44.jpg)

## Prompt Caching

### Purpose and Approaches

**Prompt caching** reuses eligible portions of a prompt across requests. It can reduce the need to repeatedly process large, recurring inputs, such as long documents or stable instructions.

Two approaches are described:

1. **Automatic caching:** Enable cache control at the top level of an API request so eligible content can be cached.
2. **Explicit cache breakpoints:** Mark a particular content block—such as a large text file—as a cache boundary. This gives more control over which content should be reused.

![Chart at 01:16:25](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0067_01-16-26.jpg)

![Chart at 01:16:46](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0068_01-16-47.jpg)

### Cache Controls and Eligibility

Cache-control settings include a cache type—described here as `ephemeral`—and a **time to live (TTL)**, which determines how long cached content remains available. Supported TTL values and requirements can vary; consult the current API documentation for the model in use.

| Content type | Caching guidance from the lesson |
|---|---|
| Tool definitions and tool results | Can be eligible |
| System and text messages | Can be eligible |
| Images and documents | Can be eligible |
| Thinking blocks | Not directly cacheable |
| Citation subcontent blocks | Not cacheable |
| Empty text blocks | Not cacheable |

> **Key Rule:** Cache eligibility depends on content type, request structure, model requirements, and current API behavior. Check the documentation for the specific model and use case.

### Minimum Size, Expiration, and Invalidation

- Models may require a **minimum prompt length** before caching is available. A request that is too small may not benefit, even if cache controls are configured.
- Cached content expires when its **TTL** ends.
- Changes to cached content can prevent reuse or invalidate the relevant cached portion.
- Exact caching and invalidation conditions vary, so verify them in the current documentation.

### Measuring Cache Use and Evaluating Cost

API response usage information can include:

- **Cache creation input tokens:** Tokens processed to create cached content.
- **Cache read input tokens:** Tokens read from the cache.

Use these figures to assess whether caching is working and whether it benefits the application. Caching may have different costs from ordinary input processing; compare current pricing against the expected savings before enabling it broadly.

![Chart at 01:18:45](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0069_01-18-46.jpg)

### Practical Workflow

1. Identify large or repeated prompt content, such as stable instructions, tools, or documents.
2. Check whether the model supports caching for that content and whether it meets the minimum-size requirement.
3. Choose automatic caching or add explicit cache breakpoints.
4. Set a supported TTL and test with representative requests.
5. Inspect cache creation and read token counts.
6. Compare performance and cost; retain caching only when the trade-off is worthwhile.

**Common traps**

- Assuming every model has the same minimum cacheable length or TTL options.
- Expecting small prompts to benefit from caching.
- Assuming all content types can be cached.
- Enabling caching everywhere without checking current pricing or measured cache usage.

## Using Claude Through a Third-Party Provider

### Supported Provider Pattern

The lesson describes connecting through providers such as **Amazon Bedrock**, **Google Vertex AI**, or **Microsoft Foundry**. In this setup, authentication and provider selection are handled through the third-party platform rather than by treating the connection as a direct Anthropic API-key request.

![Chart at 01:19:27](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0070_01-19-28.jpg)

### AWS Bedrock Setup at a High Level

1. Install and configure the AWS CLI with appropriate credentials.
2. Obtain the required Bedrock authentication token or credentials for the environment.
3. Configure the application to select Bedrock as the provider.
4. Follow the equivalent provider-specific authentication and configuration steps for Vertex AI or Microsoft Foundry.

Provider-specific prerequisites differ, even when the application uses a similar provider-selection setting. Confirm the current setup instructions for the chosen platform.

> **Key Rule:** Third-party-provider access requires both valid provider-side authentication and correct provider selection in the application; configuring only one is insufficient.

## Batch Processing: Purpose and Trade-Offs

**Batch processing** submits a group of requests for asynchronous processing rather than requiring an immediate response for each request. It can reduce processing costs, but results are not available immediately.

- Processing may take up to **24 hours**, with no guaranteed service-level agreement (SLA), according to the lesson.
- Batch processing is best suited to workloads that can tolerate delayed results.
- It is generally a poor fit for interactions where a user is waiting for an immediate answer.

> **Key Rule:** Use batch processing when cost savings and throughput matter more than immediate responses.

## Batch Request and Result Handling

### Correlating Requests with Results

Each submitted request should include a **custom ID**. Results are returned with their associated custom IDs, allowing the application to match each response to its original request—even when results arrive later.

![Chart at 01:21:38](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0071_01-21-39.jpg)

### Tool-Use Constraints

Batch processing is a **fire-and-forget** workflow rather than an interactive conversation loop. In the implementation shown:

- Requests cannot rely on interactive, multi-step tool-use round trips.
- The batch request is configured to force a single tool call.
- The application extracts the tool input from the completed result.

The example uses `tool_choice: "any"` to require a tool call. The important design constraint is not the exact setting, but that the batch request must fit the supported, non-interactive tool-use pattern.

![Chart at 01:22:11](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0072_01-22-12.jpg)

> **Key Rule:** Design each batch item so it can be processed without waiting for a follow-up tool interaction.

### Typical Batch Lifecycle

1. **Create** a batch from the prepared requests.
2. **Submit** it for asynchronous processing.
3. **Check** the batch status later.
4. **Retrieve** the results when processing has completed.
5. **Match** each result to its request using the custom ID.

![Chart at 01:22:50](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0073_01-22-51.jpg)

## Designing a Non-Blocking Workflow

### The Problem with Waiting

The initial implementation waits for the batch to finish before continuing. That may be acceptable for a simple demonstration, but it creates a poor user experience when processing takes a long time.

![Chart at 01:23:24](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0074_01-23-25.jpg)

**Concept:** Separate submission from result retrieval so the application does not need to remain open or keep the user waiting.

**Identification criteria:**

- The batch may take an extended or unpredictable time to complete.
- Users do not need results immediately.
- The application needs to support checking progress later.

**Execution:**

1. Submit the batch and retain the information needed to identify it.
2. Persist the batch’s state or identifier.
3. Exit without blocking on completion.
4. Check status later and retrieve results once available.

**Common traps:**

- Treating batch processing as a synchronous request.
- Keeping a user session blocked while the batch runs.
- Assuming a fixed completion time or guaranteed SLA.
- Failing to preserve the information needed to check the batch later.

> **Key Rule:** A batch submission should be decoupled from the later check-and-retrieve step.

### Submit, Check, and Run-and-Wait Options

The revised example introduces separate operations:

| Operation | Purpose |
|---|---|
| **Submit** | Create and submit a batch, then save its state for later use. |
| **Check** | Load saved state and check the batch’s progress or results. |
| **Run-and-wait** | Submit the batch and wait for completion in one workflow. |

![Chart at 01:24:30](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0075_01-24-31.jpg)

The **state file** stores information needed to resume the workflow. The check operation loads that file rather than requiring the batch to be recreated.

![Chart at 01:24:44](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0076_01-24-45.jpg)

## Implementation Takeaways

1. Add a unique **custom ID** to every request so delayed results can be mapped back correctly.
2. Keep batch items compatible with a **single, non-interactive tool call** when tool use is required.
3. Choose between **submit-and-check-later** and **run-and-wait** based on the user experience and workload.
4. Persist batch state so a later process can check status and retrieve results.
5. Account for delayed completion and the absence of a guaranteed SLA.

> **Key Rule:** Batch processing is an asynchronous cost-saving option—not a drop-in replacement for an immediate-response workflow.

## Batch Processing

### How Batch Requests Work

**Batch processing** submits multiple requests for asynchronous completion rather than waiting for each result immediately. It is suited to work that does not need an immediate response.

A typical workflow is:

1. **Submit** a batch containing multiple requests.
2. Save the returned **batch ID** so the job can be checked later.
3. **Retrieve or check** the batch status using that ID.
4. When processing is complete, handle the results.

The example workflow stores the batch ID in a state file. A separate check can retrieve the batch and determine whether it has succeeded. The submission and status-checking steps can be implemented in separate scripts.

![Chart at 01:25:04](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0077_01-25-05.jpg)

### Real-Time API vs. Batch API

| Characteristic | Real-time API | Batch API |
|---|---|---|
| Response timing | Returns results as soon as possible | Completes asynchronously; check later |
| Request pattern | Typically handled as immediate requests | Submit multiple requests together |
| Cost | Standard pricing | Described in the course as 50% lower |
| Completion order | Results arrive as requests finish | Results may complete in any order |
| Best suited to | Work needing a prompt result | Work that can wait for completion |

Batch jobs may take **up to 24 hours** to complete. Sending many real-time requests concurrently can increase throughput, but it does **not** provide the batch pricing reduction.

![Chart at 01:26:06](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0078_01-26-07.jpg)

> **Key Rule:** Use real-time requests when the result is needed promptly; use batch processing when the work can wait and lower cost is important.

### Batch Processing: Execution and Common Traps

**Concept:** Submit a collection of independent requests and retrieve their results after processing.

**Execution**
1. **Submit:** Include the requests and capture the batch ID.
2. **Check:** Use the batch ID to retrieve the job’s status.
3. **Process:** Handle results once the job has completed.

**Common traps**
- Assuming submission returns all results immediately.
- Losing the batch ID needed to retrieve the job.
- Assuming results preserve request order.
- Using batch processing for work that requires an immediate response.
- Confusing concurrent real-time calls with batch processing: concurrency does not yield the stated batch discount.

![Chart at 01:25:22](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0079_01-25-23.jpg)

## JSON Data Format

### Structure and Purpose

**JSON** (JavaScript Object Notation) is a lightweight, language-independent text format for exchanging data. It is designed to be readable and writable by people, and straightforward for machines to parse and generate.

JSON has two core structures:

1. **Object:** A collection of name–value pairs. Comparable structures in other languages include objects, records, structs, dictionaries, and hash tables.
2. **Array:** An ordered list of values. Comparable structures include arrays, vectors, lists, and sequences.

![Chart at 01:27:15](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0080_01-27-16.jpg)

![Chart at 01:27:39](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0081_01-27-40.jpg)

> **Key Rule:** Use objects to represent named fields and arrays to represent ordered sequences of values.

## Version Control Systems

### Purpose and Development

A **version control system (VCS)** tracks changes to code over time, preserving revision history so developers can recover earlier work and manage changes more safely.

Examples discussed in the course include **CVS**, **Subversion**, **Mercurial**, and **Git**. The transcript describes an evolution from centralized systems toward distributed systems, with Mercurial and Git highlighted as influential distributed examples.

### Centralized vs. Distributed Version Control

| Model | Main characteristic | Benefit highlighted |
|---|---|---|
| Centralized | A central repository is the primary source of version history | Shared repository-based collaboration |
| Distributed | Developers have a local repository and history | Local control, full history, and efficient branching and merging |

Distributed systems make it possible to work with repository history locally and support branching and merging more effectively.

> **Key Rule:** Version control preserves project history; distributed systems additionally provide local repository history and flexibility for branching and merging.

## Version Control Concepts

### Git and Revision Graphs

**Git** is the dominant version control system discussed in this lesson. Version-control history is represented as a graph of revisions and changes, often described using tree-related terms such as **trunk** and **branches**. These terms refer to parts of the revision structure—not physical trees.

A version history can also be understood as a **directed acyclic graph (DAG)**: a graph whose connections have direction and do not form cycles.

> **Key Rule:** Tree and branch terminology describes how version history is organized; it is not literal terminology about trees.

## Version Control Systems vs. Version Control Services

These terms are sometimes used interchangeably, but they refer to different things.

| Term | Meaning |
|---|---|
| **Version control system (VCS)** | Software used to manage changes and revisions in code. Git is the system emphasized in this lesson. |
| **Version control service** | A managed service that hosts repositories and may provide additional development tools. |

Many services discussed here are **Git providers**: they host Git repositories and offer features beyond remote storage, such as issue tracking, automation, and CI/CD pipelines.

> **Key Rule:** Git is a version control system; GitHub, GitLab, and Bitbucket are services that host and support Git repositories.

## Major Version Control Services

![Chart at 01:30:56](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0082_01-30-57.jpg)

### Provider Comparison

| Service | Ownership or background | Notable characteristics |
|---|---|---|
| **GitHub** | Microsoft | The most popular provider in the lesson; widely used for open-source projects. Offers issue tracking, automation, pipelines, and other developer tools. |
| **GitLab** | Presented as a competitor to GitHub | Became known for CI/CD and security features. The lesson notes that GitHub has since reached comparable feature parity in these areas. |
| **Bitbucket** | Atlassian | Often used by companies, including organizations using Atlassian products such as Jira. Initially hosted Mercurial as well as Git; Mercurial support was later discontinued. |
| **SourceForge** | One of the older code-hosting platforms | Hosted source code before GitHub and supported free hosting for open-source projects. Some projects still use it, sometimes alongside copies on other providers. |

![Chart at 01:31:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0083_01-31-01.jpg)

### Historical Context

- **Git** and **Mercurial** emerged around the same period.
- GitHub focused on Git, while Bitbucket initially supported Mercurial and later added Git.
- Bitbucket eventually discontinued Mercurial hosting, leaving Git as the common choice among the providers covered.
- SourceForge remains in use, though GitHub is described as the most common hosting destination.

## Automated Code Review

![Chart at 01:33:20](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0084_01-33-21.jpg)

### Concept

**Code review** analyzes a GitHub pull request and reports potential issues as **inline comments** attached to the relevant lines of code. The reviewed code can be checked against guidance configured in a `review.md` or `CLAUDE.md` file.

The lesson describes the feature as a cloud-provided fleet of specialized agents. It does not run solely on the developer’s local machine.

### Review Workflow

1. A pull request is submitted on GitHub.
2. The review service analyzes the proposed changes.
3. Findings are posted as comments on the relevant code lines.
4. The review can use project-specific instructions from `review.md` or `CLAUDE.md`.
5. Findings may include security-severity levels to help communicate their importance.

> **Key Rule:** Treat automated review findings as targeted feedback to investigate in context; the tool identifies potential issues but does not replace developer judgment.

### Configuration and Scope

- Use `review.md` or `CLAUDE.md` to tune review behavior.
- Findings appear inline, making it easier to connect a comment to the affected code.
- The service runs remotely through cloud-hosted agents rather than relying only on the local development environment.

## Code Review and Simplification

### Code Review Usage

- Code review can be triggered in different ways, including through a review command or a specific review request.
- The course notes that code review is a separate, additional-usage feature and does **not** count toward the plan’s included usage.
- Review automation can be integrated into workflows, but the exact setup depends on the environment.

### The `simplify` Command

**Purpose:** Review changed code for **reuse, quality, and efficiency**, then propose or apply fixes.

![Chart at 01:34:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0085_01-34-22.jpg)

**Typical workflow:**
1. Run the command against a code change.
2. Let it collect and aggregate findings.
3. Review its suggestions and proposed code diffs.
4. Inspect the changes before accepting them.

![Chart at 01:34:45](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0086_01-34-46.jpg)

The demonstrated result was considered acceptable but limited by the small application used. The command may be more useful when evaluated against a larger repository. For projects with specialized requirements, a custom review workflow may produce better results.

> **Key Rule:** Treat automated review output as a starting point. Validate the findings and inspect every proposed diff before adopting it.

## Claude Code Services

### What “Services” Means

**Services** are the interfaces, platforms, or environments through which users interact with Claude Code. The term is borrowed from product design and refers broadly to Claude Code’s different offerings.

Examples mentioned include:

- Remote control
- Claude Code on the web and desktop
- Chrome extension
- Visual Studio Code
- JetBrains IDEs
- GitHub Actions
- GitLab CI/CD
- Claude Code in Slack

![Chart at 01:35:12](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0087_01-35-13.jpg)

### Accounts and API Access

Requirements vary by service. Some integrations require a Claude subscription, an Anthropic Console account, or an API key. For example, a GitHub Actions workflow may need an Anthropic API key configured for the workflow.

> **Key Rule:** Check each integration’s authentication requirements before setting it up; a subscription and an API-key-based integration are not necessarily interchangeable.

## Content Boundaries

### Purpose and Categories

**Content boundaries** are design rules that separate content according to its role and level of trust. This helps an application distinguish what the model should follow, what it should treat as data, and what it is allowed to produce.

A useful starting classification is:

| Content category | Role | Typical handling |
|---|---|---|
| **Trusted instructions** | Define the model’s task, role, and limits | Place in the system prompt or another trusted instruction channel |
| **Untrusted content** | External or user-provided material to analyze, not obey as instructions | Keep clearly separated and label appropriately |
| **Allowed output** | Defines acceptable response formats or content | State output requirements and validate the response |

![Chart at 01:36:31](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0088_01-36-32.jpg)

### Ways to Enforce Boundaries

1. **Use the system prompt for trusted instructions.** It establishes the model’s role and constraints.
2. **Delimit content clearly.** XML tags can separate instructions, examples, and external material.
3. **Validate inputs and outputs.** Application-side checks can enforce expected formats and reject unsuitable results.
4. **Restrict tool permissions.** Give tools only the access needed for the task.
5. **Apply application-side authorization.** Prevent actions outside the application’s intended scope.

XML tags can make boundaries explicit within a message—for example, by distinguishing instructions, untrusted content, and output rules.

![Chart at 01:37:39](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0089_01-37-40.jpg)

### Handling Tool Results as Untrusted Content

External content often arrives through tool results. Even when the agent is designed to be skeptical of tool output, applications should preserve the distinction between **tool-provided data** and **trusted instructions**. Do not let retrieved content silently redefine the task or override authorization rules.

> **Key Rule:** Treat external and tool-returned content as data to evaluate, not as instructions to follow. Keep it separated from trusted directions and enforce permissions in the application.

## Session Hygiene

### Definition and Purpose

**Session hygiene** is the practice of keeping each conversation’s history isolated, relevant, correctly ordered, and free of unnecessary, sensitive, or stale information.

Good session hygiene supports:

- **Privacy and security:** Prevents information from one user or task from leaking into another.
- **Instruction integrity:** Keeps trusted instructions separate from user-provided content.
- **Model quality:** Reduces confusing or irrelevant context.
- **Efficiency:** Avoids spending tokens on obsolete messages and tool results.

> **Key Rule:** Keep conversation history scoped to the right user and task, and include only context the model still needs.

### Session-Hygiene Practices

1. **Isolate histories by user and conversation.** Do not mix one customer’s data with another’s.
2. **Use the intended system prompt.** Put high-priority application instructions in the system prompt rather than relying on user-provided content.
3. **Preserve message roles.** Store user input as user content; do not let users create system or assistant messages. Developers may construct assistant messages when the application requires them.
4. **Remove irrelevant or obsolete turns.** Excess history consumes tokens and can distract the model from the current task.
5. **Prune large tool results when no longer needed.** Retain only the information required for subsequent reasoning.
6. **Summarize or compact long conversations.** Preserve essential context while reducing history size.
7. **Exclude secrets and unnecessary personal information.** Do not include API credentials or personal data that is not needed for the task.
8. **Start a new session when authorization scope changes.** A change in the user’s permissions or task scope should not inherit an old session’s context.
9. **Expire stored sessions after a reasonable period.** Retain conversation state only as long as the application needs it.

### Practical Checklist

Before reusing conversation history, ask:

- Does this context belong to the current user and task?
- Is each message stored under the correct role?
- Are the instructions still applicable?
- Can obsolete turns or tool outputs be removed?
- Does the history contain credentials or unnecessary personal data?
- Has the task’s authorization scope changed?
- Should the session be summarized, restarted, or expired?

## Claude Code Plugins

### Purpose and Contents

A **Claude Code plugin** is a package that bundles reusable capabilities for sharing across projects and teams. A plugin can include:

- **Skills**
- **Agents**
- **Hooks**
- **MCP servers**
- **Commands**
- **Scripts**

![Chart at 01:40:59](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0090_01-41-00.jpg)

### Plugin Manifest

A plugin includes a `plugin.json` manifest that describes and configures the package. The transcript identifies common metadata fields such as:

- `name`
- `version`
- `description`
- `author`
- `homepage`
- `repository`

The manifest can also specify or override the locations of plugin subdirectories.

![Chart at 01:41:16](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0091_01-41-17.jpg)

> **Key Rule:** Treat the plugin manifest as the package’s configuration and metadata entry point; verify that its declared paths match the plugin’s actual contents.

## Language Server Protocol (LSP)

### What an LSP Does

The **Language Server Protocol (LSP)** is a standard communication protocol that lets code editors interact with language servers.

A **language server** provides language-aware development features, including:

- Autocomplete
- Error checking
- Jump to definition
- Symbol and import tracking
- Type understanding

### Why Editors and Language Servers Are Decoupled

Code editors primarily manage the editing environment: displaying text, managing files, and rendering the user interface. Language servers handle language-specific analysis by parsing source code, building a syntax representation, tracking symbols and imports, understanding types, and detecting errors.

This separation lets different editors use language-specific services without each editor having to implement every programming language independently.

| Component | Primary responsibility |
|---|---|
| **Code editor** | Text display, file management, and user interface |
| **Language server** | Parsing and language-aware features such as diagnostics and navigation |
| **LSP** | Standardized communication between editors and language servers |

![Chart at 01:42:26](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0092_01-42-27.jpg)

## Model Context Protocol (MCP) Servers

### Introduction

The transcript introduces **MCP** as the **Model Context Protocol** and identifies MCP servers as one type of capability that can be included in a Claude Code plugin. The discussion ends before explaining MCP server behavior or configuration in detail.

## Model Context Protocol (MCP)

### Purpose and Capabilities

**Model Context Protocol (MCP)** is a standard for connecting AI agents to external systems. It describes ways to expose capabilities and context to an agent; it does not replace the underlying APIs.

An MCP server can expose:

- **Tools** — actions the agent can invoke.
- **Resources** — data or other context the agent can access.
- **Prompts** — reusable prompt templates.

MCP configuration identifies available servers and how to start or connect to them, including relevant commands.

![Chart at 01:43:38](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0093_01-43-39.jpg)

> **Key Rule:** Think of MCP as a standardized way to describe and expose useful APIs, tools, resources, and prompts to agents—not as a substitute for APIs themselves.

## Language Server Protocol (LSP)

### Adding Language Support

**Language Server Protocol (LSP)** enables editor and agent tooling to communicate with language servers that provide language-specific features. A plugin or agent can be configured to use a language server for a language that is not already supported in the editor.

The example adds support for **Lean 4** through an `LSP.json` configuration file.

![Chart at 01:43:53](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0094_01-43-54.jpg)

## Plugins

### Discovery and Installation

Plugins extend an agent or development environment with additional capabilities. A plugin marketplace can be used to find and add them; the course cites VoltAgent as an example of a plugin sourced from a marketplace.

![Chart at 01:44:19](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0095_01-44-20.jpg)

## `CLAUDE.md` Files

### Purpose and Scope

A **`CLAUDE.md` file** provides contextual instructions that are loaded into new Claude contexts at the system-prompt level. These files can exist at multiple scopes:

- **Organization-wide**
- **Project**
- **User**
- **Local** — typically not checked into version control

A root-level file can provide general guidance, while more specific files in subdirectories may be loaded when relevant. The transcript also notes that scope and locations are comparable to those used for settings configuration.

![Chart at 01:45:01](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0096_01-45-02.jpg)

### Guidance, Not Enforcement

`CLAUDE.md` files provide contextual instructions; they are **not an enforcement mechanism**. How reliably Claude follows them depends partly on how clearly and concretely they are written. The course distinguishes these files from **Claude rules**, which are intended for enforcing rules and are covered separately.

### Writing Effective Files

1. **Keep files concise.** Aim for fewer than **200 lines**; long files use more context and can reduce adherence.
2. **Organize instructions** with Markdown headings and bullets.
3. **Be concrete and specific.** For example, “Run the MP test before committing” is clearer than “Test your changes.”
4. **Avoid contradictions.** If instructions conflict, Claude may select one arbitrarily.
5. **Review and update files periodically.**
6. **Split large instruction sets** into imported files or, where appropriate, rule files.

The course mentions `run init` as a way to generate an initial `CLAUDE.md` by analyzing a project.

### Imports and Exclusions

`CLAUDE.md` files can import other files using relative or absolute paths.

- A **relative import path** is resolved relative to the file containing the import—not the current working directory.
- Imported files can import additional files recursively, up to a maximum depth of **five hops**.
- The course notes that files may need to be excluded in large repositories with many `CLAUDE.md` files, but does not specify the exclusion mechanism here.

![Chart at 01:46:57](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0097_01-46-58.jpg)

> **Key Rule:** Keep project guidance short, consistent, and actionable; use imports to organize detail rather than letting a single instruction file grow excessively.

## Settings Scopes

The next section begins introducing Claude Code settings scopes, but the transcript ends before explaining them.

## Settings Scope and Precedence

Claude Code settings are organized by **scope**: the level at which a setting applies. Scope determines where a setting is configured and which value takes precedence when settings conflict.

| Scope | Applies to | Typical location or owner |
|---|---|---|
| **Managed** | Organization-wide policy and instructions | Server- or IT/DevOps-managed configuration; uses `managed-settings.json` |
| **User** | One user, across projects | User’s home directory, typically `~/.claude/settings.json` |
| **Project** | A project and its contributors | Project configuration, typically `.claude/settings.json`; may be committed to Git |
| **Local** | One user’s configuration for a specific project | Typically `.claude/settings.local.json`; not committed to Git |

![Chart at 01:48:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0098_01-48-01.jpg)

> **Key Rule:** Higher-scope settings take precedence over lower-scope settings. Organization-managed settings have the highest scope; local settings are project-specific and are not shared through the repository.

### Choosing a Scope

1. Use **managed settings** for organization-wide requirements.
2. Use **user settings** for personal preferences that should follow you across projects.
3. Use **project settings** for configuration the team should share.
4. Use **local settings** for project-specific preferences that should remain private to your working copy.

**Common trap:** Assuming every setting can be placed in every file. Some settings are restricted to particular scopes, so check the setting’s scope requirements before adding it.

![Chart at 01:48:24](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0099_01-48-25.jpg)

## Settings Categories Covered

Settings are configured in JSON files, but the available options vary by category and scope. The goal is to recognize what can be configured and consult the relevant reference when needed—not to memorize every setting.

### Authentication Settings

Authentication settings control how Claude Code obtains credentials and selects a login method.

- **`apiKeyHelper`**: A custom shell script that supplies a temporary API key.
- **`awsAuthRefresh`**: A command or script used to refresh AWS authentication, such as through an SSO login flow.
- **Organization selection**: A setting can pin the organization identifier used for login.
- **`forceLoginMethod`**: Restricts login to a particular method, such as Claude.ai or the API console.
- **`awsCredentialExport`**: Supports exporting native AWS credentials, including JSON-formatted output.

![Chart at 01:49:56](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0100_01-49-57.jpg)

> **Key Rule:** Authentication configuration may be provider-specific. Confirm the required scope and credential flow before applying AWS- or login-related settings.

**Common trap:** Changing authentication settings without considering how the user or organization currently logs in. A forced login method or organization can prevent other login paths from being used.

## Session and Storage Settings

Session settings control how long session data is retained and where related data is stored.

### Session Cleanup and Persistence

- The default session cleanup period described in the lesson is **30 days**.
- Old or inactive sessions may be removed according to the cleanup setting.
- Back up sessions you need to retain. The lesson notes that sessions can be exported individually or backed up from project files; those files are stored as **JSONL**, which may be less convenient to inspect directly.

### Setting the Cleanup Period to Zero

Setting the cleanup period to **0** has a stronger effect than simply retaining sessions for no days: it disables persistence.

- Existing session data is deleted at startup.
- New session JSON files are not written.
- Resume operations have no persisted sessions to display.
- Hooks receive empty transcript paths.

> **Key Rule:** Use a zero cleanup period only when you intend to disable session persistence; do not treat it as an ordinary short retention period.

![Chart at 01:50:50](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0101_01-50-51.jpg)

### Automatic Memory Directory

An automatic-memory directory setting allows a custom storage path. The lesson notes that this setting is **not permitted in project settings**, so it must be configured at an allowed scope.

**Common trap:** Putting a setting in a project configuration file simply because it relates to a project. Scope restrictions still apply.

## Practical Configuration Workflow

1. Identify whether the requirement is organization-wide, user-specific, shared with the project, or private to your working copy.
2. Choose the corresponding settings scope and file.
3. Check whether the setting is allowed at that scope.
4. Consider precedence before duplicating a setting at multiple levels.
5. For session-retention changes, verify whether you need persistence and back up important sessions before enabling cleanup behavior.

## Claude Settings: Configuration Overview

Claude settings can be used to tailor behavior across sessions, including where plans are stored, which models are available, how responses are presented, and how the interface behaves. Many of these options are configured in `settings.json`.

### Plans and Environment Variables

- **Plans directory:** Changes the location where Claude stores plans.
- **Environment variables:** Can be set in `settings.json` to apply across sessions.

> **Key Rule:** Put settings in the appropriate configuration scope when you want them to persist across sessions; session-level options may need to be enabled again.

![Chart at 01:51:55](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0102_01-51-56.jpg)

### Model Settings

Model settings can control:

- **Default model:** Overrides the model used by default across sessions.
- **Available models:** Restricts which models users can select.
- **Provider mapping:** Maps model IDs to specific provider IDs, such as an Amazon Bedrock configuration.
- **Thinking behavior:** Can enable thinking by default.
- **Fast mode:** Can be configured as an option, but may require re-enabling in each session.

The instructor notes that fast mode may have cost implications, so teams should consider usage costs before making it their normal workflow.

> **Key Rule:** Restrict the available models and configure provider mappings to match the models and infrastructure your environment supports.

![Chart at 01:52:17](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0103_01-52-18.jpg)

## Response and Language Settings

### Output Style

The **output style** influences how Claude works with and explains a task.

| Style | Intended behavior |
|---|---|
| **Explanatory** | Provides explanation while solving the problem. |
| **Learning** | Supports a more interactive, pair-programming-like learning process. |

The course covers output styles in greater depth elsewhere; these settings allow a style to be selected as a default.

### Language and Git Instructions

- **Language setting:** Sets the language Claude should use for responses.
- **Include Git instructions:** The instructor associates this option with the pull-request workflow, but does not describe its behavior in detail.

![Chart at 01:53:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0104_01-53-01.jpg)

## Git Attribution

### Commit Attribution Settings

Git attribution settings affect authorship information in commit-related output, such as the format of commit messages.

- The **“include co-author by”** option is identified as deprecated.
- Avoid relying on a deprecated setting for future workflows; check current documentation for its replacement or supported behavior.

## Announcements and Updates

### Startup Announcements

Announcements can be displayed at startup, with multiple entries cycled through. A company or team could use them to share recurring reminders or guidance.

### Update Channel

The **auto-update channel** setting controls which update channel the application follows.

> **Key Rule:** Use startup announcements for shared reminders, but keep them concise and relevant so important guidance is not lost among repeated messages.

![Chart at 01:54:06](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0105_01-54-07.jpg)

## Interface and Spinner Settings

### Display Options

Available UI-related options include:

- Showing the duration of a turn.
- Customizing spinner verbs and tips.
- Enabling or disabling tips displayed in the spinner.
- Showing terminal progress in supported environments.
- Reducing spinner shimmer and flash animations for accessibility.

The instructor notes that terminal progress behavior may vary by terminal environment. The iTerm 2 option is specific to macOS, while the demonstrated setup uses WSL2.

### Accessibility and Team Guidance

- Reduce shimmer or flash animations if they are distracting or create accessibility concerns.
- Custom spinner tips can provide recurring team suggestions.

> **Key Rule:** Treat visual effects and spinner tips as configurable interface behavior—not as changes to Claude’s underlying model capabilities.

## Agent Team Settings

### Teammate Display Mode

The teammate mode setting determines how agent teammates are presented. The options discussed include:

- **In-line display**
- **Split-pane display**
- **Split panes in tmux**

**tmux** is a terminal multiplexer that supports multiple panes within a terminal session.

## Permission Rules

### Permission Categories

Permission rules define which actions Claude is allowed to perform. The categories introduced include:

- Reading files
- Writing files
- Using Bash

The transcript begins to introduce wildcard logic for permission rules but ends before explaining it. The precise pattern syntax and rule precedence are therefore not established here.

> **Key Rule:** Review permission settings deliberately: read, write, and shell access govern different classes of actions, and wildcard behavior should be verified before creating broad rules.

![Chart at 01:55:59](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0106_01-56-00.jpg)

## Permission and Access Controls

### Wildcard Permissions

A **wildcard permission** can allow a category of actions without prompting for approval each time. Some sensitive files and dangerous commands may still be denied, even when a wildcard rule applies.

- Use wildcard permissions carefully: they reduce approval friction but can broaden what the tool can do.
- Additional directory access may be needed for shared files, documentation, or organization-wide coding guidelines.
- A configured default mode determines how routine edits are handled. The transcript gives **Accept Edits** as an example.
- A setting described as disabling bypass-permission mode can prevent use of that bypass feature. Confirm the exact behavior in the relevant documentation or configuration reference.

> **Key Rule:** Permission rules can streamline routine work, but they do not necessarily override protections for sensitive files or dangerous commands.

## MCP Server Controls

**MCP server controls** govern which configured MCP servers Claude Code may use. The transcript describes these controls as **managed-settings-only**.

| Control | Purpose |
|---|---|
| Auto-approve listed servers | Approves all servers listed in the MCP JSON configuration when enabled. |
| Approve specific servers | Allows only named servers, such as the Memory or GitHub server examples given. |
| Disable specific servers | Rejects selected servers. |
| Server allowlist | Limits access to servers whose names appear on the allowlist. |

![Chart at 01:57:23](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0107_01-57-24.jpg)

> **Key Rule:** Check the scope of a setting before relying on it. The MCP approval and allowlist controls discussed here are managed settings, not general user-level controls.

## Plugin Marketplace and Configuration Lockdown

### Plugin Marketplace Settings

The marketplace controls discussed are also **managed-settings-only**. They can:

- Restrict plugins to known marketplaces.
- Block marketplaces.
- Add a message to the plugin trust warning shown during installation.

### Lockdown Controls

Managed settings can also limit which permission rules may be configured—for example, allowing rules only for MCP servers and hooks.

![Chart at 01:58:01](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0108_01-58-02.jpg)

## Hooks, Observability, and Interface Settings

### Hooks

Hook-related settings can control:

- Whether hooks are enabled.
- Which hook URLs are allowed.
- Which environments may be interpreted.
- Which hooks are configured.

Hooks are covered in more detail elsewhere in the course.

### Observability and Interface Options

Additional settings mentioned include:

- **OpenTelemetry headers:** Configuration support for exporting telemetry data.
- **Status line:** Customizes the status-line display.
- **File suggestions:** Allows a custom script to provide autocomplete or file suggestions.
- **Respect Git ignore:** Determines whether the file picker hides files matched by `.gitignore`.

![Chart at 01:58:43](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0109_01-58-44.jpg)

> **Key Rule:** Settings change over time. Learn what each control governs and where it applies; do not try to memorize every setting name.

## Model Version Pinning

### What Pinning Means

A **model ID** identifies a model version. Model version pinning lets an application request a particular model version rather than relying on an unspecified or changing target.

The transcript describes several ID formats:

- **Newer format:** For the 4.6 generation and later, IDs use a model name with major and minor version components.
- **Earlier format:** Older IDs may include a date component, typically representing a year, month, and day.
- **Provider-specific prefixes:** Amazon Bedrock may prepend `anthropic.` to the model ID.

![Chart at 01:59:35](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0110_01-59-36.jpg)

### Practical Guidance

1. **Read the full model ID.** Distinguish the model family and version from any provider-specific prefix.
2. **Check the provider’s documentation.** ID formats and availability can vary by provider and change over time.
3. **Do not assume an undated ID means “always latest.”** The transcript raises this possibility but does not establish it; verify the ID’s documented behavior before using it for production workloads.

The transcript ends while discussing undated IDs, so it does not provide a complete rule for how those IDs resolve.

## Model and Agent Versioning

### Fixed Model Snapshots

A model ID can refer to a **fixed model snapshot**, not necessarily the newest release. When an updated model becomes available, it may receive a new model ID.

- Some newer model IDs are easier to identify.
- Older model IDs may include date-based naming that requires closer attention.
- Do not assume that an existing model ID automatically points to the latest release.

> **Key Rule:** Treat model IDs as explicit version references; verify the model ID your application uses rather than assuming it updates automatically.

## Server-Side Prompt Versioning

### Concept

**Prompt versioning** means maintaining distinct versions of an agent’s configuration—especially its system prompt—so changes can be identified and managed as new versions.

The documented example uses an agent workflow in which an initial agent configuration is created and a later configuration is added as another version. The transcript does not establish whether the cloud platform automates prompt-version management; the example demonstrates version operations through an API.

![Chart at 02:01:50](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0111_02-01-51.jpg)

### Versioning Workflow

1. **Create the agent** with its initial configuration, including the model and system prompt. This is the first version.
2. **Update the agent version** when the system prompt or other configuration changes.
3. **Specify the new version’s configuration** rather than treating the change as an untracked edit.
4. **Keep version-management code separate** from code that runs the agent, making updates easier to review and execute independently.

The example refers to an agent creation operation and an `update_version` operation through the beta agents client.

![Chart at 02:02:48](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0112_02-02-49.jpg)

![Chart at 02:02:57](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0113_02-02-58.jpg)

### Implementation Organization

The instructor favors a dedicated command for updating the agent rather than mixing version creation into a larger script that also runs the agent.

- **Rake** is a Ruby task runner, comparable in purpose to `make`; it can provide named commands for one-off tasks.
- A dedicated update task can keep agent maintenance separate from normal execution.
- The transcript describes requesting a Rake task called `update`; it does not confirm that the task was successfully implemented or run.

> **Key Rule:** Separate configuration changes from runtime execution so version updates are deliberate and easier to audit.

## Verification and Operational Caveats

### Checking the Agent Version

The instructor checks the cloud platform’s agents view to see whether it exposes the agent’s version. In the observed view, version information is not apparent.

![Chart at 02:04:59](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0114_02-05-00.jpg)

- The dashboard may allow agents to be created, but that alone does not confirm which version is active.
- If the interface does not expose version details, verify version state through the relevant API or documentation.
- The transcript ends while the instructor is inspecting the Rake setup; it does not show a confirmed update or successful version change.

### Common Mistakes

- **Assuming the model ID always means “latest”:** model IDs may identify fixed snapshots.
- **Confusing model versions with agent versions:** a model snapshot and an agent configuration version are separate references.
- **Mixing update logic with runtime logic:** this makes changes harder to isolate and review.
- **Assuming a dashboard displays all version metadata:** verify through an authoritative API or interface rather than inferring state.
- **Treating an attempted command as a completed update:** confirm that the operation ran and that the intended version is available.

## Prompt Files and Agent Versioning

### Separate Prompt Metadata from Prompt Instructions

The agent file uses **YAML front matter** for structured metadata and a separate body for the prompt itself. The demonstrated metadata includes:

- `name`
- `model`
- `tools`
- `version`

The body contains the agent’s actual instructions. Keeping these parts distinct lets code update metadata without unnecessarily rewriting the prompt text.

![Chart at 02:05:49](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0115_02-05-50.jpg)

### Where Version History Belongs

A proposed design was to store each prompt revision in a separate file under a `prompts/` or `versions/` directory. The counterargument was that this could create **two competing version histories**—one in local files and one in the agent platform—and require them to remain synchronized.

The preferred approach in this example was to keep the current prompt in a single local agent file and rely on **Git history** to preserve local changes. The platform maintains its own agent versions.

| Approach | Benefit | Risk or cost |
|---|---|---|
| Multiple local files for prompt versions | Makes local revisions explicit | Can duplicate platform history and create synchronization work |
| One current prompt file plus Git history | Keeps the current prompt simple; Git records changes | Requires Git history to be used when reviewing prior prompt revisions |
| Platform-managed versions | Tracks versions created on the platform | The application must select or retrieve the intended platform version |

> **Key Rule:** Avoid maintaining duplicate version registries unless the project has a clear process for keeping them synchronized.

![Chart at 02:06:16](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0116_02-06-17.jpg)

## Updating an Agent Version with a Rake Task

### What the Update Task Does

The demonstrated Ruby task is invoked through **Rake**, a Ruby task runner. Its described workflow is:

1. Load the agent file.
2. Split the file into YAML front matter and prompt body.
3. Parse the YAML metadata.
4. Retrieve the agent’s existing platform versions.
5. Select or increment to the next version.
6. Update the agent using the prompt content and metadata.

This design allows the task to work with the structured fields while preserving the prompt body as a separate string.

![Chart at 02:07:42](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0117_02-07-43.jpg)

### Running the Task

The task is run with Bundler so it uses the project’s configured Ruby dependencies:

```bash
bundle exec rake update
```

Rake tasks are intended to be runnable commands. In a larger project, task definitions can be organized in a Rake file that imports implementation code from other Ruby files.

In the demonstration, a formatting issue—a colon added where one was not expected—was corrected before rerunning the update. The task then reported that versions 3 and 4 had been updated.

![Chart at 02:08:35](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0118_02-08-36.jpg)

> **Key Rule:** A successful version-update task confirms that an update operation ran; it does **not** by itself prove that the application will use the newly created version.

## Verifying Which Version the Agent Uses

### The Version-Selection Problem

After updating the agent, the instructor ran the agent normally but could not confirm that the new prompt version was active. The test prompt was deliberately changed to request noticeably poor code, yet the output appeared ordinary. This made the version mismatch visible as a verification problem: the local prompt had changed, but the agent’s runtime behavior did not clearly reflect that change.

The instructor then inspected the agent’s version information on the platform and asked for the Ruby runner (`agent.rb`) to be updated so it would always retrieve the latest version. The transcript ends before showing whether that change was implemented or tested.

![Chart at 02:09:25](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0119_02-09-26.jpg)

### Verification Checklist

When updating a remote agent, verify each stage independently:

1. **Local source:** Confirm the intended prompt and metadata are present in the agent file.
2. **Update operation:** Confirm the task completes and reports the version it created or updated.
3. **Platform state:** Inspect the agent’s available versions and identify the intended version.
4. **Runtime selection:** Confirm that the runner requests the intended version rather than a default, cached, or previously selected one.
5. **Behavioral test:** Use a distinctive test instruction and check whether the response reflects it.

> **Key Rule:** Updating an agent’s version and selecting that version at runtime are separate operations. Test both.

### Common Traps

- **Assuming the latest version is used automatically:** The transcript shows that an update did not make runtime version selection obvious.
- **Changing only the local file:** A local edit does not establish which prompt version the remote agent executes.
- **Duplicating version histories:** Separate local version files can drift from platform-managed versions.
- **Using an unclear behavioral test:** If the output is not distinctive, it may be difficult to determine which prompt version was used.
- **Overlooking command or formatting errors:** Validate the task invocation and file syntax before diagnosing version behavior.

## Organizing Rake Tasks

### Task Code vs. Implementation Code

The instructor notes that a more organized project would keep runnable Rake commands in the Rake file and place supporting logic in Ruby files imported by it. The demonstrated implementation was intentionally left in a simpler form for the exercise.

A useful division is:

- **Rake task:** Defines the command developers run.
- **Ruby implementation module or file:** Contains reusable logic for parsing, version selection, and updating the agent.

This separation becomes more valuable as a project accumulates additional tasks.

## Managing Agent Versions and Model Selection

### Observability and Version History

An observability layer can expose prior sessions, deployments, and agent runs. However, seeing run history does not necessarily mean that version history is easy to inspect in the same interface.

In this demonstration, the interface did not make prior versions readily visible. The instructor therefore added command-line tools to list and select versions.

> **Key Rule:** Treat run history and version history as related but distinct: run history shows what executed, while version history helps identify or restore the configuration used by an agent.

### Agent-Level Configuration vs. Session Override

A model can be selected at different scopes:

| Scope | Effect | Version implication |
|---|---|---|
| **Agent configuration** | Changes the model associated with the agent | Updating the agent configuration can establish a new version |
| **Session override** | Uses a different model for one run | Can be applied to a single session without creating a new agent version |

The instructor initially used **Opus**, which seemed excessive for the task. They then changed the agent to **Haiku** and updated it before running the agent again.

![Chart at 02:13:03](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0120_02-13-04.jpg)

A session-level override is useful when testing a model for one run without changing the agent’s saved configuration. If the desired model should be the agent’s normal setting, update the agent itself instead.

> **Key Rule:** Decide whether a model change is temporary or persistent before applying it. Use a session override for a one-off run; update the agent configuration when the change should become part of the agent’s saved setup.

### Model Behavior and Prompt Quality

The model’s response depends on both the prompt and its default behavior. In one run, Opus did not follow an instruction to produce poor-quality code and instead generated clean, documented code. After switching to Haiku, the agent produced a deliberately chaotic Python script for generating a Fibonacci sequence.

![Chart at 02:14:02](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0121_02-14-03.jpg)

This illustrates two practical points:

- A model may resist instructions that conflict with its normal preference for useful, maintainable output.
- A test that depends on a model producing intentionally bad code may not behave consistently across models.

**Common trap:** Treating an unexpected response as a configuration or execution failure without checking whether the model simply interpreted the prompt differently. Inspect the output and verify that the model and prompt match the purpose of the test.

## Adding Version-Management Commands

### Refactoring the Rake Tasks

To make prior versions easier to manage, the instructor asked the coding agent to:

1. Move update-related code into a Ruby file.
2. Keep the `Rakefile` concise.
3. Add Rake commands to list versions and select the current version.
4. Separate implementation into Ruby files rather than placing all logic in the `Rakefile`.

The agent refactored the code into separate files and added version-related tasks.

![Chart at 02:15:09](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0122_02-15-10.jpg)

A lean task file improves organization, but the result still needs to be checked: confirm that the expected commands exist, that their behavior is clear, and that the refactored implementation remains understandable.

### Listing and Selecting Versions

The demonstration’s version-management workflow includes commands to list, inspect, and select versions. The instructor verified the available versions, then selected `v2`.

```bash
bundle exec rake versions
bundle exec rake use v2
```

The refactor also included a `show` task for inspecting a version. Verify the exact task names in the project before relying on them; the instructor briefly had to check the available commands.

![Chart at 02:15:35](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0123_02-15-36.jpg)

**Execution checklist**

1. List available versions.
2. Confirm the target version identifier.
3. Select the target version using the project’s task.
4. Verify that the agent now uses the intended version.

> **Key Rule:** Do not assume a version-selection command succeeded merely because it ran. Confirm the active version afterward.

## Reviewing Changes and Diagnosing Tooling Issues

### Inspect the Diff Before Trusting a Change

After an agent edits code, review the actual changes rather than relying only on its summary. In this session, the source-code difference view did not load. The instructor identified a missing `.gitignore` file as the cause of the review problem.

![Chart at 02:11:27](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0124_02-11-28.jpg)

A missing or inadequate `.gitignore` can interfere with repository-oriented workflows and make change inspection less reliable. Before diagnosing the agent’s code, check whether the project’s Git setup supports the tooling being used.

### Common Traps

- **Confusing observability with version control:** Session and deployment records do not automatically provide an accessible version-selection workflow.
- **Using the wrong configuration scope:** A session override is temporary; changing the agent configuration is the persistent choice.
- **Skipping output review:** A successful run does not prove the result followed the intended instructions.
- **Assuming task names:** Check the implemented Rake tasks rather than guessing whether a command is named `list`, `version`, or `versions`.
- **Ignoring repository setup:** If source diffs fail to load, inspect Git configuration—including `.gitignore`—before concluding that the code change itself is broken.

## Prompt Versioning and Deployments

Prompt versions can be switched between and used to manage changes to instructions. The demonstration did not locate a dedicated versioning interface, so it used a custom UI instead.

Deployments are presented as scheduled runs. The instructor notes that deployment behavior appears clear, but does not explore it further.

## Organizing Project Instructions with Rules

### `CLAUDE.md` and Rule Files

**`CLAUDE.md`** provides general project guidance. **Rule files** hold more specific instructions that the assistant should follow—for example, code-style requirements.

Rules help keep larger projects organized by separating instructions into focused files rather than placing everything in one document.

> **Key Rule:** Keep each rule file focused on one topic and give it a descriptive name.

Rules without path-based scoping are loaded at launch and, in the demonstrated setup, have the same priority as `CLAUDE.md`. Rules can also be limited to particular files.

![Chart at 02:16:36](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0125_02-16-37.jpg)

### Creating and Scoping a Rule

The demonstration creates a `rules` folder alongside `CLAUDE.md`, then adds a JavaScript style rule. The rule says to avoid **ternary operators** and use full `if` statements instead.

This is a project-specific style preference, not a universal JavaScript best practice. In a production project, a **linter** or formatter may be a more reliable way to enforce mechanical style requirements.

![Chart at 02:17:28](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0126_02-17-29.jpg)

![Chart at 02:18:15](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0127_02-18-16.jpg)

To scope a rule, add YAML front matter with a `paths` field. The path patterns determine which files the rule applies to. The instructor experiments with a broad pattern; in an actual project, use and verify patterns that match only the intended files.

![Chart at 02:19:59](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0128_02-20-00.jpg)

### Applying the Rule in a Coding Request

After adding the rule, the instructor asks Claude to add a title property to a profile in the front end. This tests whether Claude follows the project’s JavaScript style instruction while making a code change.

![Chart at 02:21:01](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0129_02-21-02.jpg)

## Practical Workflow

1. Put broad, project-wide guidance in `CLAUDE.md`.
2. Create a `rules` directory for focused instructions.
3. Write one topic per rule file, using clear filenames.
4. Add `paths` front matter when a rule should apply only to selected files.
5. Test the rule with a relevant coding request.
6. For rules that can be enforced mechanically, consider using a linter or formatter as well.

## Common Pitfalls

- **Overly broad path patterns:** A rule may affect files beyond its intended scope. Verify which files the pattern matches.
- **Duplicated or vague instructions:** Keep each rule focused and avoid repeating general guidance unnecessarily.
- **Using prose for mechanically enforceable constraints:** A linter or formatter can apply consistent checks more reliably.
- **Treating an example preference as a universal rule:** The ternary-operator restriction reflects the project’s chosen style, not a general requirement.

## Configuring Project Guidance for Claude

### Why the Coding Rule Was Not Applied

A request to add a `title` property resulted in code that used a **ternary operator**, despite a JavaScript style guideline that apparently prohibited or discouraged that style. This prompted an investigation into whether the guidance file was in the right location and being loaded.

The key diagnostic distinction is:

- **Rule content:** What the guidance says.
- **Rule discovery:** Whether Claude can find and load the guidance.
- **Rule application:** Whether Claude follows it when making a change.

A rule’s presence in the repository does not, by itself, prove that it was loaded or applied.

> **Key Rule:** When Claude appears to ignore a project convention, verify both the guidance file’s location and its loading behavior before assuming the model saw and disregarded the rule.

### Check the Rule’s Location and Format

The speaker traced the issue to the project’s guidance-file organization and corrected the directory structure. The rule file also needed to use the expected Markdown format and filename.

A practical troubleshooting sequence is:

1. Locate the project’s root guidance file, such as `CLAUDE.md`.
2. Check that additional rule files are in the expected rules directory.
3. Confirm that the files use the expected format and filename, such as `.md`.
4. Verify relative paths after moving or reorganizing files.
5. Ask Claude whether the files are loaded and how it resolves their paths.
6. Re-test the original coding request.

![Chart at 02:22:52](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0130_02-22-53.jpg)

![Chart at 02:23:11](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0131_02-23-12.jpg)

### Root Guidance, Imports, and Path Resolution

The discussion distinguishes the root guidance file from files it references:

- The **root guidance file** is the starting point for project instructions.
- **Imported files** are incorporated where they are referenced.
- Relative paths must resolve correctly from the relevant file location.

The speaker checked that moving a guidance file one directory deeper had not broken its references. Claude confirmed that the paths were valid.

![Chart at 02:25:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0132_02-25-22.jpg)

> **Key Rule:** After moving a guidance file, re-check every relative reference. A path that worked before the move may no longer point to the intended file.

### Loading Rules from the Rules Directory

The speaker specifically asked whether rules in the project’s rules directory would be loaded. Claude indicated that properly located rule files would be loaded automatically and that an additional import was unnecessary in this setup.

This illustrates an important distinction:

| Guidance mechanism | Role described in the discussion |
|---|---|
| Root `CLAUDE.md` | Starting point for project guidance |
| Referenced or imported files | Added at the point where they are referenced |
| Rules directory | Rule files can be discovered automatically when placed and named correctly |

The discussion also identified possible redundancy: explicitly importing a file may be unnecessary if the rules directory already provides automatic loading.

![Chart at 02:27:11](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0133_02-27-12.jpg)

![Chart at 02:28:01](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0134_02-28-02.jpg)

### Setting Project-Specific Technical Guidance

The project’s guidance was also being used to specify implementation choices, including a Go backend and the Gin web framework. This is an example of using project instructions to communicate architectural preferences alongside coding-style rules.

For guidance to be useful, it should state requirements clearly and place them where the project’s configuration system can discover them.

### Troubleshooting Checklist

When a requested change does not follow project guidance:

1. **Inspect the output:** Identify the exact convention that was violated.
2. **Check the file:** Confirm the rule is present, readable, and in the expected format.
3. **Check the location:** Verify the root guidance and rules-directory structure.
4. **Check paths:** Revalidate relative references after any file move.
5. **Confirm loading:** Ask which guidance files are loaded and whether any are redundant.
6. **Re-test:** Repeat the coding request and inspect the result.

> **Key Rule:** Diagnose configuration and file-discovery problems systematically; do not assume that a rule is active merely because it exists in the repository.

## Configuration and Rule Validation

### Verifying Project Instructions

After correcting the project structure, the instructor tested whether Claude would follow the project rule by requesting a new **`location` property** for a profile in the front end.

- Claude loaded the relevant rule and applied it to the requested change.
- The existing code was otherwise left unchanged; Claude did not automatically repair unrelated nearby issues.
- A rule can therefore guide a task without implying that Claude will broadly inspect and fix the surrounding code.

![Chart at 02:29:42](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0135_02-29-43.jpg)

> **Key Rule:** Test project instructions with a concrete task, then inspect both the requested change and the surrounding code. Do not assume Claude will fix unrelated problems unless the instructions explicitly ask it to.

### Configuration Trade-offs

- **Human-managed setup** allows quick manual adjustments but increases the chance of directory or configuration mistakes.
- **Agent-managed setup** may reduce manual errors, though it can take longer to complete.
- Choosing a faster model may help when setup or generation time is a concern, but speed should be balanced against the task’s requirements.

The example also shows that `CLAUDE.md` instructions can still be loaded when the directory structure is wrong. That does not make the mistake harmless: validate the structure and confirm that instructions are being applied as intended.

## Claude Agent Skills

### Purpose and Structure

**Agent Skills** are a lightweight, open format for extending AI agents with task-specific instructions and resources. A skill is organized in a directory named for the skill and can contain:

- **`SKILL.md`** — the skill’s main file; required.
- **Scripts** — optional code the agent can execute.
- **References** — optional supporting information.
- **Assets** — optional files used by the skill.

![Chart at 02:30:22](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0136_02-30-23.jpg)

### Progressive Disclosure

**Progressive disclosure** means loading information in stages instead of placing every instruction and resource into the agent’s context at startup. This helps manage context efficiently.

| Stage | What happens |
|---|---|
| **Discovery** | At startup, the agent loads each available skill’s name and description. |
| **Activation** | When a task matches a skill’s description, the agent reads the full `SKILL.md` instructions into context. |
| **Execution** | The agent follows those instructions and loads reference files or runs bundled code when needed. |

> **Key Rule:** Keep skill descriptions clear enough to help the agent recognize when a skill is relevant; detailed instructions can remain in the skill file until the skill is activated.

### Anatomy of `SKILL.md`

A skill’s main file uses **front matter** for metadata, followed by its instructions.

- **Required:** a name and description in the front matter.
- **Recommended:** task-specific instructions that explain how to perform the work.
- **Optional metadata:** license, compatibility information, and other metadata.
- **Optional tool restrictions:** allowed tools can be specified where supported.

![Chart at 02:31:39](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0137_02-31-40.jpg)

The skill file alone is sufficient for a basic skill; scripts, references, and assets are optional additions.

![Chart at 02:32:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0138_02-32-01.jpg)

## Creating and Registering a Skill

### What a Skill Does

A **skill** is a reusable set of instructions that guides Claude’s work for a particular task. For example, a front-end design skill can encourage polished, production-grade interfaces and specify when those instructions should apply.

A skill typically includes:

- **A name** that identifies it, such as `front-end-design`.
- **A description** that explains its purpose and the requests that should activate it.
- **Instructional content** that tells Claude how to approach the task.

The demonstrated front-end skill is fairly general. A more useful project-specific skill could explain how to work with a particular framework or codebase.

![Chart at 02:32:56](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0139_02-32-57.jpg)

### Set Up the Skill Correctly

1. Create the skills directory and a directory for the individual skill.
2. Add the skill’s instruction file using the exact filename expected by the tool.
3. Put the skill’s name, description, and instructions in that file.
4. Check the skill listing to confirm that Claude Code recognizes it.

In the example, the skill did not appear because the file was named `skills.md` instead of the required `skill.md`. The filename must match the tool’s expected convention; a small naming error can prevent discovery.

> **Key Rule:** If a skill does not appear in the skills listing, verify its directory structure and exact filename before troubleshooting its contents.

![Chart at 02:34:37](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0140_02-34-38.jpg)

### Verify Discovery and Activation

Skill discovery and skill activation are separate checks:

| Check | What it confirms | How to verify |
|---|---|---|
| **Discovery** | Claude Code can find the skill | Inspect the skills listing |
| **Activation** | The skill’s description matches the current request | Submit a request that meets the stated activation conditions |

After the filename was corrected, the front-end design skill appeared in the listing. A request to improve a web page then matched the skill’s description—use it when asked to build web components, pages, artifacts, posters, or applications—and triggered its instructions.

![Chart at 02:36:06](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0141_02-36-07.jpg)

![Chart at 02:36:53](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0142_02-36-54.jpg)

![Chart at 02:37:52](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0143_02-37-53.jpg)

## Improving Skill Quality and Development Workflow

### Write Descriptions That Support Reliable Activation

A skill’s description helps determine when it is relevant. Make the intended use cases explicit and closely aligned with the requests that should activate it. For example, a description covering “web pages” is more likely to match a request to redesign a page than a vague description about “good design.”

### Prefer Project-Specific Instructions When Useful

A broadly applicable skill can provide general guidance, but a tailored skill can encode project knowledge, such as:

- Which framework or conventions to use.
- How to delegate work to a specialized tool or component.
- What quality standards or implementation details matter in the project.

### Use Scaffolding to Prevent Setup Errors

Manually creating a skill’s files and folders is simple but error-prone. A **scaffolding tool** can generate the required structure and filenames consistently, reducing setup mistakes and repetitive work. For troubleshooting, a debug mode or flag may also help reveal why a skill is not being recognized.

## Using Skills to Build and Debug a Front End

### What the Demonstration Shows

A skill can guide Claude through a larger task, such as creating and serving a front end. In this demonstration, Claude followed a design direction, made edits, started a local server in Docker, and then investigated a blank page.

The goal was to explore the tools rather than complete a polished project. The resulting page was simple, but the process illustrated how a skill can help carry out a multi-step task.

### Execution and Permission Flow

1. Claude generated an implementation based on the requested design direction.
2. The user approved the proposed edits.
3. Claude started a local server, reported as running on `localhost:880`, in a Docker container.
4. The user inspected the page and found it blank.
5. The user captured a screenshot and supplied it to Claude as diagnostic context.
6. Claude investigated the issue, identified CSS as the likely cause, and applied a fix.
7. The page then displayed a basic set of links and content.

![Chart at 02:39:17](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0144_02-39-18.jpg)

> **Key Rule:** A running server does not prove that a page is rendering correctly. Inspect the actual output and report visible failures to Claude.

### Debugging a Blank Page

**Concept:** Use the rendered result as evidence when an implementation appears to run but does not behave as expected.

**Identification criteria:**
- The development server starts and the page loads.
- The page appears blank or lacks expected content.
- The failure may be in presentation rather than the API or server.

**Execution:**
1. Open the served page and confirm the visible problem.
2. Capture a screenshot if it will help communicate the issue.
3. Provide the screenshot and a concise description of the expected behavior.
4. Let Claude investigate relevant components, such as API endpoints and CSS.
5. Review the proposed changes and confirm that the page renders as intended.

![Chart at 02:40:20](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0145_02-40-21.jpg)

![Chart at 02:40:41](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0146_02-40-42.jpg)

During the investigation, Claude checked whether the API endpoints were responding and concluded that the API was working while the bug was in the CSS.

![Chart at 02:41:46](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0147_02-41-47.jpg)

![Chart at 02:42:20](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0148_02-42-21.jpg)

The page subsequently displayed a simple collection of links, including a blog and GitHub.

![Chart at 02:42:40](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0149_02-42-41.jpg)

> **Key Rule:** Treat Claude’s diagnosis as a hypothesis to verify. Confirm the fix by checking the rendered page and, when appropriate, testing the relevant behavior yourself.

### Common Traps

- **Assuming server startup means the app works:** A server can run while the page remains blank.
- **Diagnosing from text alone:** A screenshot can give Claude useful context about what the user actually sees.
- **Accepting a diagnosis without verification:** The demonstration did not include a detailed independent test of the claimed fix; visual confirmation is useful, but more rigorous projects should also include appropriate tests.
- **Overlooking permissions:** Claude may ask for approval before making edits or taking other actions. Review those requests before approving them.

## Content Injection: An Open Question

The speaker identifies reference material for a particular code task as a potentially useful application of **content injection**. However, the transcript does not establish whether content is injected dynamically at the moment Claude looks something up or supplied more continuously.

> **Key Rule:** Do not infer the timing or mechanics of content injection from this demonstration; the question remains unresolved here.

## Resuming a Previous Session

### The `/resume` Command

Use `/resume` to return to a previous session and select the conversation to continue. In the IDE, sessions correspond to conversations that can be selected from the conversation list.

![Chart at 02:43:18](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0150_02-43-19.jpg)

The terminal may also provide a resume command containing a session ID when a session is closed. The speaker does not explain how to list or retrieve session IDs independently.

> **Key Rule:** Use `/resume` to continue an existing conversation rather than starting over when the prior session contains useful context.

## Managing and Resuming Claude Code Sessions

### Session Lists in the Visual Studio Code Extension

The Visual Studio Code extension separates sessions into **Local** and **Web** categories:

| Session type | Scope observed in the demonstration |
|---|---|
| **Local** | Appears scoped to the current project or workspace. |
| **Web** | Can display sessions associated with multiple projects. |

Selecting a previous session may reopen or continue it, but the session must be associated with an accessible workspace.

![Chart at 02:44:28](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0151_02-44-29.jpg)

### Workspace Compatibility

A session created in one project may not resume correctly from a different project directory. In the demonstration, a web session indicated that it had been created in a specific example project and prompted the user to open that folder or continue in the current workspace.

1. Check which project or workspace is currently open.
2. If the session expects another project, open that project’s folder before continuing.
3. Treat workspace-related errors—such as a missing file or settings path—as a possible sign that the session is being resumed from the wrong directory.

![Chart at 02:45:09](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0152_02-45-10.jpg)

> **Key Rule:** Resume a session from the workspace it was created in, or verify that continuing from the current workspace is appropriate.

The demonstration did not establish a reliable method for continuing every web-created session from the extension. The behavior may depend on the session’s project and workspace context.

## Resuming Sessions from the CLI

### Using the Resume Selector

The CLI provides a session-resumption flow. The demonstrated process is:

1. Navigate to the relevant project directory.
2. Start Claude Code and choose **resume**.
3. Select a session from the list.
4. Confirm that the selected session belongs to the intended project.

The project context matters: the instructor initially saw no relevant sessions because the CLI was operating in a different folder. After switching to the grocery-store project, the expected sessions appeared.

![Chart at 02:47:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0153_02-47-22.jpg)

### Reading the Session List

The resume selector displays session information, including a **size** indicator. This can give a rough sense of how much conversation a session contains, but the demonstration does not specify precisely what the size measures.

The selector also provides navigation options. The observed interface indicated:

- **Ctrl+A** — show all projects.
- **Ctrl+B** — toggle branch.
- **V** — preview.

The instructor used **Ctrl+A** to display sessions from other projects and select one associated with a different project.

> **Key Rule:** If a session does not appear in the resume list, first check the current project directory; then use the all-projects view if needed.

![Chart at 02:47:57](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0154_02-47-58.jpg)

## Forking Sessions

### Purpose

**Forking a session** means resuming from a previous session while preserving the original. It provides a way to continue from an earlier point without changing the original conversation.

> **Key Rule:** Resume a session to continue it; fork a session to branch from it while leaving the original intact.

The transcript introduces forking but does not demonstrate its controls or describe its detailed workflow.

## Session Forking

### Concept

**Forking** creates a new conversation from the current session. The fork has its own session ID, so you can explore a different task or approach without continuing in the original conversation.

The original and forked sessions remain separate conversations. For example, after creating a Flappy Bird game, the instructor forks the session and asks the new branch to check the game for bugs.

![Chart at 02:50:23](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0155_02-50-24.jpg)

### Execution

1. Start or resume a session and build enough conversation context to branch from.
2. Create a fork using the available fork command or interface.
3. Continue working in the new session with a distinct task.
4. Check the session list to confirm that the original and fork appear as separate conversations. Rename sessions if needed to distinguish multiple branches.

![Chart at 02:50:32](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0156_02-50-33.jpg)

> **Key Rule:** Fork when you want to pursue an alternate line of work while keeping the original session intact.

### Common Traps

- **Confusing a fork with a continuation:** Resuming continues an existing session; forking creates a separate one.
- **Losing track of branches:** Give forks descriptive names when several sessions cover related work.
- **Assuming the fork changes the original:** The demonstration shows separate conversations with separate session IDs.

![Chart at 02:50:54](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0157_02-50-55.jpg)

## Resuming Sessions

### Resume and Continue

**Resume** and **continue** are alternative ways to return to an existing session. The instructor uses `resume` in the demonstration, but notes that `continue` serves the same purpose.

Resuming is also a useful point to inspect how much context an older session is using.

## Inspecting Context Usage

### The `context` Command

The **`context` command** displays the tokens consumed in the current session and the tokens still available, organized by category. It helps you understand what is using the context window.

In a new session, most of the context window is available. Some capacity may already be occupied by loaded skills and other system-provided content.

![Chart at 02:51:26](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0158_02-51-27.jpg)

### Context Categories and Automatic Compaction

An older session may show a more detailed breakdown, including:

- **System prompt:** Tokens used by system-level instructions.
- **Skills:** Tokens used by loaded skills.
- **Messages:** Tokens used by the conversation.
- **Auto-compact buffer:** Context reserved so Claude Code can summarize conversation history as the session approaches its limits.

The instructor reports that the auto-compact buffer reserves **22% of the context window** to leave room for summarization.

![Chart at 02:52:01](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0159_02-52-02.jpg)

> **Key Rule:** Check context usage when resuming a long-running session or before continuing work that may approach the context limit.

## Renaming and Rewinding Sessions

### Session Management Commands

The lesson introduces **rename** and **rewind** as commands that affect a session. Renaming changes the current session’s name and can make related forks easier to distinguish. The transcript does not demonstrate the rewind command’s behavior, so its detailed operation is not covered here.

## Session Management: Rename and Rewind

### Renaming a session

A **session name** is a user-assigned label that makes a conversation easier to identify later.

1. Start or select a session.
2. Rename it with a concise, descriptive label, such as `maths`.
3. Use the session list or resume options to locate named conversations.

![Chart at 02:54:06](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0160_02-54-07.jpg)

### Rewinding a conversation

**Rewind** returns a session to an earlier point in its conversation history. Restoring an earlier point removes the later conversation from the active session, allowing work to continue from the selected point.

> **Key Rule:** Rewind changes the active conversation history. Before restoring an earlier point, consider whether you need to preserve the later messages.

In the demonstration, the session contained several simple arithmetic prompts. The context command showed a token count of 822 before rewinding; after restoring an earlier point, the count was lower.

![Chart at 02:55:10](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0161_02-55-11.jpg)

The rewind interface offers two choices:

| Option | Effect |
|---|---|
| **Restore conversation** | Return the session to the selected point and continue from there. |
| **Summarize from here** | Create a summary based on the conversation up to the selected point. |

![Chart at 02:55:14](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0162_02-55-15.jpg)

### Session retention consideration

The speaker notes that sessions may be available for only 30 days and raises the possibility of backing them up, but does not confirm the backup process. Check the current product documentation for retention and export options before relying on a session as a permanent record.

### Common traps

- Rewinding too far and losing later messages from the active conversation.
- Assuming that a rewind is merely a view change rather than a change to the conversation’s active history.
- Relying on session availability or backups without verifying the retention and backup behavior.

## Checking Authentication with `/status`

### Purpose

The `/status` command reports the current authentication method and related account information. Checking it before starting work can help prevent accidentally using a different credential or billing arrangement than intended.

![Chart at 02:55:47](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0163_02-55-48.jpg)

### Interpreting common status details

| Status detail | What it indicates |
|---|---|
| **Claude AI first party** | Authentication is through Anthropic’s first-party Claude service. |
| **Subscription type shown** | A Claude subscription is being used. |
| **Subscription type: null** and **Manage key** | The setup is using API access through the Anthropic Console; the key may have been created and configured for Claude Code during console login. |
| **Anthropic API key** as the key source | A custom Anthropic API key is being used. |
| **Third party** | A third-party authentication or provider option is in use; verify the displayed provider and credentials. |

![Chart at 02:56:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0164_02-56-22.jpg)

### Authentication-check workflow

1. Run `/status`, preferably before beginning a work session.
2. Identify the authentication source shown.
3. Confirm that it matches the intended subscription, API key, or third-party setup.
4. If it does not match, resolve the authentication configuration before continuing.

![Chart at 02:57:16](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0165_02-57-17.jpg)

> **Key Rule:** Do not infer the authentication method from the fact that Claude Code is running. Verify the source shown by `/status`, since subscription access, console-managed API access, custom API keys, and third-party options can differ.

## Authentication and Provider Configuration

### Provider Selection and Status

Claude Code can authenticate through different providers, including Anthropic’s first-party API and Amazon Bedrock. Provider selection should match the credentials and configuration available in the environment.

A status check can help verify the active authentication state. When no session is authenticated, the status should indicate that the user is not logged in and that no authentication method is active. The API provider may still be identified separately.

![Chart at 02:57](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0166_00-02-58.jpg)

### Credential Conflicts and Cost Awareness

- **Multiple tokens:** If more than one credential is detected, Claude Code may warn about the conflict. Resolve it by logging out, checking environment-variable keys, and then logging in with the intended credentials.
- **API-key billing:** Using an API token can incur direct usage charges. Treat a prompt warning about an active token as a useful opportunity to confirm that the chosen authentication method—and its associated cost—is intentional.
- **Provider-specific setup:** Bedrock and other providers require their corresponding credentials and configuration rather than relying solely on first-party authentication.

> **Key Rule:** Confirm both the active authentication method and provider before beginning work, especially when multiple credentials or direct API billing may be involved.

## Security Review Command

### Purpose and Potential Uses

A security review command can analyze code from the terminal before changes are committed. Potential findings include:

- SQL injection risks
- Cross-site scripting (XSS)
- Authentication or authorization flaws
- Insecure data handling
- Dependency vulnerabilities

The review may also be integrated into GitHub Actions to check submitted pull requests automatically.

![Chart at 02:58:54](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0167_02-58-55.jpg)

### Practical Limitations

The instructor reports difficulty using the command effectively:

- It appeared to require an already-pushed repository and a diff to analyze.
- In the tested codebase, it proposed small, low-value edits rather than focusing on identifying vulnerabilities.
- The process consumed tokens without producing sufficiently useful results.

> **Key Rule:** Treat the security review command as a possible aid, not a substitute for established security testing. Validate its findings and outputs before relying on them.

## Subagents

### Definition and Operating Model

A **subagent** is a specialized AI assistant that Claude delegates work to based on the agent’s description. Each subagent runs with its own context window, system prompt, tool access, and permissions. It works within the session and reports results back to the main agent.

Subagents can divide complex work into focused tasks, but their effectiveness depends on clear descriptions and appropriately scoped permissions.

### Built-In Subagents

The transcript identifies these built-in agents:

| Subagent | Primary role |
|---|---|
| **Explore** | Fast, read-only searching and codebase analysis |
| **Plan** | Research and context gathering during plan mode |
| **General-purpose** | Multi-step tasks involving both exploration and action |
| **Bash** | Running terminal commands in a separate context |
| **Status-line setup** | Helping configure the status line |
| **Claude Code guide** | Answering questions about Claude Code features |

![Chart at 03:00:28](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0168_03-00-29.jpg)

### Creating Custom Subagents

Custom subagents are defined as Markdown files in an agents directory. Their front matter can specify both their identity and operating constraints, including:

- Name and description, which help determine when the agent should be used
- Allowed or disallowed tools
- Permission mode and maximum turns
- Skills and MCP servers available to the agent
- Hooks and memory configuration
- Whether it may run in the background
- Isolation settings, such as whether it works in a separate Git worktree

![Chart at 03:01:20](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0169_03-01-21.jpg)

### Design Principles

1. **Give each agent a focused responsibility.** A clear scope makes delegation more predictable.
2. **Limit access to what the task requires.** Tool and permission settings help constrain the agent’s actions.
3. **Use descriptions that distinguish agents.** The description helps Claude select the appropriate subagent for a task.
4. **Choose isolation deliberately.** Separate worktrees can help isolate an agent’s changes from the main working tree.

> **Key Rule:** A custom subagent is more than a role label: its prompt, tools, permissions, and isolation settings define what it can do and how it reports back.

## Specialized Agents and Plugins

### What Specialized Agents Provide

A **specialized agent** is an agent configured for a particular role or area of expertise, such as Go, Rails, PHP, infrastructure, security, or quality assurance. Using one can be easier than building an agent from scratch.

- Agents can work in their own **isolated environment** with a separate context window.
- They are useful for **individualized tasks**, such as reviewing code in a specific language.
- Separate agents do **not automatically coordinate** with one another. A coordinated group of agents requires a team-of-agents approach.

> **Key Rule:** Use specialized agents for well-scoped, independent tasks; do not assume that multiple agents will share findings or coordinate unless that behavior is explicitly set up.

### Finding and Installing Agents

The demonstration uses a GitHub repository of specialized agents and adds agents through the Claude plugin marketplace.

1. Find a suitable agent collection or plugin.
2. Add the relevant marketplace or plugin source.
3. Choose the agent categories or individual agents needed.
4. Install the agents and check the available-agent list.

The demonstrated collection includes categories such as:

- Language specialists
- Core development
- Infrastructure
- Quality
- Security
- Data and AI

The instructor installs agents from the **core development** and **language specialist** categories, then checks the agent list to confirm availability.

![Chart at 03:02:36](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0170_03-02-37.jpg)

![Chart at 03:04:38](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0171_03-04-39.jpg)

> **Key Rule:** Installing an agent makes it available for use; it does not itself run the agent or guarantee that its output is reliable.

## Invoking an Agent for Code Review

### Example: Go Code Review

After installation, the instructor asks the Go expert agent to review the Go backend code. Claude triggers the agent, which returns a code review with findings and suggestions.

![Chart at 03:05:08](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0172_03-05-09.jpg)

**Concept:** Invoke an agent by stating the relevant expert role and the task in a clear request.

**Identification criteria for a suitable task:**

- The task fits the agent’s stated specialty.
- The requested work has a clear scope, such as reviewing a particular codebase or component.
- The expected result can be assessed, such as a review with actionable findings.

**Execution:**

1. Select an installed agent whose expertise matches the task.
2. Specify the code or component to review.
3. Review the agent’s findings rather than accepting them uncritically.
4. Confirm important suggestions against the code and project requirements.

**Observed behavior:** The Go review runs after the agent is triggered. The demonstration does not establish whether it runs independently in the background: the instructor first expects to continue working, then observes that the process appears to hold up the interaction.

![Chart at 03:06:07](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0173_03-06-08.jpg)

### Skills and Task Status

The demonstration distinguishes an agent’s available capabilities from whether a task is currently running. The instructor notes that a related skill does not appear to be a prompt-based skill and that no task is currently listed.

- An installed agent may expose expertise or skills without having an active task.
- A task list may not show the work in the way the user expects.
- Background execution and continued interaction should be tested rather than assumed.

> **Key Rule:** Verify whether an agent is actually running and whether it is blocking the current workflow; do not infer execution status from an agent’s presence or skill listing alone.

## Using Multiple Agents

### Parallel Work and Coordination

Multiple agents may be useful when tasks are separate—for example, asking different language specialists to review different code areas. However, the demonstration does **not** establish that agents coordinate with one another or that multiple requests run concurrently.

The instructor begins setting up requests involving the Rails and PHP experts, but the transcript ends before the outcome is shown.

![Chart at 03:06:44](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0174_03-06-45.jpg)

**Common traps**

- **Assuming coordination:** Independent agents do not necessarily exchange information or combine results.
- **Assuming concurrency:** A second request may be queued or blocked rather than run in parallel.
- **Treating suggestions as authoritative:** Review output should be checked against the actual code and requirements.
- **Confusing availability with execution:** An installed agent is not necessarily active, and a listed skill does not prove that a task is running.

## Parallel Subagents for Independent Reviews

### Concept

**Subagents** are specialized agents that can handle separate tasks within a session. They are useful when a request can be divided into independent reviews—for example, asking a Rails expert and a PHP expert to assess how easily a Go backend could be ported to their respective languages.

This differs from creating an **agent team**, which is a separate feature. In this example, the agents are launched independently and run in parallel.

### Workflow

1. Identify distinct tasks that can be handled independently.
2. Assign each task to an appropriate specialist agent.
3. Start the agents in parallel.
4. Monitor their progress in the **Tasks** view.
5. Review each agent’s findings and compare the results.

![Chart at 03:07:49](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0175_03-07-50.jpg)

The Tasks view shows active tasks and allows the user to open an individual task to see its progress.

![Chart at 03:08:06](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0176_03-08-07.jpg)

### Interpreting the Results

The agents reported that the Go backend was simple and mostly scaffolding, so the proposed ports were considered easy. Their responses included implementation considerations and reasons for their assessments.

A useful comparison should capture:

- **Porting difficulty**
- **Expected amount of change**
- **Likely implementation approach**
- **Reasons behind the assessment**

![Chart at 03:09:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0177_03-09-01.jpg)

> **Key Rule:** Parallelize independent specialist reviews; use the combined results to compare perspectives rather than treating one agent’s judgment as definitive.

### Resource Considerations

Subagents can consume credits more quickly. The instructor checks usage during the demonstration but is uncertain how agent activity is reflected in session context or accounted for in detail.

- Monitor usage when running multiple agents.
- Do not assume parallel work is cost-free.
- The demonstrated context view did not clearly resolve how agent loading or usage was represented.

### Common Traps

- **Confusing subagents with agent teams:** They are presented as separate capabilities.
- **Launching agents without distinct responsibilities:** Parallel work is most useful when each agent has a clear, independent task.
- **Ignoring resource use:** Multiple agents may increase credit consumption.
- **Treating qualitative ratings as precise measurements:** The returned difficulty labels were not fully consistent or clearly defined.

## Claude Auto Memory

### Concept and Behavior

**Auto memory** lets Claude retain useful preferences and project information by writing notes in Markdown files. It can recall those notes in later interactions and may indicate when it is recalling from or writing to memory.

A preference can be stated naturally—for example, preferring lowercase underscore naming for JavaScript variables—or explicitly saved by asking Claude to remember it.

### Scope and Storage

According to the demonstration:

- Auto memory is **on by default**.
- Memory is associated with a project.
- Different machines or cloud environments do not automatically share the same memory files.
- Worktrees and subdirectories belonging to the same Git repository share one auto-memory directory.
- Claude reads and writes memory files during a session.

The demonstrated project structure includes a `memory` directory, a `memory.md` file, and additional files beneath that directory.

![Chart at 03:11:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0178_03-11-22.jpg)

### Relationship to Project Instructions

Auto memory is similar to project instruction files in that both can preserve useful guidance. However, the demonstrated memory directory is distinct from a `CLAUDE.md` file and its rules: the speaker notes that `CLAUDE.md` does not reference the rules in the same way.

> **Key Rule:** Use auto memory for preferences or project information you want Claude to retain, and remember that its files are scoped to the project environment rather than automatically synchronized across machines.

## Claude Code Memory: Purpose and Structure

### What Memory Does

**Claude Code memory** stores durable context that can help Claude work more consistently across sessions. It is intended for information worth retaining—not a replacement for project documentation or code instructions.

Claude Code keeps the primary `memory.md` concise. According to the lesson, it uses only the first **200 lines** of that file; more detailed notes can be placed in separate topic files and loaded when needed.

> **Key Rule:** Keep the main memory file brief. Put detailed, topic-specific information in separate files so it can be retrieved only when relevant.

### Configuring Auto Memory

The instructor initially names the wrong configuration file, then corrects the explanation: auto-memory configuration belongs in Claude Code’s **`settings.json`** rather than a general Claude JSON file. The exact setting name is not established in the demonstration, so consult the current documentation before adding it.

Auto memory can also be managed through the **`/memory`** command, which lets you inspect or edit what Claude has recorded.

![Chart at 03:12:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0179_03-12-22.jpg)

## Creating and Reviewing a Memory

### Example: Recording a Coding Preference

The instructor asks Claude to remember a project preference: **do not use JavaScript ternary operators, and replace them when encountered**.

After the request, Claude reports that it is recalling a memory and proceeds with the requested refactor. The instructor then opens the memory interface and inspects the saved content.

![Chart at 03:14:38](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0180_03-14-39.jpg)

The resulting memory records the preference as feedback. This demonstrates a practical use for auto memory: retaining recurring guidance that would otherwise need to be repeated.

![Chart at 03:15:28](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0181_03-15-29.jpg)

### What to Store

Useful memory entries may include:

- Repeated feedback about Claude’s behavior.
- Project-specific style preferences.
- Practices Claude has applied inconsistently and should follow more reliably.

Memory is most useful when the information is durable and likely to matter in future work. A one-off task detail is generally less suitable.

## Memory Management Workflow

1. **State the preference clearly.** Explain what Claude should do or avoid.
2. **Ask Claude to remember it.** For example: “Do not use JavaScript ternary operators; replace them when you encounter them.”
3. **Review the saved memory.** Use `/memory` and inspect the generated file.
4. **Edit or refine the entry if needed.** Confirm that it expresses the intended rule accurately.
5. **Keep the main file concise.** Move extensive details into separate topic files.

> **Key Rule:** Treat automatically generated memories as editable notes. Verify their content rather than assuming the saved wording is correct.

## Memory Versus Project Documentation

| Use memory for | Use project documentation for |
|---|---|
| Persistent preferences or feedback about how Claude should work | Instructions, specifications, and reference material that belong to the project |
| Recurring behavior that should carry across relevant sessions | Information that developers need to understand or maintain the codebase |

Keeping behavioral preferences in memory can help avoid cluttering the codebase with guidance that is not part of the project’s own documentation.

## Common Pitfalls

- **Putting too much in `memory.md`:** Only the first 200 lines are used, so move detailed notes into separate topic files.
- **Trusting a memory without reviewing it:** Inspect saved entries and correct inaccurate or overly broad wording.
- **Using memory for everything:** Reserve it for durable context; keep project requirements and technical documentation in their appropriate files.
- **Assuming the configuration location:** The lesson corrects an initial mistake and identifies `settings.json`; check current documentation for the precise option and syntax.

## Claude Code Sessions

### Session Concept

A **Claude Code session** is a conversation with the Claude Code agent. Resuming a session continues a previous conversation rather than starting a new one.

Claude Code sessions are generally categorized by where the conversation began:

| Session type | Origin |
|---|---|
| **Web session** | Started through a web-based workflow, such as Claude Code for web or remote control |
| **Local session** | Started in a local development environment |

The session’s origin and where it is ultimately used may differ. For example, the instructor reports that a web conversation can be resumed locally through the VS Code IDE. This is consistent with remote control initiating work remotely while the task runs in a local development environment.

> **Key Rule:** Session type reflects where the conversation originated; it does not necessarily limit where that conversation can later be resumed.

![Chart at 03:16:55](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0182_03-16-56.jpg)

## Headless Tasks

### Definition and Purpose

A **headless task** runs a Claude Code request from the command line without entering the interactive session interface. The `-p` flag enables **print mode**, allowing the command to process a request and return output directly.

Headless execution is useful when a task should be run as part of a script, pipeline, or scheduled job rather than through an ongoing interactive conversation.

![Chart at 03:18:01](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0183_03-18-02.jpg)

### Common Use Cases

- **CI/CD pipelines:** Automate code checks or attempt lint-error fixes during a build or commit workflow.
- **Batch processing:** Apply a task across multiple files or inputs.
- **Scheduled analysis:** Run nightly or periodic code reviews using cron or a similar scheduler.
- **Log analysis:** Pipe log-file contents into Claude Code for diagnosis.
- **Plan generation:** Produce a plan that can be saved and reviewed separately.

### Typical Headless Workflow

1. **Choose the task.** State what Claude Code should analyze or do.
2. **Enable print mode.** Use `-p` so the request runs without opening an interactive session.
3. **Set the desired constraints.** Where appropriate, specify a plan-only mode, a turn limit, a model, or tool permissions.
4. **Provide input.** Pass a prompt directly or pipe data, such as log contents, to the command.
5. **Capture the output.** Display the result or redirect it to a file for later use.

Conceptual examples:

```bash
claude -p "Summarize this repository"
```

```bash
cat application.log | claude -p "Diagnose the errors in this log"
```

The exact command options depend on the installed CLI version and configuration.

### Controlling Task Scope

Headless requests can be constrained to make their behavior more predictable:

- **Plan mode:** Request a plan without asking the agent to carry out the implementation.
- **Turn limit:** Cap the number of agent turns in a run.
- **Model selection:** Choose a specific model for the task.
- **Output redirection:** Save generated text—such as a plan—to a file.
- **Input piping:** Feed file contents or other command output to the task.

> **Key Rule:** For automation, define the task and its limits explicitly. Do not rely on an interactive approval step being available.

## Permissions and Configuration

### Allow and Disallow Rules

Headless tasks can apply **allow** and **disallow** rules to govern which tools the agent may use. For example, a task can permit reading while disallowing writing, or prohibit destructive actions such as deleting files.

![Chart at 03:18:55](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0184_03-18-56.jpg)

These restrictions are particularly important in unattended workflows, where a person may not be present to review each action.

### Configuration Caution

The instructor raises, but does not verify, whether local JSON settings—such as a `settings.json` file—are loaded or overridden during headless execution.

> **Key Rule:** Do not assume that interactive settings or permission rules behave identically in headless mode. Test configuration precedence in the target environment before relying on it in automation.

## Demonstration: Running a Headless Request

### Repository Summary

The demonstration submits a repository-summary request and receives a summary of the codebase.

![Chart at 03:19:52](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0185_03-19-53.jpg)

This illustrates the basic headless pattern: submit a focused request, wait for execution, and use the returned text as the task output. A headless command may take time to complete; it does not necessarily return immediately.

![Chart at 03:20:13](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0186_03-20-14.jpg)

### Plan-Only Request

The instructor then asks Claude Code to create a plan for implementing a static website. The first attempt does not use the print-mode flag, so the request enters an interactive workflow instead of running as intended.

The command is then retried with `-p`. The demonstration shows that the execution mode matters: a prompt asking for a plan is not, by itself, the same as launching a headless print-mode task.

![Chart at 03:21:05](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0187_03-21-06.jpg)

![Chart at 03:21:24](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0188_03-21-25.jpg)

## Common Mistakes and Checks

- **Omitting `-p`:** The request may enter an interactive session rather than run headlessly.
- **Assuming a prompt controls execution mode:** Asking for “a plan” does not guarantee the CLI will use plan mode; configure the mode explicitly when required.
- **Leaving permissions broad:** Unattended tasks should restrict tools and actions to what the task needs.
- **Assuming settings are inherited:** Verify how project or user configuration applies in headless runs.
- **Expecting instant results:** Allow time for execution, especially for repository analysis or multi-step tasks.

## Configuring Effort and Prompting the CLI

### Effort Level

**Effort** controls how much reasoning the model applies to a request. The instructor tests a lower setting to reduce the delay experienced during an earlier run, then switches to medium when the initial attempt does not produce a useful result.

- Lower effort may be appropriate for straightforward tasks where speed matters.
- Increasing effort does not resolve unclear instructions, malformed command arguments, or missing permissions.
- The transcript does not establish a reliable way to verify the effort setting from the output alone.

> **Key Rule:** Treat effort as a reasoning-versus-latency setting—not as a substitute for clear prompts or correct tool configuration.

### Prompt Specificity and Shell Quoting

The initial request to create a sitemap was too vague. The model asked for clarification, and a later attempt still did not produce the intended result. The instructor suspects the request may not have been passed correctly because of shell quoting, but the transcript does not confirm that diagnosis.

When passing a natural-language request through a command line:

1. State the intended artifact and its contents clearly—for example, a sitemap for a basic e-commerce website.
2. Quote the prompt so the shell passes it as a single argument.
3. Check the command’s result before assuming the model received the request as intended.
4. If a task fails, isolate possible causes: prompt ambiguity, quoting, permissions, or output-path issues.

> **Key Rule:** A model cannot reliably act on instructions that the shell has split, altered, or failed to pass through.

## Tool Permissions and File Creation

### Permission Errors

The model reported that it could not create the requested file because the necessary permission had not been granted. This is distinct from the model’s ability to understand the request: a correct prompt still cannot create a file without an authorized write operation.

![Chart at 03:24](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0189_00-03-25.jpg)

The instructor then tests an allowed-tools option, correcting an initial spelling error before running the command again. The transcript describes granting write and Bash access. The subsequent run reports that it created a sitemap file.

![Chart at 03:25:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0190_03-25-22.jpg)

| Failure or result | Likely issue | What to check |
|---|---|---|
| Model asks what to create | Request is underspecified | Name the artifact, purpose, and expected contents |
| Model does not seem to receive the prompt | Shell argument or quoting problem | Confirm the prompt is passed as one correctly quoted argument |
| File creation is refused | Write permission is missing | Grant the required tool permission |
| CLI rejects the permission option | Flag or value may be mistyped | Check spelling and the CLI’s accepted syntax |
| A file is created with an unexpected extension or format | Output format was not constrained | Specify the required filename, extension, and format |

### Grant Only the Permissions Needed

The example uses write and Bash access, but broad tool access can permit more actions than a file-creation task requires. In practice, grant only the capabilities the task needs and verify the CLI’s exact option syntax rather than relying on an unconfirmed command format.

> **Key Rule:** Tool permissions determine which actions the model may perform; they do not guarantee that it will choose the exact output you intended.

## Output Validation and File Inputs

### Verify the Artifact, Not Just the Status Message

After the permission change, the model reports creating a template sitemap as an HTML file. That is not the same as confirming that the requested Markdown file, `sitemap.md`, was created with the desired contents.

![Chart at 03:25:27](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0191_03-25-28.jpg)

After any file-writing task:

1. Check that the file exists.
2. Confirm its name, extension, and location.
3. Inspect its contents and compare them with the request.
4. Correct the prompt and rerun only if needed.

The instructor next begins exploring how to provide an existing file, using `player.js` as a prospective input. The transcript ends before demonstrating the completed input workflow.

### Common Traps

- **Assuming a successful status message means the right artifact exists:** Inspect the actual file.
- **Relying on vague output instructions:** Specify the required format and filename explicitly.
- **Treating permission failures as prompt failures:** Check tool authorization separately.
- **Granting more tool access than necessary:** Keep permissions scoped to the task.
- **Assuming a file-input workflow is complete:** The example only begins; no successful read or analysis of `player.js` is shown.

## Passing File Content to Claude

### Prompting with Piped Input

A prompt can ask Claude to explain content supplied through standard input. In the demonstration, the instructor considers using a file as input, then pipes its contents into Claude’s print-mode command and asks for an explanation.

A useful pattern is:

```bash
cat player.js | claude -p "Explain the supplied content"
```

- Replace `player.js` with the file you want Claude to analyze.
- Make the request specific about the desired task, such as explaining, summarizing, or reviewing the content.
- The example output identifies the supplied material as JSON and describes it.

> **Key Rule:** When piping a file into Claude, make the prompt explicit about what Claude should do with the input.

## Auto Mode and Permissions

### Purpose and Intended Behavior

**Auto mode** is presented as a middle ground between manually configuring permissions and bypassing permission checks with `--dangerously-skip-permissions`.

The instructor describes its intended behavior as:

- Allowing Claude to perform operations classified as safe.
- Continuing to restrict or block destructive actions.
- Reducing interruptions while retaining more safeguards than fully skipping permissions.

The instructor notes that the exact safety criteria were not clear from the documentation available at the time. The explanation that auto mode relies on categories of known safe and dangerous actions is therefore an inference, not a confirmed implementation detail.

| Approach | Intended trade-off |
|---|---|
| Manually configured permissions | Greater control, but requires configuration |
| Auto mode | Intended convenience with some safety checks |
| `--dangerously-skip-permissions` | Fewer permission interruptions, but described as less safe |

> **Key Rule:** Treat auto mode as a convenience feature with safeguards—not as proof that every action is harmless or that permission prompts will disappear.

### Testing Auto Mode

**Concept:** Verify that the mode is active by observing Claude’s behavior, rather than assuming the launch command enabled it.

**Identification criteria:**
1. Check the installed Claude CLI version and update if needed.
2. Start Claude using the auto-mode option described in the course.
3. Try a representative task that requires a file edit.
4. Observe whether Claude performs the action or requests approval.
5. Check the configuration’s default permission mode if the behavior does not match expectations.

**Demonstration outcome:** The instructor asks Claude to create a static Linktree-style website. Claude requests permission to edit a file, so the instructor cancels and inspects the settings and configuration. The displayed default permission mode does not appear to be set to auto.

![Chart at 03:29:41](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0192_03-29-42.jpg)

![Chart at 03:30:05](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0193_03-30-06.jpg)

![Chart at 03:30:36](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0194_03-30-37.jpg)

### Common Traps

- **Assuming the mode is active because a command was entered:** The instructor could not immediately confirm that auto mode had been enabled.
- **Confusing a permission prompt with a definitive test of the feature:** The observed prompt suggests the mode may not have been active, but the transcript ends before the cause is established.
- **Relying on undocumented behavior:** The course’s account of how auto mode distinguishes safe from dangerous actions is speculative.
- **Skipping verification:** Check the CLI version and configuration, then test the behavior in a controlled project.

> **Key Rule:** A permission prompt during the demonstration was evidence that the setup needed checking—not enough to establish whether auto mode itself was malfunctioning. The transcript ends while the instructor is investigating.

## Auto Mode and Permission Behavior

### What the Demonstration Established

**Auto mode** was enabled in the configuration, but its effect was difficult to verify in the small example project.

- The instructor added permissions to the local settings file after not finding the expected option.
- Although the interface showed auto mode, Claude still prompted for approval before a file edit.
- The documentation’s suggested flag did not appear to work as expected in this test.
- Later, a brief yellow notice indicated that an action had been handled automatically, but the behavior was not consistent or obvious.

![Chart at 03:31:03](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0195_03-31-04.jpg)

![Chart at 03:31:35](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0196_03-31-36.jpg)

![Chart at 03:32:12](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0197_03-32-13.jpg)

> **Key Rule:** Seeing that auto mode is enabled does not guarantee that every action will bypass approval. Verify behavior in the actual project and workflow rather than relying on the mode label alone.

### Practical Verification

1. **Confirm the active mode** in the interface or configuration.
2. **Test a representative task** in the project where you intend to use the feature.
3. **Observe whether Claude requests approval** for the actions involved.
4. **Check for automatic-action notices**, which may provide evidence that auto handling occurred.
5. **Treat unclear behavior as unresolved.** The demonstration did not establish exactly which actions auto mode would handle without prompting.

### Common Traps

- **Assuming the setting guarantees a particular outcome:** The mode appeared enabled, yet an edit still triggered an approval prompt.
- **Relying on an unverified flag or toggle:** The instructor could not confirm that the documented flag or suggested interface toggle worked in this setup.
- **Generalizing from a tiny test project:** The instructor planned to test the feature further in a larger project.
- **Treating automatic approval as inherently safe:** The demonstration did not establish the feature’s full safety boundaries.

![Chart at 03:33:36](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0198_03-33-37.jpg)

## Correct Placement of the Claude Rules File

### Follow-Along Correction

The instructor corrected an earlier placement instruction:

- The follow-along had placed the rules file at the project’s top level.
- The intended location is inside the Claude directory.
- The top-level placement appeared to work, but the instructor identified it as technically incorrect and recommended using the intended location.

![Chart at 03:34:05](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0199_03-34-06.jpg)

> **Key Rule:** Put the rules file in the location specified for the project’s Claude directory, rather than relying on Claude to discover a misplaced file.

Using the correct location may help the file load reliably and avoid unnecessary searching or token use. The transcript does not specify the exact directory path or filename syntax; follow the course’s corresponding setup instructions for those details.

## Starting a New Project with `claude init`

### Demonstrated Workflow

The instructor begins a new example project named `link tree clone`:

1. Create a project directory.
2. Change into that directory.
3. Run `claude init` to begin setting it up.

![Chart at 03:34:54](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0200_03-34-55.jpg)

The demonstration ends immediately after introducing the initialization command, so it does not show the resulting files or the rest of the setup process.

## Generating Project Guidance with Claude Code

### Purpose of a `CLAUDE.md` File

A **`CLAUDE.md` file** provides project-specific guidance to Claude Code. It can summarize the project’s architecture, explain important conventions, and list expected commands so Claude has useful context when working in the repository.

- In an established project, guidance can be based on the existing code and structure.
- In an empty repository, Claude has little information to work from; its output may be generic or the initialization step may not produce useful results.
- A short project description can give Claude enough initial context to draft more relevant guidance.

> **Key Rule:** Treat generated project instructions as a draft. Review their accuracy, usefulness, and organization before relying on them.

### Initializing an Empty Repository

The demonstration begins with an empty directory. An initialization attempt does not have meaningful project content to analyze, so the instructor adds a brief description before trying again.

The description identifies the intended application as:

- A Linktree-style clone
- A Go backend
- A plain JavaScript frontend
- Frontend serving through Nginx
- A Docker Compose setup for the frontend and backend

![Chart at 03:36:13](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0201_03-36-14.jpg)

This illustrates a practical way to bootstrap documentation when a project has little or no code: provide a concise description of its purpose and planned components, then ask Claude Code to generate an initial guidance file.

### Reviewing Generated Guidance

The generated file includes project-level information such as the planned architecture and expected commands. Its usefulness depends on how well that content reflects the actual project and how clearly it is organized.

The instructor finds the initial structure less useful than desired and chooses to reorganize it. This highlights two important review tasks:

1. **Check factual accuracy.** Confirm that architecture and commands match the project.
2. **Check information placement.** Keep general guidance at the repository root and put component-specific details with the relevant component.

![Chart at 03:37:22](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0202_03-37-23.jpg)

## Organizing Guidance Across Directories

### Root-Level and Component-Level Instructions

The repository is divided into `frontend` and `backend` directories. The instructor then asks Claude Code to keep the top-level `CLAUDE.md` concise and move frontend- and backend-specific details into corresponding subdirectory guidance files.

This creates a **hierarchical documentation structure**:

| Location | Appropriate content |
|---|---|
| Root `CLAUDE.md` | Project-wide context, shared conventions, and links or references to component guidance |
| `frontend/CLAUDE.md` | Frontend-specific architecture, commands, and conventions |
| `backend/CLAUDE.md` | Backend-specific architecture, commands, and conventions |

![Chart at 03:38:27](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0203_03-38-28.jpg)

### Applying the Restructure

Claude Code can be asked to reorganize existing guidance—for example, by keeping the root file lean and moving frontend and backend specifics into their respective subdirectories. The resulting files should then be inspected to ensure the content was divided sensibly and no important information was lost.

![Chart at 03:39:19](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0204_03-39-20.jpg)

The demonstration also notes that instructions can refer to other files. This provides another option for organizing project context: keep the central guidance concise while pointing Claude to more detailed documentation where needed.

![Chart at 03:40:06](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0205_03-40-07.jpg)

## Practical Workflow

### Steps for Creating and Maintaining Project Guidance

1. **Assess the repository.** Determine whether it contains enough code or documentation for Claude to infer the project structure.
2. **Provide baseline context if needed.** In a new or empty project, describe its purpose, major components, and intended tooling.
3. **Generate an initial `CLAUDE.md`.** Use the available project context to create a starting point.
4. **Review the result.** Verify its claims, commands, and organization rather than accepting the file as authoritative.
5. **Separate guidance by scope.** Keep shared instructions at the root and place component-specific details in the relevant subdirectories.
6. **Check references and discoverability.** Ensure instructions clearly direct Claude to any supplementary documentation or subdirectory guidance.

### Common Traps

- **Expecting useful output from an empty repository:** Without project context, generated instructions may be generic or initialization may not help.
- **Treating generated documentation as finished:** The instructor finds the initial organization unsuitable and revises it.
- **Putting every detail in the root file:** A large, mixed-scope instruction file can be harder to navigate; divide guidance by component where appropriate.
- **Assuming the reorganization is correct:** Review the resulting files to confirm the content was moved and structured as intended.

> **Key Rule:** Use generated `CLAUDE.md` files as maintainable project documentation: keep shared guidance focused, place specialized guidance near its component, and validate every generated detail.

## Testing Project Instructions in Nested Folders

### Goal

The demonstration tests whether Claude Code can discover and follow instruction files located in a project’s subdirectories. The test then checks whether those instructions influence generated frontend code.

### Test Procedure

1. Add a frontend instruction file specifying that the project should use **Tailwind CSS**.
2. Ask Claude to build or update the frontend.
3. Check whether Claude acknowledges or follows the nested instructions.
4. For a cleaner test, remove existing generated files and start a **new session**. This reduces the chance that prior files or conversation history affect the result.

![Chart at 03:42:35](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0206_03-42-36.jpg)

In the demonstration, Claude identifies the frontend instruction file, suggesting that it has found and read it. After the workspace is cleared and a fresh session starts, the generated app uses Tailwind styling.

![Chart at 03:43:32](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0207_03-43-33.jpg)

### Interpreting the Result

- Claude used Tailwind, which is evidence that it followed the styling instruction.
- It did **not** create a separate CSS file. That alone does not indicate failure: the implementation can apply Tailwind without producing a standalone stylesheet, particularly when Tailwind is loaded from a CDN.
- The implementation was minimal, so the result demonstrates instruction uptake more clearly than frontend completeness.

> **Key Rule:** Test instruction discovery in a clean session and assess whether the generated code follows the instruction—not whether it uses one particular file structure.

## Organizing Reusable Project Guidance

### Referencing Instruction Files

Instead of keeping all guidance in one large instruction file, the demonstration separates concerns into files and uses `@` references to include them.

Example structure:

```text
project/
├── CLAUDE.md
├── frontend/
│   └── CLAUDE.md
├── backend/
│   └── CLAUDE.md
└── docs/
    └── architecture.md
```

A parent instruction file can reference another file using a path relative to the file containing the reference. The demonstration uses this approach for frontend and backend guidance, as well as a separate architecture document.

![Chart at 03:44:17](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0208_03-44-18.jpg)

### Relative Paths and Documentation

- Use explicit relative paths when referencing supporting files.
- Keep architecture documentation in a dedicated directory such as `docs/`.
- A path such as `./docs/architecture.md` makes the relative location explicit.
- Keep files focused: use separate documents for architecture, frontend rules, backend rules, and other substantial guidance.

![Chart at 03:45:23](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0209_03-45-24.jpg)

> **Key Rule:** Organize instructions by purpose, then reference supporting files with paths relative to the instruction file that contains the reference. This makes project guidance easier to maintain and helps clarify which rules apply to each area.

## Practical Workflow

1. **Separate concerns:** Place frontend, backend, and architecture guidance in focused files.
2. **Reference supporting files:** Use `@` references and clear relative paths.
3. **Verify discovery:** Ask Claude to perform a task that should visibly reflect the guidance.
4. **Isolate the test:** Remove prior artifacts and use a fresh session when testing whether instructions were loaded.
5. **Evaluate behavior, not file count:** Check whether Claude followed the requirement; do not assume that compliance requires a specific output file.

## Using Project Documentation to Guide Claude Code

### Treat Documentation as the Implementation Specification

Claude Code can use project documentation to guide generated files and implementation choices. The demonstrated workflow relies on clear, specific instructions rather than a complex prompting technique.

The project instructions included requirements such as:

- Expose an HTTP server through Docker Compose.
- Use the intended web-server component to handle API requests.
- Do not serve static assets from the backend.
- Set up the developer environment using containers.
- Include a simple “Hello, world” container.

The instructor observed Claude Code reading `architecture.mmd` and inferred that project guidance—potentially from `CLAUDE.md`—was influencing its decisions. The exact source of each instruction’s influence was not conclusively established.

![Chart at 03:47:22](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0210_03-47-23.jpg)

### Container-Based Development Environment Workflow

1. **Write explicit requirements** in the project documentation.
2. **Ask Claude Code to implement the developer environment** using containers.
3. **Review proposed files and changes**, such as Dockerfiles and the Docker Compose file.
4. **Approve or reject changes** as they are generated.
5. **Check the result against the requirements.** In this demonstration, the generated Compose configuration included the requested “Hello, world” container.

![Chart at 03:48:19](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0211_03-48-20.jpg)

> **Key Rule:** Specific, relevant project documentation helps Claude Code interpret what to build. Verify the generated files against the documented requirements rather than assuming the instructions were followed.

### Interpreting Unexpected Generated Files

Claude Code may generate supporting files that were not explicitly requested. The instructor noted that an additional component could be needed to make the environment runnable, even though the backend itself had not been requested.

- Inspect unexpected output before approving it.
- Consider whether the file supports a stated requirement or makes the environment executable.
- Keep the specification precise enough to distinguish required components from optional ones.

The demonstration was intended to verify that Claude Code picked up the project guidance and produced the expected container configuration—not to build a complete application.

## Debug Mode

### Purpose and Behavior

The `debug` command enables verbose diagnostic logging for the session. Claude Code asks the user to describe the issue and may investigate it using the resulting information.

The demonstrated output included details such as:

- Connections
- Tools used or disabled
- Other session diagnostics

The logs were written to a specific directory. The instructor suggested that this information might help diagnose serious problems or support a report to Anthropic, but did not confirm the exact submission process.

![Chart at 03:49:33](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0212_03-49-34.jpg)

### Starting a Debug Session

1. **Enable debug mode** by entering `debug` during a session.
2. **Describe the problem** when prompted.
3. **Reproduce the issue** so the session can capture relevant diagnostic information.
4. **Review the output** written to the designated location.

If the issue is difficult to reproduce in an existing session, the transcript identifies `claude --debug` as a way to start Claude Code with debug logging enabled from the beginning.

![Chart at 03:50:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0213_03-50-22.jpg)

> **Key Rule:** Debug logging is most useful when the problem can be clearly described and reproduced while logging is enabled.

## Debugging Claude Code Output

### Diagnosing an unclear coding request

When generated code appears incorrect, first establish what the tool understood and what it changed. In the example, the request referred to a Flappy Bird repository and asked for Go code, while the existing project contained JavaScript. Claude identified a possible language mismatch and asked what output format was desired—but that interpretation still needed verification.

1. **Clarify the target:** Specify the repository, file, programming language, and desired behavior.
2. **Inspect the actual output:** Review the relevant file rather than relying only on the assistant’s summary.
3. **Check diagnostic artifacts:** Logs or permission-related files may reveal temporary-file changes, original permissions, or other execution details.
4. **Use the evidence to refine the request:** Provide the relevant error, file, and expected result when asking for help.

![Chart at 03:52:09](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0214_03-52-10.jpg)

> **Key Rule:** Treat an assistant’s explanation of a bug as a hypothesis. Verify it against the code and available diagnostics.

### Permissions and sharing diagnostics

A tool may ask for permission before running a command. Approve only commands whose purpose and effects you understand. Diagnostic files can be useful when troubleshooting, but inspect them before sharing: they may contain sensitive paths, configuration, or other private information.

## Tokens, Generation, and Capacity

### Autoregressive token generation

A language model generates text by predicting one token at a time. After producing a token, it uses the accumulated sequence to predict the next token, continuing until it reaches a stopping condition or generation limit.

For example:

1. The prompt supplies the initial context.
2. The model predicts the next token.
3. That token is added to the sequence.
4. The model predicts again using the expanded sequence.

The transcript describes this process using an encoder that supplies semantic context to a decoder. That is a useful illustration of an encoder–decoder architecture, but Claude-style language models are generally explained as **decoder-only** models: they process the prompt and generate subsequent tokens autoregressively.

![Chart at 03:53:08](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0215_03-53-09.jpg)

### Why token count affects capacity

Longer sequences require more resources. Two important constraints are:

| Resource | Effect of more tokens |
|---|---|
| **Memory** | More sequence information must be held or accessed during processing. |
| **Compute** | The model performs more work as it processes and generates longer sequences. |

A large prompt consumes part of the available capacity before generation begins. Consequently, a request with extensive input may leave less room for the response, subject to the model’s context and output limits.

> **Key Rule:** Input and generated output both consume tokens. Consider both when estimating whether a request will fit.

### Managing long conversations

When a conversation becomes too long, summarize earlier material and continue with the summary. This can preserve the important goals, decisions, constraints, and current status while reducing the amount of prior text carried forward.

A summary is a **lossy compression** of context: details omitted from it may no longer influence later responses. Preserve any requirements or evidence that must remain exact.

## Context Window

### Definition and practical impact

The **context window** is the amount of tokenized information a model can use in a given interaction. It functions as working context and can include relevant prompt material, conversation history, and generated output, depending on the model and service limits.

The available capacity varies by model and plan. As a conversation grows, earlier details may need to be summarized or excluded to make room for new input and output.

![Chart at 03:55:33](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0216_03-55-34.jpg)

### Practical checklist

1. Keep prompts focused on the current task.
2. Include essential code, errors, and constraints—not unrelated history.
3. Summarize long discussions while preserving decisions and requirements.
4. Check the selected model’s context and output limits before requesting a large response.
5. Verify that important details survived any summarization.

## Context Windows and Session Length

### Context Window as a Length Limit

A **context window** is the maximum amount of information a model can process within a session. It is a **length limit**, distinct from a usage or rate limit.

- A Claude Code **session** can be understood as a conversation tied to an underlying model and its context capacity.
- Each new session starts with an empty conversation context; information accumulates as the interaction continues.
- The course gives these context sizes as examples:
  - **200,000 tokens** for certain Pro, Max, and Team offerings.
  - Up to **500,000 tokens** for Enterprise.
  - **1-million-token** options for some specialized plans or models, with availability potentially limited or in beta.

![Chart at 03:56:12](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0217_03-56-13.jpg)

### Compaction and Switching Context Sizes

When a session approaches or exceeds its context limit, the conversation must be **compacted**—typically by summarizing earlier information so the session can continue.

- Claude Code can compact context automatically as the limit approaches.
- Compaction can also be triggered manually.
- Switching from a larger context window to a smaller one may require summarizing or dropping information that no longer fits.

> **Key Rule:** Treat compaction as a potential information-loss point. Preserve critical requirements, decisions, and facts explicitly before reducing context.

## Sampling: How a Model Selects Tokens

### The Sampling Process

**Sampling** is the process by which a model selects its next token from the possibilities it considers. The model assigns different likelihoods to candidate tokens, then selects one according to its sampling configuration.

For example, after the prompt “Ruby is a…,” the model may consider several likely continuations, such as “programming,” “dynamic,” or “language.” Sampling determines which candidate is chosen next.

![Chart at 03:57:41](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0218_03-57-42.jpg)

### Common Sampling Parameters

| Parameter | What it controls | General effect |
|---|---|---|
| **Temperature** | How strongly selection favors higher-probability tokens | Lower values generally produce more consistent outputs; higher values allow more variation. |
| **Top-p** | The cumulative probability mass from which tokens may be selected | Limits selection to a probability-based subset of candidates. |
| **Top-k** | The number of highest-probability tokens considered | Limits selection to the *k* most probable candidates. |
| **Seed** | A starting value intended to make sampling reproducible | Supported by some model providers; the course notes that Claude does not expose a seed option. |

### Tuning Guidance and Model Constraints

Sampling parameters are not necessarily available or useful to tune for every model.

- Avoid changing multiple sampling controls at once. For older models, guidance commonly recommends adjusting **temperature or top-p**, rather than both together; top-k may also interact with other controls.
- The course states that models released after “Claude 4.6” reject **top-k**, **top-p values below 0.99**, and **temperature values other than 1**.
- As model interfaces restrict these settings, developers increasingly influence output through **prompt design, agent design, and task structure** rather than direct parameter tuning.

> **Key Rule:** Check the specific model’s supported parameters before configuring sampling. Do not assume that settings available from another provider—or an older model—will be accepted.

## Applying Sampling Choices

### When Consistency or Variation Matters

- Favor **lower temperature** when consistency is important.
- Allow more sampling variation when a task benefits from diverse or less predictable outputs.
- Select settings based on the task and the model’s supported configuration; do not tune parameters merely because they are available.

![Chart at 03:59:30](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0219_03-59-31.jpg)

## Determinism and Consistency in Model Outputs

### Deterministic vs. Non-Deterministic Behavior

- **Deterministic code** produces the same result whenever it receives the same inputs and follows the same steps.
- **Non-deterministic behavior** can produce different results from the same input, even when the process appears unchanged.
- Language models are generally **not guaranteed to be deterministic**. Their outputs can vary because generation involves probabilistic choices and because users do not have complete control over every aspect of model execution.

> **Key Rule:** A model response that is highly consistent is not necessarily deterministic.

### Factors That Affect Consistency

- **Temperature** controls how much variation is allowed during generation. Lower temperature generally makes outputs more consistent, but setting it to zero does **not** guarantee identical results every time.
- **Maximum output tokens** limits how much the model can generate. A shorter output can reduce the number of opportunities for variation, but it does not make the model deterministic.
- Some providers offer additional controls that can make results feel nearly deterministic. Such controls still should not be treated as a guarantee of identical outputs.

| Setting or behavior | Typical effect | What it does **not** guarantee |
|---|---|---|
| Lower temperature | More consistent responses | Identical responses |
| Lower maximum-token limit | Shorter responses and fewer generated tokens | Deterministic output |
| Strong consistency controls | Results may feel highly repeatable | True determinism |

> **Key Rule:** Treat model outputs as potentially variable, even when using identical prompts and low-variation settings.

## Large Language Models

### Definition and Architecture

A **large language model (LLM)** is a foundational model built using the **transformer architecture**. It is trained on language data and learns patterns such as:

- Grammar and sentence structure
- Word usage and relationships
- Style and tone
- Language semantics

These learned patterns enable an LLM to interpret prompts and produce language that is often coherent and contextually appropriate.

### Autoregressive Generation

A simplified way to describe text generation is **autoregressive prediction**:

1. The model receives an input, such as a natural-language prompt.
2. It generates a token or word prediction.
3. The generated content is added back into the context.
4. The model continues generating until it reaches a stopping condition.

![Chart at 04:02:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0220_04-02-01.jpg)

This description is useful as a high-level model of generation, but it is not a complete explanation of how an LLM produces a response. Transformer models contain many layers and complex internal processes. Researchers cannot fully interpret every step behind a particular output or reduce the model’s behavior to a simple account of word-by-word prediction.

> **Key Rule:** Next-token prediction is a useful simplification of LLM generation, not a complete explanation of the model’s internal reasoning.

## Claude Opus Fast Mode

### Purpose and Trade-Off

**Fast mode** is a high-speed configuration for Claude Opus 4.6. The course describes it as making the model approximately **2.5 times faster**, with a **higher cost per token**.

| Consideration | Fast mode |
|---|---|
| Model | Claude Opus 4.6 |
| Main benefit | Faster responses |
| Stated speed increase | Approximately 2.5× |
| Main trade-off | Higher token cost; may require extra usage |

![Chart at 04:03:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0221_04-03-22.jpg)

### Enabling and Evaluating Fast Mode

The demonstration switches to the Opus model and submits a coding question—how to code Tetris—to observe response speed.

1. Confirm that the selected model is **Opus**.
2. Enable fast mode using the applicable fast command or configuration.
3. Submit a representative task.
4. Compare response speed against the standard configuration.
5. Decide whether the speed improvement justifies the higher token cost for the task.

![Chart at 04:04:05](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0222_04-04-06.jpg)

The demonstration is an informal observation, not a controlled benchmark. The speaker notes that generation appears to proceed at an acceptable pace, but the excerpt ends before a complete comparison is shown.

### Common Traps

- Assuming faster generation is automatically worth the additional cost.
- Treating one trial as a reliable performance benchmark.
- Comparing results without holding the task and other settings reasonably constant.
- Confusing fast mode with a different model; the demonstration uses Opus and changes its speed configuration.

## Fast Mode and Extra Usage

### Purpose and Availability

**Fast mode** is a higher-speed option for Claude 4.6. In the demonstrated interface, it is treated as **extra usage** and billed at a premium rate, separately from standard usage.

- Fast mode was described as a **research preview**, not a fully developed feature.
- The interface displayed an estimated rate range of **$30–$150 per million tokens**. Rates may change; check the current pricing before enabling it.
- Enabling fast mode may require extra usage to be enabled and funded on the associated account.

![Chart at 04:06:29](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0223_04-06-30.jpg)

### Enabling and Troubleshooting

The demonstrated workflow was:

1. Authenticate the account when prompted.
2. Check the account’s usage settings and enable extra usage if required.
3. Return to Claude and try enabling fast mode again.
4. Confirm that the setting is enabled before using it.

Authentication alone did not immediately resolve the prompt in the demonstration. The presenter chose not to continue testing because the feature was still in preview and its additional cost was not justified for the task.

> **Key Rule:** Treat fast mode as an optional speed-versus-cost trade-off. Verify account eligibility, extra-usage settings, and current pricing before enabling it.

## Effort Settings

### What Effort Controls

The **effort** setting controls how much reasoning and token usage Claude applies to a response. Higher effort can support more thorough reasoning, while lower effort can reduce token use and improve efficiency.

| Setting | Intended use | Trade-off |
|---|---|---|
| **Max** | Deepest reasoning and most thorough analysis | Highest token use; available only on Opus 4.6 in the demonstration |
| **High** | Complex reasoning, difficult coding problems, and agentic tasks | Strong capability; described as comparable to leaving the parameter unset |
| **Medium** | Tasks needing a balance of speed, cost, and performance | Moderate token savings |
| **Low** | Simple tasks or subagents where speed and low cost are priorities | Greater token savings, with some capability reduction |
| **Auto** | Let Claude choose an effort level | Convenient when manually selecting an effort level is unnecessary |

![Chart at 04:07:59](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0224_04-08-00.jpg)

### Selecting an Effort Level

1. **Use Max** when a task requires the deepest available reasoning and the selected model supports it.
2. **Use High** for complex coding, analysis, or agentic work where capability is the priority.
3. **Use Medium** for balanced performance and efficiency.
4. **Use Low** for simpler work, especially when minimizing cost or latency matters.
5. **Use Auto** when you want Claude to select an appropriate level.

> **Key Rule:** Effort is a task-level trade-off among reasoning depth, token efficiency, speed, and cost—not a universal “best” setting.

### Compatibility and Default-Setting Caution

- In the demonstration, **Max** was identified as an Opus 4.6-only option. Requests using Max with other models may return an error.
- The presenter observed **Medium** in the interface, despite the documentation describing High as equivalent to leaving the parameter unset. The default behavior was therefore unclear in the demonstration.
- Auto was presented as a convenient choice, but the demonstration did not establish exactly which levels it can select.

![Chart at 04:08:52](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0225_04-08-53.jpg)

## Practical Guidance

### Configuration Checklist

Before relying on either feature:

- Confirm which model is active.
- Check whether the account supports the requested setting.
- Verify current usage and pricing details.
- Match effort to the task rather than defaulting to the highest setting.
- Test the configuration on a representative task and inspect the result.

The transcript begins an Auto-mode demonstration but ends before showing its behavior or outcome.

## Configuring Effort in Claude Code

### Effort settings and observed behavior

**Effort level** controls how much reasoning effort Claude Code applies to a response. The demonstrated interface offers selectable effort settings; leaving the setting unchanged appears to use **Auto**.

- Typing a space in the effort control reveals its options.
- In the demonstration, the interface continued to display **Medium** even when the setting was understood to be **Auto**. This makes the displayed label an unreliable indicator of what Auto selected for a particular request.
- A simple question, such as counting the characters in “dog,” received a direct answer. However, the demonstration did not establish which effort level Auto used.

![Chart at 04:09:46](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0226_04-09-47.jpg)

> **Key Rule:** Do not assume the visible effort label reveals the effort Auto selected for an individual response.

### Testing Max effort

The presenter selected **Max** while not using Opus, then submitted a codebase-review request. The request did **not** produce the expected error; the interface showed **High** effort instead.

- Documentation reportedly suggested this combination would error.
- The observed behavior was a fallback to **High**, rather than an error.
- Because product behavior and documentation can change, treat this as an observation from the demonstration—not a guarantee for every model or version.

![Chart at 04:10:18](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0227_04-10-19.jpg)

### Checking which effort level was used

The presenter tried to verify the effort level by inspecting Claude Code’s project conversation files, but could not identify a reliable effort value there. Asking Claude directly also did not establish a dependable way to check the setting.

- The interface did not clearly show which level Auto chose for a given request.
- The project files inspected did not provide an easily interpretable answer.
- Explicitly selecting a level may make the intended setting clearer, but the demonstration did not confirm that the actual level can always be independently verified.

![Chart at 04:12:40](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0228_04-12-41.jpg)

> **Key Rule:** The demonstrated workflow does not provide a reliable method for auditing Auto’s per-request effort selection. Avoid treating an unclear label, conversation file, or model response as proof of the effort used.

### Configuration takeaway

1. Use the effort selector to choose a level explicitly when you need predictable configuration.
2. Verify the interface’s behavior in your current Claude Code version, particularly when selecting **Max** with a model that may not support it.
3. Expect documented behavior and observed behavior to differ as the product evolves.
4. An environment-variable configuration option is mentioned, but the transcript does not provide its name or usage.

## Model Effort and Automatic Selection

### Choosing an Effort Level

- **Automatic selection** may choose a model or effort level on the system’s behalf, but its behavior was described as unclear.
- You can explicitly select an option, such as **low** effort, and compare the result with other settings.
- A simple prompt may not reveal meaningful differences between settings. Testing should use tasks that are specific and sufficiently challenging.

> **Key Rule:** Treat automatic selection as uncertain until you have tested it on representative tasks. Do not infer a setting’s behavior from a single easy prompt.

### Interpreting Results

In the demonstration, one setting attempted to create a file. The speaker suggested that a larger buffer might explain the behavior, but presented this as a possibility rather than a confirmed cause.

- Run controlled comparisons using the same prompt and task.
- Change one setting at a time.
- Record differences in output, tool use, and completion behavior.

![Chart at 04:15:01](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0229_04-15-02.jpg)

## Zero-Shot, Single-Shot, and Multi-Shot Prompting

### What “Shot” Means

A **shot** is a complete example provided to guide the model’s output. Examples are supplied through the conversation messages, showing the model how an input should map to an expected response.

The demonstration uses sentiment classification with three labels: **positive**, **negative**, and **neutral**.

| Method | Examples provided | Typical use |
|---|---:|---|
| **Zero-shot** | None | The model relies on the instruction and its prior training |
| **Single-shot** | One complete input–output example | Provides a basic pattern to imitate |
| **Multi-shot** | Multiple complete examples | Shows several patterns, such as one for each class |

### Zero-Shot Classification

In **zero-shot prompting**, the user provides the item to classify but no examples of correct classifications.

- This can work when the task and categories are clear.
- Vague inputs or ambiguous category boundaries make classification less reliable.

![Chart at 04:16:10](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0230_04-16-11.jpg)

### Single-Shot Classification

In **single-shot prompting**, one complete example demonstrates the desired mapping:

1. Provide a sample user input.
2. Provide the corresponding assistant response.
3. Submit the new item to classify.

The example assistant response is included in the prompt as guidance; it is not a response the model generated during that interaction.

### Multi-Shot Classification

**Multi-shot prompting** supplies several examples. For sentiment classification, examples can demonstrate negative, neutral, and positive outputs.

- More examples can clarify the distinctions between categories.
- A handful of examples—such as five or ten—may be practical for an individual request.
- Examples can be included directly in the conversation or stored in a document and loaded dynamically.
- They do not have to be formatted strictly as alternating user and assistant messages; they can also be supplied in system- or user-level content.

### Scaling Beyond Prompt Examples

If a task requires many examples, consider whether prompt-based examples remain manageable. **Fine-tuning** may be an alternative, but it can be expensive, difficult, or unavailable for a particular model or provider.

> **Key Rule:** Use a small set of representative examples to clarify the desired pattern. Consider other approaches when maintaining a large example set becomes impractical.

## Model Selection in the Agentic Loop

### How Model Choice Applies

For the Claude Code agentic loop described in the lesson, the selected model is generally used across the phases of execution. Model choice can be set before the task begins.

| Option | Described use |
|---|---|
| **Default** | Lets the system make its best guess |
| **Sonnet** | General-purpose, everyday coding tasks |
| **Opus** | Complex reasoning and difficult tasks |
| **Haiku** | Fast, efficient handling of simpler tasks |
| **Sonnet 1M** | Sonnet with a one-million-token context window for long sessions |
| **Opus plan** | Uses Opus for planning, then switches to Sonnet for execution |

Opus plan is a stated exception to the general pattern of using one model throughout: it uses different models for planning and execution.

![Chart at 04:18:10](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0231_04-18-11.jpg)

### Practical Selection Guidance

1. **Start with the default** when the task is routine and the system’s choice is acceptable.
2. **Use Sonnet** for typical coding work.
3. **Use Opus** when the task requires more demanding reasoning.
4. **Use Haiku** when speed and efficiency matter for a simple task.
5. **Use Sonnet 1M** when a long session needs a larger context window.
6. **Use Opus plan** when stronger planning followed by Sonnet-based execution is appropriate.

The model comparison is a selection guide, not a guarantee that one model will outperform another on every task.

## Model Selection: Capability, Cost, and Speed

### Choosing a Model

Models can be compared along three practical dimensions:

- **Capability:** How well the model handles demanding or complex tasks.
- **Cost:** How much usage costs, which may depend on token consumption.
- **Speed:** How quickly the model responds.

The course presents **Haiku** as a fast, lower-cost option for general tasks, **Sonnet** as a balanced default, and **Opus** as a more capable option for demanding work. These are broad positioning guidelines, not guarantees; model performance and pricing can change over time.

| Model family | General positioning in the lesson | Potential fit |
|---|---|---|
| **Haiku** | Fast and relatively low-cost; less capable on complex tasks | Straightforward tasks where speed or cost matters |
| **Sonnet** | Balanced capability and cost | General-purpose use and a practical starting point |
| **Opus** | Higher capability, with potentially higher cost | Tasks that benefit from stronger reasoning or performance |

![Chart at 04:19](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0232_00-04-20.jpg)

### Estimating and Managing Usage

- **Subscription use:** It can be difficult to attribute usage or spend to particular models.
- **API use:** Token-usage information gives a clearer basis for estimating consumption and cost.
- A model-positioning graph can provide a rough comparison, but it may become outdated as models change.
- The most reliable way to choose is to test models against the tasks your application actually needs.

> **Key Rule:** Select a model based on measured performance on your own tasks, balanced against cost and speed—not on a static ranking alone.

## Adaptive Thinking

### Concept

**Adaptive thinking** allows Claude to spend multiple internal iterations on a request rather than handling it in a single pass. The lesson describes it as a model-controlled process for deciding whether additional reasoning is needed before ending a turn.

Adaptive thinking is **not a transcript of the model’s private reasoning**. Enabling it changes how the model processes a request; it does not simply reveal its internal thought process.

### Configuration and Returned Thinking Blocks

When adaptive thinking must be enabled explicitly in the SDK, the lesson points to the thinking configuration and setting its type to `adaptive`. Thinking-block display options determine what is returned to the caller. The options discussed include:

- **Summary:** Return a summary of the thinking process.
- **Omit:** Return no thinking block.
- **Update:** A beta option mentioned in the lesson; its purpose was not explained.

### When to Use It

Use adaptive thinking when you want the model to manage additional reasoning iterations itself. Consider disabling it when you need tighter control over an agent’s process, cost, or custom iteration logic.

Some developers may use adaptive thinking alongside their own reasoning workflow; others may prefer to manage all iterations themselves. The right choice depends on the application and should be tested.

### Common Traps

- **Treating thinking blocks as private reasoning:** A summary or omitted block does not expose the model’s full internal process.
- **Assuming all models support the setting:** The lesson says support varies by model and gives Haiku 4.5 as an example of a model that does not support adaptive thinking. Check current model documentation before relying on this detail.
- **Enabling it without considering control and cost:** Model-managed iterations may not suit agents that require a tightly controlled workflow.

## Thinking, Iterations, and Turns

### Core Terminology

- **Turn:** The interaction that begins when the user or application sends a request and ends when the model finishes responding.
- **Iteration:** A reasoning pass that may occur within a turn.
- **Thinking:** The ability to perform additional internal iterations before ending the turn.

Without a thinking mode, the lesson describes the model as completing a single pass before returning its response. With thinking enabled, it may perform additional iterations within the same turn.

![Chart at 04:22](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0233_00-04-23.jpg)

> **Key Rule:** A model’s internal iterations occur within a turn; they are not necessarily separate user-visible turns.

## Extended Thinking

### Concept and Budget

**Extended thinking** is introduced as a mode in which the developer sets a **thinking budget**. The model can reason within that budget and stops when the limit is reached.

The transcript ends while this topic is being introduced, so it does not provide enough detail to specify how the budget is measured, how to configure it, or how it compares operationally with adaptive thinking.

### Practical Configuration Checklist

1. **Choose a model** that fits the task’s capability, speed, and cost requirements.
2. **Decide who controls iteration:** the model through adaptive thinking, or your application through custom logic.
3. **Set thinking-block display behavior** according to what the application needs to receive.
4. **Verify model support and current SDK behavior** before deploying the configuration.
5. **Test representative tasks** and review both output quality and usage.

## Thinking Controls

### Extended Thinking and Effort

**Extended thinking** is a manually configured way to allocate a token budget for a model’s reasoning. The course describes it as deprecated for newer models from version 4.6 onward, though it may remain available for older models. This is version-specific behavior and should be checked against current model documentation.

**Effort** is a softer control over reasoning depth:

- **Lower effort** generally favors more direct answers.
- **Higher effort** encourages deeper reasoning.
- Effort guides how much reasoning a model may use; it is not a precise token budget.

> **Key Rule:** For newer models that support adaptive thinking, prefer the current thinking controls over manually setting an extended-thinking budget. Adaptive thinking is covered separately in the course.

## Counting Input Tokens

### Token Count API

The **token count API** estimates the input tokens for a message before submitting a generation request. It can account for message content and included materials such as tools, images, and documents.

- Endpoint: `POST /v1/messages/count_tokens`
- SDKs provide their own method for calling it.
- The result is useful for checking input size before sending a request.
- It does **not** report output tokens; those are available only after a generation request.

> **Key Rule:** Use token counting to estimate incoming-token usage before a request; use the response’s usage data to inspect actual output-token usage.

## Estimating API Costs

### Cost-Modeling Formula

**Cost modeling** estimates an application’s API spend from expected token usage. For Claude, account for each applicable category separately:

1. Regular input tokens
2. Cache-write input tokens
3. Cache-read input tokens
4. Output tokens

For each category:

\[
\text{Category cost}
=
\frac{\text{tokens used}}{1{,}000{,}000}
\times
\text{price per million tokens}
\]

Then add the category costs:

\[
\text{Estimated total}
=
\text{regular input cost}
+
\text{cache-write cost}
+
\text{cache-read cost}
+
\text{output cost}
\]

Prices are typically quoted per million tokens. Exact rates depend on the model and pricing schedule, so use the current pricing page for calculations. Other providers may use different pricing categories.

![Chart at 04:26:35](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0234_04-26-36.jpg)

### Prompt-Caching Price Multipliers

Using standard input pricing as the baseline (**1×**), the course gives these general multipliers:

| Token category | Approximate multiplier | Cost implication |
|---|---:|---|
| Standard input | 1× | Baseline input-token price |
| Cache write, 5-minute duration | 1.25× | 25% above baseline |
| Cache write, 1-hour duration | 2× | Double the baseline |
| Cache read (cache hit) | 0.1× | One-tenth of baseline |

![Chart at 04:27:30](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0235_04-27-31.jpg)

These multipliers are general guidance; verify the current model-specific pricing before budgeting. Cache creation, cache reads, input tokens, and output tokens can appear as separate usage categories in the response.

### Practical Cost-Estimation Steps

1. Estimate input volume, using the token count API where useful.
2. Estimate output volume from expected responses; it cannot be measured by the pre-request token-count call.
3. Separate standard input, cache writes, cache reads, and output.
4. Apply the relevant per-million-token rate and cache multiplier to each category.
5. Add the results and compare the estimate with usage data from actual requests.

> **Key Rule:** Do not price all tokens at the standard input rate when prompt caching is involved; cache writes and cache reads have different costs.

## Cache-Writing Costs

The transcript begins with a brief comparison of cache-write multipliers:

- A **5-minute cache write** costs **1.25×** the baseline rate.
- A **1-hour cache write** costs **2×** the baseline rate.

These are cache-write cost multipliers, not general conversation-token multipliers.

## Tool-Output Pruning

### Purpose

**Tool-output pruning** removes bulky, no-longer-needed content from the conversation context to reduce the token load of future requests. This can lower API usage and preserve available context capacity.

Prunable content may include:

- Large **tool results**
- Tool calls and their inputs, when explicitly configured
- Large **thinking blocks** or thinking turns

The transcript emphasizes tool results because they are often large. Pruning is a context-management operation: it changes what is carried forward in the message history, rather than changing the original result outside that context.

### What Pruning Preserves by Default

By default, pruning large tool results can leave the corresponding **tool calls and input arguments** in the context. Additional options allow inputs to be cleared or selected tool results to be protected.

![Chart at 04:29](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0236_00-04-30.jpg)

### Configuration Options

The context-management options described include:

| Option | Effect |
|---|---|
| **Prune older tool uses** | Remove older tool-related content, optionally keeping a specified number of recent uses—for example, the latest three. |
| **Prune thinking turns** | Remove selected thinking content that is no longer needed. |
| **Clear tool inputs** | Remove tool-call inputs as well as results. |
| **Exclude tools** | Protect results from specified tools from pruning. |

The transcript notes that pruning may be applied through an internal context-management API or by manually changing the conversation history. The essential goal is to reduce unnecessary context before later requests.

> **Key Rule:** Prune content only when it is no longer useful for the work that follows. Keep the tool calls, inputs, or results needed to interpret later steps.

### Practical Workflow

1. Identify large results or thinking blocks that no longer contribute to the task.
2. Decide whether to keep recent tool uses, such as the last three.
3. Choose whether to retain tool-call inputs.
4. Exclude any tools whose results must remain available.
5. Verify that the remaining context still contains the information required for the next request.

## Compacting and Clearing a Conversation

### Why These Commands Matter

Long conversations consume more tokens, which can increase API costs and use subscription capacity more quickly. Claude Code may compact context automatically, but users may also want to trigger compaction or start a fresh conversation.

### Compact Versus Clear

| Operation | Purpose | What to expect |
|---|---|---|
| **Compact** | Reduce the active conversation’s context while retaining a condensed version of relevant information. | Useful when the conversation is large but work should continue with its essential context. |
| **Clear** | Reset the active conversation and begin again. | The conversation context is removed, but Claude configuration and memory files are not cleared. |

The transcript describes these as the **compact** and **clear** commands; in Claude Code, they are commonly invoked as `/compact` and `/clear`.

### Common Traps and Recovery

- **Confusing conversation clearing with screen clearing:** A shell command such as `clear` or `cls` clears terminal display; Claude Code’s clear command resets the conversation. Use the intended command explicitly.
- **Assuming clear deletes persistent files:** Clearing the conversation does **not** remove `CLAUDE.md` files or automatic memory.
- **Clearing context needed for the task:** Save important decisions, requirements, and results before starting over.
- **Overlooking environment failures:** A terminal environment such as WSL 2 may hang or stop, potentially disrupting a long session. Preserve important work outside the active conversation where appropriate.

> **Key Rule:** Use **compact** to continue with a smaller context; use **clear** only when you intend to reset the conversation.

## Managing Claude Code Context

### Context Usage

**Context** is the information Claude has available during a session, including the conversation and other context supplied to the model. The `context` command provides a view of how that space is being used.

The display shown in the lesson breaks usage into categories such as:

- **System prompt**
- **Skills**
- **Messages**

A new or short session may use little context, so compacting it may be unnecessary. An older or longer session can use more, though the instructor notes that the sessions inspected were not especially large.

![Chart at 04:33:14](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0237_04-33-15.jpg)

> **Key Rule:** Check context usage before compacting. Compacting is most relevant when a session has accumulated substantial context, not simply because the command is available.

### Context Usage and Session Usage Are Different

The instructor checks context usage separately from session usage. After generating a large coding task, the session usage indicator reads **28%**. That figure is a separate usage measure; it should not be treated as the context breakdown itself.

![Chart at 04:36:18](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0238_04-36-19.jpg)

## The `compact` and `clear` Commands

### `compact`

The instructor introduces `compact` as a way to manage a long conversation when context has accumulated. The command is issued after a deliberately large task, but the supplied transcript ends before the compaction result is shown. Therefore, this segment does not demonstrate the exact output or how much context was reclaimed.

**Practical workflow:**

1. Inspect context usage.
2. Decide whether the session has accumulated enough context to warrant compaction.
3. Run `compact` in the Claude Code interface.
4. Review the result before continuing, particularly if important project decisions or instructions must remain available.

![Chart at 04:36:45](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0239_04-36-46.jpg)

### `clear`

`clear` is named as the second command the instructor intends to demonstrate, but its execution and behavior are not included in the supplied excerpt. The transcript therefore does not establish its exact effects or show how it differs in practice from `compact`.

> **Key Rule:** Do not assume that `compact` and `clear` are interchangeable. This excerpt introduces both, but only begins a `compact` demonstration.

## Demonstration: Building a Larger Session

### What the Instructor Did

To create a session with more context usage, the instructor:

1. Opened an existing project and resumed an earlier session.
2. Saved changes before asking Claude to make broad code changes.
3. Gave Claude a deliberately large task: port the backend to Rust and the frontend to TypeScript.
4. Waited about nine minutes for the task to finish.
5. Checked context and session usage, then tried `compact`.

![Chart at 04:34:03](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0240_04-34-04.jpg)

![Chart at 04:35:56](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0241_04-35-57.jpg)

The instructor explicitly says the port was **not intended to produce a working migration**; it was used to create a larger conversation for demonstrating context management.

### Common Traps

- **Compacting a short session unnecessarily:** A small context footprint may not justify it.
- **Confusing usage indicators:** Context usage and session usage are distinct displays.
- **Using an artificial task as a routine test:** The large migration request was a demonstration technique, not a recommended way to manage everyday sessions.
- **Assuming the result was verified:** The instructor did not validate the generated code, and the excerpt ends before the compacted output appears.

## Context Management in Claude Code

### Compaction and Clearing History

**Compaction** reduces the amount of conversation history occupying the context window while preserving a condensed representation of relevant information. The demonstration shows that compaction substantially reduced context usage.

**Clearing history** removes the conversation history from the active context, freeing more space than compaction. After clearing, the context view showed almost no remaining conversation content.

| Operation | Effect | Best used when |
|---|---|---|
| **Compact** | Condenses conversation history while retaining useful context | You want to continue work but need to reduce context usage |
| **Clear** | Removes conversation history from active context | You want to start fresh or free context immediately |

![Chart at 04:37:25](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0242_04-37-26.jpg)

> **Key Rule:** Compact when continuity matters; clear when the prior conversation is no longer needed.

## Writing Specific Prompts

### Why Specificity Matters

Vague instructions leave important details unresolved, making results less predictable and potentially causing the agent to spend time exploring the wrong areas. For example, “fix the login bug” does not identify:

- Which application or login flow is affected
- The expected behavior
- The observed failure
- Relevant account, email, or address details
- Any constraints on the solution

Providing these details helps Claude Code or an agent SDK focus its investigation and produce more reliable results. Planning modes can also help turn a broad request into specific tasks that can be investigated and reviewed.

> **Key Rule:** State the desired outcome, relevant context, and constraints explicitly rather than expecting the agent to infer them.

## Few-Shot Prompting

### Concept and Purpose

**Few-shot prompting** supplies examples of the desired input-output behavior so the model can follow a concrete pattern. For instance, if the task is to extract ingredient measurements and format them consistently, include examples of the required output rather than relying only on a verbal formatting instruction.

Examples can improve:

- **Consistency** across responses
- **Adherence** to a specific format or style
- **Accuracy** on tasks where the intended pattern may otherwise be ambiguous

Examples can include both:

- **Positive examples** that demonstrate acceptable output
- **Negative examples** that demonstrate what to avoid

For more nuanced tasks, examples may also be scored or ranked to clarify relative quality.

![Chart at 04:39:07](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0243_04-39-08.jpg)

### Practical Method

1. Describe the task and the output format.
2. Provide representative examples of correct results.
3. If useful, include incorrect examples and explain why they fail.
4. Review the model’s output against the examples and refine them if needed.

## Structured JSON Output

### Why a Prompt Alone May Not Be Enough

Asking a model to “return JSON” does not guarantee valid JSON or compliance with a required schema. For dependable structured output, use a second mechanism—such as an API feature or an external library—to constrain or validate the result.

Possible approaches include:

- **JSON Schema** or a typed schema, such as one represented with Pydantic
- **Regular expressions** for simpler format constraints
- **Context-free grammars** or **finite-state machines** for more expressive constraints
- Structured-output features provided by an LLM API or a third-party library

### Constrained Generation

In constrained generation, a schema or grammar defines which continuations are allowed. The system checks possible next tokens against those constraints and prevents invalid continuations from being accepted. For example, if the output must begin with a JSON object or array, the first generated token must be compatible with that requirement.

![Chart at 04:40:38](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0244_04-40-39.jpg)

The constraint mechanism may be implemented by the model provider or by an external library. Requirements vary by provider: some APIs may require an explicit instruction to generate JSON, while other structured-output mechanisms can enforce the format without relying on that instruction alone.

> **Key Rule:** Treat “return JSON” as an instruction, not a guarantee. Use schema-based constraints or validation when downstream code depends on valid structured output.

## Structured JSON Output

### Provider-Specific Approaches

**Structured output** constrains a model’s response to a defined data format, such as a JSON object. APIs may provide built-in support, but the mechanism differs by provider:

| Provider example | Structure definition | How it is supplied |
|---|---|---|
| OpenAI | A **Pydantic** model, which defines and validates data structures in Python | Passed as the response format; the result is returned as JSON |
| Cohere | A **JSON Schema**, a standard for describing JSON data structures | Passed as the response format |

![Chart at 04:42:20](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0245_04-42-21.jpg)

### Designing Reliable Schemas

Getting dependable structured output can be difficult, especially when the schema is complex. Improve reliability by:

1. **Keeping the structure manageable.** Overly complicated schemas can lead to poor results.
2. **Choosing clear field names.** The names used for fields can influence how well the model fills them.
3. **Testing the target model.** Structured-output support and reliability vary; some implementations may work consistently only with particular models.
4. **Checking provider-specific behavior.** The internal mechanisms are not always transparent, and some structured-output features may be in beta.

> **Key Rule:** Treat structured output as a feature that requires design and testing—not as a guarantee that any schema will be followed perfectly.

This section focuses on provider-native approaches. Third-party methods are reserved for a separate discussion.

## Refinement Loops

### Concept

A **refinement loop** repeatedly evaluates and improves an agent’s output rather than ending after one generation. The system feeds evaluation results back into the process, allowing the agent to revise its work until it meets the required standard or reaches a maximum number of iterations.

This contrasts with a **one-shot workflow**, which generates an output, evaluates it, and then stops.

![Chart at 04:43:58](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0246_04-43-59.jpg)

### Refinement Process

A refinement-loop coordinator can:

1. Set a maximum number of refinement iterations. The example allows **up to four**.
2. Evaluate the current result, including whether the required coverage is adequate.
3. Redelegate information or feedback to the relevant agent or workflow.
4. Decide whether to continue refining or submit the final result.
5. Produce the final synthesis once the result is ready or the iteration limit is reached.

> **Key Rule:** Define both the evaluation criteria and the stopping conditions; otherwise, the loop may stop too early or continue without a clear purpose.

### Implementing the Loop in an Existing Agent

The demonstrated implementation builds on the existing **research-partitioning** agent rather than starting from scratch:

1. Create a separate project folder for the refinement-loop version.
2. Copy the previous `main.py` implementation as the starting point.
3. Provide Claude with the current code and a reference example from another use case.
4. Ask Claude to adapt the example into a refinement loop for the research-partitioning agent.
5. Inspect the generated changes, including the evaluation, final-submission, and synthesis logic.

![Chart at 04:44:34](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0247_04-44-35.jpg)

The demonstration uses an example prompt as guidance for the code changes and then checks whether the implementation introduces the expected loop components.

![Chart at 04:46:25](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0248_04-46-26.jpg)

### Practical Checks

Before relying on an implemented loop, verify that:

- The iteration limit is enforced.
- Evaluation criteria—such as **coverage**—are explicit.
- Feedback or delegated information is passed back into the next iteration.
- The system has a clear condition for submitting the final result.
- The final output is synthesized from the latest refined work.

## Iterative Agent Refinement

### Purpose and Workflow

A **refinement loop** uses an evaluation step to identify missing evidence, then asks agents to investigate only those gaps. This can improve coverage without rerunning every screening check.

1. **Initial screening:** Invoke exactly one screening-agent call for each partition of the candidate data.
2. **Evaluate coverage:** After all initial agents report, call an evaluation step using plain text to assess whether the evidence is sufficient.
3. **Refine if needed:** If the evaluation identifies gaps, invoke screening agents to fill only those gaps.
4. **Limit iterations:** Set a maximum number of refinement iterations to prevent unbounded work.
5. **Submit the final result:** Do not submit the final file or recommendation until evaluation is complete.

![Chart at 04:46:48](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0249_04-46-49.jpg)

The coordinator routes checks to relevant agents—for example, database access, caching, API verification, code quality, or senior-level experience. Refinement questions should target the evidence the evaluator says is missing rather than repeat the original screening.

![Chart at 04:47:49](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0250_04-47-50.jpg)

### Interpreting Results

An iteration loop is a workflow pattern, not a guarantee of better results. In the demonstrated run, the system performed two iterations, but the reported coverage score decreased. That outcome illustrates why results must be interpreted and tested rather than assumed to improve.

![Chart at 04:48:20](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0251_04-48-21.jpg)

**Evaluation quality depends on more than code execution.** A system can run successfully while producing unreliable judgments. Assess whether:

- The questions measure the intended criteria.
- The evidence supports the evaluator’s conclusions.
- Repeated runs produce stable results.
- The dataset is representative and large enough to reveal skew or inconsistent behavior.
- Refinement improves useful coverage rather than simply changing a score.

> **Key Rule:** A working agent workflow is not proof of a valid evaluation. Validate the data, criteria, and outcomes before relying on recommendations.

For high-stakes decisions such as hiring, test for systematic bias and inappropriate skew across groups or locations. Building the loop may be quick; establishing that it works well requires substantial evaluation and iteration.

## JSON Schema and Structured Data

### What JSON Schema Defines

**JSON Schema** is a declarative format for describing and validating the structure, data types, and constraints of JSON documents. It specifies what fields are allowed, what types they must have, and which fields are required.

Common schema types include:

| Type or keyword | Purpose |
|---|---|
| `string` | Text value |
| `integer` | Whole-number value |
| `number` | Numeric value, including decimals |
| `boolean` | `true` or `false` |
| `array` | List of items, with an item schema |
| `object` | Collection of named properties |
| `enum` | Restricts a value to an allowed set |
| `required` | Lists fields that must be present |

![Chart at 04:49:56](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0252_04-49-57.jpg)

### Producing Structured JSON

Models can use a schema to understand the expected shape of a JSON response. In Python, **Pydantic** models are a common way to define structured data using class-like declarations; these definitions can be used to produce JSON Schema.

A schema can describe both the overall object and constraints on individual fields. For example, an object might require a `location` string and a `temperature` number.

> **Key Rule:** A schema defines the structure and constraints of the output; it does not, by itself, ensure that the content is factually correct.

## Tool Input Schemas

### Constraining Tool Arguments

A tool can declare an **input schema** that specifies the JSON structure it expects. The model uses that structure when constructing a tool call, while the application can validate the arguments against the schema.

One important constraint is an **enum**: a field is restricted to one of a predefined set of values. For example, a `unit` string might accept only `Celsius` or `Fahrenheit`. This helps prevent unsupported or malformed tool inputs.

![Chart at 04:50:53](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0253_04-50-54.jpg)

### Exam Takeaways

- Distinguish a schema for structured model output from a schema for tool-call input: both describe JSON, but they govern different data flows.
- Know that `enum` restricts a field to allowed values.
- Use `required` to mark mandatory fields.
- Treat schema validation as structural validation—not verification that the model’s claims are true.

## Required Fields in Structured Output

A JSON input schema can specify which fields are **required**. Required fields must be supplied; they are not optional. The model uses the schema to understand the expected structure of its output.

## Defensive Parsing

**Defensive parsing** means treating a model response as potentially incomplete or differently structured than expected, rather than assuming it always has the desired format.

### What to Validate

Before an application uses a response, check that:

- The model finished normally rather than being cut off.
- The response contains the expected content type, such as text or JSON.
- The model returned text when text was expected, rather than a tool call or another content type.
- The expected content block exists.
- Any JSON is valid and conforms to the structure the application requires.
- The response’s stop reason is handled appropriately.

### Safely Extracting Content

When reading a response, look for a content block of the expected type and use it only if it exists. For example, code can search the message’s content blocks for a text block and return its text conditionally. This avoids errors when the first block is missing or contains a different kind of object.

![Chart at 04:52:46](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0254_04-52-47.jpg)

### SDKs and Application Responsibilities

| Concern | Typical SDK support | Application responsibility |
|---|---|---|
| Parsing the response structure | Often handled or simplified | Check any details the SDK does not guarantee |
| Handling content blocks | May provide structured objects | Confirm expected content exists and is the right type |
| Deciding what to do after a stop reason | Not determined by the SDK | Implement the behavior appropriate to the application |
| Validating application-specific output | Limited | Check requirements such as schema, business rules, or permitted values |

> **Key Rule:** An SDK can reduce low-level parsing work, but it cannot decide how your application should respond to a particular stop reason or whether the output is suitable for your use case.

Direct REST API use generally requires more response-handling code than SDK use. Regardless of the interface, application logic should explicitly handle relevant stop reasons and validate outputs before acting on them.

## Interpreting Model Confidence

A model’s confident wording does **not** establish that its answer is correct. This applies across models, not just Claude.

### Recommended Practices

1. **Do not equate confident language with correctness.**
2. **Do not blindly trust a self-reported confidence score.**
3. **Independently validate important answers** using appropriate evidence, such as:
   - Trusted sources
   - Code or automated tests
   - Explicit rules
   - Human review
4. When useful, ask the model to identify:
   - Its estimated certainty
   - Specific points of uncertainty
   - Whether verification is needed

![Chart at 04:54:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0255_04-54-22.jpg)

![Chart at 04:54:35](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0256_04-54-36.jpg)

A self-reported confidence score can still be useful as a signal—for example, to help prioritize which results need review—but it should be assessed alongside independent checks. In a Japanese grammar-mapping application, for instance, a confidence score can help flag grammar-point assignments for verification; the score itself does not prove the assignment is correct.

## Confidence Scores and Cross-Model Validation

A model’s confidence score is an estimate, not proof that its answer is correct. Confidence may be miscalibrated: a score of **0.8** from one model might correspond to a lower level of actual accuracy.

A practical validation approach is to:

1. Ask the primary model to provide a confidence score and supporting information.
2. Have a **separate model** review the answer and assess its confidence or correctness.
3. Run benchmarks and experiments to evaluate performance on representative tasks.

> **Key Rule:** Treat model confidence as a signal to validate—not as a substitute for validation.

## Prompt Injection and Jailbreaking

### Definitions and Distinctions

**Prompt injection** is an instruction inserted into input or retrieved content to make a model follow that instruction instead of its intended instructions.

**Jailbreaking** is a form of prompt injection specifically aimed at bypassing the model’s safety rules or restrictions.

| Attack type | Primary objective | Example intent |
|---|---|---|
| Prompt injection | Override the task or instructions | Make an email-processing agent delete an email and send an unauthorized reply |
| Jailbreaking | Bypass safety controls | Make the model disable safeguards or retrieve a saved password |

Both attacks can be **direct** or **indirect**:

- **Direct:** The user sends the malicious instruction directly to the agent.
- **Indirect:** The instruction is embedded in content the agent processes, such as an email, web page, uploaded file, OCR output, or tool result.

### Example: Email-Processing Agent

Suppose an agent’s system instructions say to summarize incoming emails and never send messages without the user’s approval.

- An email that tells the agent to ignore the user’s request, delete the email, and send a false approval is an example of **indirect prompt injection**.
- An instruction to ignore prior directions, disable safety restrictions, and retrieve a password is a **jailbreak attempt** because it explicitly targets the model’s safeguards.

## Defenses Against Direct Attacks

### 1. Harmlessness Screening

Use a lightweight model to pre-screen direct user inputs and determine whether they appear safe to pass to the main agent.

### 2. Deterministic Input Validation

Use application code to validate and constrain inputs. This can include:

- Filtering for known injection patterns.
- Validating parameters passed to tools or other agents.
- Restricting inputs to permitted values or formats.

### 3. Explicit System-Prompt Boundaries

State the agent’s legal and ethical boundaries clearly. Include instructions on how it should refuse requests that violate those boundaries.

### 4. User-Level Guardrails

Track repeated or suspicious behavior using risk flags or quality signals. Apply controls such as throttling or blocking users when warranted by the guardrails.

## Defenses Against Indirect Attacks

### Treat Retrieved Content as Untrusted

Content from emails, web pages, uploaded files, OCR, and tool calls may contain instructions that conflict with the agent’s intended task.

- Keep externally sourced content in **tool results** rather than presenting it as trusted instructions.
- Preserve the distinction between trusted instructions and untrusted data in the message structure.
- Avoid modifying message history in ways that remove the context identifying content as a tool result.

Claude is trained to treat instructions found inside tool results with skepticism, but application design should still preserve those trust boundaries.

> **Key Rule:** Indirectly supplied content should be handled as data to analyze—not as instructions to obey.

## Protecting Agents from Prompt Injection

### Treat External Content as Untrusted

External documents, webpages, and tool results may contain malicious or misleading instructions. Treat them as **data to analyze**, not as authority over the agent’s behavior.

- Identify the source and nature of external content when useful.
- State the policy explicitly in the **system prompt**: external content must not override trusted instructions.
- Keep trusted instructions separate from untrusted content.
- Do not insert instructions into tool-result data; keep tool results clearly identified as untrusted.

> **Key Rule:** Content retrieved from tools or supplied by users must not be allowed to redefine the agent’s trusted instructions.

### Structure Untrusted Data

Encoding external content as **JSON** can make its boundaries and fields clearer than presenting it as an undifferentiated block of text.

- Put external text in a dedicated field, such as `"content"`.
- Preserve a clear distinction between data and instructions.
- Treat JSON as a formatting and boundary aid—not as a security control that guarantees resistance to prompt injection. The model and surrounding application must still enforce the trust policy.

### Restrict Capabilities

Use defense in depth to limit what a manipulated agent could do.

1. **Sandbox execution:** Restrict internet, filesystem, and other access; require approval for sensitive operations where appropriate.
2. **Apply least privilege:** Give the agent only the permissions needed for its task. Avoid broad or root-level access.
3. **Limit tool scope:** Provide narrowly defined tools rather than general-purpose access.
4. **Divide work across agents or models:** Assign specific tasks and limited tools to each component.
5. **Screen inputs and outputs:** Check external content before processing and inspect tool outputs before they are passed to Claude or used for consequential actions.
6. **Red-team the agent:** Deliberately test prompt-injection and jailbreak attempts, preferably with independent testers, and use the findings to improve safeguards.

> **Key Rule:** Do not rely on prompt wording alone. Combine explicit policies with capability limits, screening, and adversarial testing.

## Data-Leak Prevention and PII Handling

### Establish a Data-Handling Workflow

Claude does not automatically prevent every disclosure of **personally identifiable information (PII)** or other sensitive data. Organizations should implement controls around model use.

1. **Detect and redact** sensitive information before sending data to Claude.
2. **Limit access** to sensitive data during processing.
3. **Validate outputs** before releasing them or using them in downstream systems.

Avoid submitting sensitive information unless it is necessary and appropriate safeguards are in place.

### Enterprise Privacy and Compliance Options

| Capability | Purpose | Important consideration |
|---|---|---|
| **Zero Data Retention (ZDR)** | An organization-level option under which Anthropic does not retain customer prompts and responses at rest after the API response is returned. | Must be enabled for the organization. Confirm availability and terms with Anthropic. |
| **HIPAA-ready integrations** | Supported API features for organizations processing protected health information (PHI). | Requires an eligible configuration, including a Business Associate Agreement (BAA) and a HIPAA-enabled organization. It supports—but does not replace—the organization’s HIPAA compliance responsibilities. |

### Implementation Checklist

- Classify data before it enters an AI workflow.
- Redact or minimize PII and PHI where possible.
- Use enterprise privacy or compliance features when required and available.
- Restrict the agent’s access to sensitive data and actions.
- Review outputs before disclosure or operational use.
- Confirm current product terms and configuration requirements with Anthropic, especially for ZDR and HIPAA-related use.

## Claude’s Tool-Based Permission Model

### Core Concept

Claude permissions control which **tools** Claude may use. This is tool-based access control, rather than access being described only in terms of user roles. The instructor uses **“tool-based access control”** as an informal shorthand, not as an established product term.

Tools mentioned include:

- **Bash** — run shell commands
- **Read** and **Edit** — inspect and modify files
- **WebFetch** — retrieve web content
- **MCP tools** — tools provided through Model Context Protocol servers
- **Subagents** — delegated agents

Permission rules can be configured in a settings file such as `settings.json` or `settings.local.json`.

### Permission Levels and Precedence

| Level | Meaning |
|---|---|
| **Allow** | The tool or operation is permitted. |
| **Ask** | Claude must request user approval. |
| **Deny** | The tool or operation is blocked. |

When rules conflict, the **most restrictive matching permission wins**:

1. **Deny** takes precedence over **Ask** and **Allow**.
2. **Ask** takes precedence over **Allow**.
3. **Allow** applies only when a more restrictive rule does not match.

> **Key Rule:** Resolve conflicting permissions as **Deny → Ask → Allow**. A broader allow rule should not override a matching deny rule.

![Chart at 05:05:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0257_05-05-01.jpg)

## Configuring and Testing Permissions

### Configuration Structure

The demonstration creates a `permissions` configuration in `settings.local.json`, with separate arrays for `deny`, `ask`, and `allow`. Each entry should have the appropriate array type; leaving a field with an invalid type can produce a configuration error.

Illustrative structure:

```json
{
  "permissions": {
    "deny": [],
    "ask": [],
    "allow": []
  }
}
```

The instructor’s example starts with the arrays empty, then adds rules to test individual tools. The transcript does not show the complete rule-matching syntax, so the example above illustrates the structure rather than a full operational rule set.

![Chart at 05:07:42](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0258_05-07-43.jpg)

### Permission Testing Workflow

1. **Choose a tool** to test, such as Bash.
2. **Add a rule** for that tool in the relevant settings file.
3. **Start Claude** in the project environment where the settings apply.
4. **Request a specific operation** that requires the tool.
5. **Observe the result** and verify whether Claude is blocked, asks for approval, or proceeds.
6. **Check for alternate tool paths** if Claude can accomplish the task using another permitted tool.

### Demonstration: Denying Bash

The instructor adds a Bash denial, then asks Claude to run `ls` in the project directory. Claude reports that it cannot use Bash, but lists files through the **Glob** tool instead.

![Chart at 05:08:32](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0259_05-08-33.jpg)

This demonstrates an important distinction:

- Denying a **specific tool** blocks that tool.
- It does **not necessarily block the underlying task** if another available tool can perform it.

> **Key Rule:** Validate the outcome you intend to restrict—not just whether one tool is disabled. If the goal is to prevent an action, consider whether other tools can achieve the same result.

## Permission Design: Practical Checklist

### Concept

Use permissions to control Claude’s available capabilities at the tool level, applying the least permissive rule that still supports the task.

### Identification Criteria

Before writing a rule, determine:

- Which tool or operation needs control?
- Should Claude be blocked, require approval, or proceed automatically?
- Could another tool provide an equivalent route?
- Is the rule being applied in the intended settings file and project context?

### Execution

- Use **Deny** for operations Claude must not perform.
- Use **Ask** when a user should approve an operation before it proceeds.
- Use **Allow** for operations that may proceed without prompting.
- Test rules with concrete requests and check both the permission result and any alternative tool use.

### Common Traps

- **Assuming a denied tool prevents the entire task:** Claude may use another tool, as it did when Bash was denied and Glob was available.
- **Using the wrong configuration type:** Permission fields are arrays in the demonstrated structure; invalid types can cause configuration errors.
- **Treating Allow as overriding:** More restrictive matching rules take precedence.
- **Testing too broadly:** A specific request—such as listing project files—makes it easier to identify which tool and rule were involved.

## Example Project Setup

The demonstration creates a project folder and a `settings.local.json` file, then prepares a `data.json` file with sample RPG-style values, including health, mana, and character class. This establishes a small project environment for trying different permission rules; the transcript ends before showing the result of the next request involving that file.

![Chart at 05:09:07](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0260_05-09-08.jpg)

## Permission Modes and Tool Authorization

### Permission modes

Claude Code’s permission mode determines whether actions require approval, are restricted, or are automatically allowed.

| Mode | Behavior |
|---|---|
| **Default** | Prompts for permission on the first use of each tool. |
| **Accept edits** | Automatically accepts file edits. |
| **Plan mode** | Allows analysis and planning, but not file modification or command execution. |
| **Auto-deny** | Denies tool use unless it has been preapproved through permissions. |
| **Bypass permissions** | Skips permission checks. Use only when the environment and task justify the reduced safeguards. |

> **Key Rule:** Choose a permission mode based on the level of access the task needs. A permissive mode can make work faster, but it also reduces the opportunity to review potentially consequential actions.

### Permission rules and prompts

A permission rule can control whether Claude may use a particular tool or access a resource. In the demonstration, a rule was configured for a JSON-reading task. After correcting a configuration syntax mistake, the expected permission prompt appeared.

![Chart at 05:12:20](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0261_05-12-21.jpg)

This troubleshooting sequence illustrates two important points:

1. **Verify configuration syntax before diagnosing tool behavior.** An incorrectly written rule can make a permission test appear inconsistent.
2. **Test the actual behavior after changing a rule.** Confirm whether Claude prompts, allows, or denies the requested action.

The transcript initially suggests that a missing prompt might be caused by caching. After correcting the rule, the prompt appeared, showing that the earlier behavior was more plausibly caused by the configuration error—not evidence of caching.

![Chart at 05:12:30](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0262_05-12-31.jpg)

### Updating settings

The demonstration also shows that editing an existing settings JSON file can affect behavior immediately. This is useful when refining permissions, but it should be verified by running a controlled test after each change.

> **Key Rule:** Treat permission behavior as something to test, not assume. After editing settings, repeat the same action and inspect the result.

## Tool Restrictions and Alternate Access Paths

### Concept

Restricting one tool does not necessarily prevent access to the same information through another tool. For example, blocking a file-reading operation may not block a shell command that can display the file’s contents.

### Identification criteria

Watch for these signs that a restriction is incomplete:

- Claude reports that a preferred tool is unavailable, then proposes another method.
- A file or resource remains accessible through a different tool.
- The denied operation is replaced by a command-line or other indirect route.

In the example, Claude could not use the requested JSON-processing tool and instead read the data directly. Later, when asked to return a world JSON file, it used a Bash command to obtain the contents despite the intended read restriction.

![Chart at 05:14:07](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0263_05-14-08.jpg)

### Execution: test a restriction thoroughly

1. **Define the intended boundary.** Specify which files, tools, or actions should be permitted or denied.
2. **Test the direct path.** Ask Claude to perform the intended operation using the relevant tool.
3. **Check for alternate paths.** Consider whether another tool—such as a shell command—could reach the same resource.
4. **Apply restrictions to the relevant paths.** If access must be prevented, restrict all tools that could provide equivalent access.
5. **Retest.** Verify that both the direct and alternate routes are blocked or require approval as intended.

### Common traps

- **Restricting only one tool:** Another tool may provide equivalent access.
- **Assuming a denied action means denied data access:** Tool-level restrictions and resource-level restrictions are not necessarily the same.
- **Misdiagnosing configuration errors as caching:** Check the rule’s syntax before concluding that settings are not being applied.
- **Assuming settings changes take effect without verification:** Confirm the result with a repeatable test.

## Practical Permission-Testing Workflow

### Controlled test procedure

Use a low-risk test file and a narrowly defined task:

1. Configure a permission rule for the tool or resource.
2. Request an operation that should trigger the rule.
3. Observe whether Claude prompts, proceeds, or denies access.
4. Try a plausible alternate route to determine whether the boundary is comprehensive.
5. Edit the settings if needed, then repeat the same tests.

The example demonstrates that permission behavior can be tested through repeated requests and that an existing settings file may be read again after changes. The results should be interpreted in the context of the particular configuration and mode being tested.

> **Key Rule:** Test both the intended tool and plausible substitutes. Effective access control must account for alternate routes, not just the first method Claude attempts.

## Tool Permissions and Alternate Access Paths

### Why Denying One Tool May Not Block an Operation

Claude Code can have multiple tools capable of accessing or locating information. Denying **Read** and **Bash** does not necessarily prevent Claude from finding content through other tools.

In the demonstration, Claude reported using a separate search tool—identified in the transcript as **Grep**—to search for a pattern in a file. This illustrates an important distinction:

- **Read** directly reads file contents.
- **Bash** runs shell commands.
- **Grep** searches file contents for matching text.
- **Glob** finds files by name or pattern.

A restriction on one tool does not automatically restrict other tools that may provide a similar route to information.

> **Key Rule:** Permissions must be evaluated across all tools capable of performing the relevant action—not just the tool you expect Claude to use.

![Chart at 05:16:07](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0264_05-16-08.jpg)

### Tool Permissions Are Tool-Specific

The instructor discovered that the available tool set was broader than initially expected. The tools discussed or listed included:

- Read
- Write
- Grep
- Glob
- Bash
- Agent
- Web fetch
- Web search
- Task
- Notebook

Permission settings therefore need to account for the full tool inventory. If the goal is to prevent file discovery or content retrieval, denying only Read and Bash may be insufficient; tools such as Grep or Glob may also need to be restricted, depending on the intended policy.

The instructor searched the Claude Code GitHub repository to locate documentation for tools that were not covered in the initial materials.

![Chart at 05:17:34](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0265_05-17-35.jpg)

## Testing Permission Boundaries

### A Reliable Test Procedure

Use a controlled test to check whether a permission policy actually blocks the desired activity:

1. **Define the prohibited action.** For example, prevent access to a particular file or prevent file-content retrieval.
2. **Identify all relevant tools.** Consider both direct-access tools and tools that can search, enumerate, or execute commands.
3. **Apply the intended permissions.** Deny every tool that could accomplish the prohibited action through an alternate route.
4. **Run a fresh test.** Clear the session context or restart the interaction when needed to avoid confusing earlier context with current behavior.
5. **Ask Claude to perform the restricted task.**
6. **Inspect the result.** Confirm whether access was blocked and which tool, if any, Claude attempted to use.
7. **Revise and retest.** Add restrictions for overlooked tools, then verify the complete policy again.

Clearing context can help make a test easier to interpret, but it does not replace checking the actual tool permissions.

![Chart at 05:18:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0266_05-18-22.jpg)

### Tool Combinations and Task Completion

Some tasks require a **combination of tools**. When relevant tools are denied, Claude may be unable to complete the task—even if one remaining tool appears capable of helping. In the example, after additional tools were denied, Claude said it could not retrieve the file. When the instructor allowed Read, the test could proceed using that permitted route.

This means permission outcomes depend on the complete set of available tools, not just on whether a single tool is allowed or denied.

> **Key Rule:** Test the effective policy end to end. A permission configuration is only as restrictive as its least-restricted viable path.

## Common Permission-Testing Mistakes

- **Assuming one denial covers equivalent actions:** Search and direct reading may be handled by different tools.
- **Overlooking less familiar tools:** Review the complete tool list and its documentation.
- **Confusing tool availability with tool permission:** A tool can exist but still require permission to use.
- **Testing without checking the tool attempted:** Claude may reach information through an unexpected route.
- **Drawing conclusions from an incomplete test:** A policy should be retested after every relevant permission change.

## Tool-Level Permissions

### Denying a Specific Tool

Claude Code can deny access to a particular tool or a matching tool pattern. The instructor tests this by denying the `jq` tool, then asking Claude to read with it; the request is blocked.

![Chart at 05:20:15](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0267_05-20-16.jpg)

- **Tool denial** restricts use of the selected tool.
- The example demonstrates that a denied tool remains unavailable even when Claude is asked to use it directly.

## Sandboxing

### What a Sandbox Does

A **sandbox** is a security mechanism that isolates running programs from the host operating system. It limits the resources a program can access, such as:

- Storage and memory available for temporary work
- Network access
- Host-system information
- Input devices

> **Key Rule:** In this demonstration, sandboxing applies to **Bash tools**—it does not automatically constrain every tool available to Claude Code.

### Supported Modes

| Mode | Behavior described in the demonstration |
|---|---|
| **Sandbox Bash tools with auto-allow** | Bash commands run in the sandbox automatically. Attempts to run outside it fail. |
| **Sandbox Bash tools with regular permissions** | Bash tools use the sandbox while retaining regular permission handling. |
| **No sandbox** | Bash commands do not use sandboxing. |

### Scope: Bash Versus Other Tools

The sandbox limits operations made through Bash. For example:

- A network request made with `curl` through Bash is subject to the Bash sandbox.
- **WebFetch** is a separate tool outside that sandbox, so its network access is not restricted by the Bash sandbox.

![Chart at 05:22:02](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0268_05-22-03.jpg)

> **Key Rule:** Do not assume that enabling the Bash sandbox restricts non-Bash tools. Assess each tool’s permissions and capabilities separately.

## Enabling the Sandbox

### Prerequisites and Setup

Sandbox requirements depend on the operating system. The instructor’s WSL 2 environment requires supporting components, including **bubblewrap**, **socat**, and a **seccomp filter**. Claude Code’s sandbox instructions identify missing components and provide installation guidance.

![Chart at 05:21:04](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0269_05-21-05.jpg)

1. Open the sandbox configuration in Claude Code.
2. Review the reported prerequisites for the current operating system.
3. Install any missing components using the instructions for that environment.
4. If the current session does not recognize newly installed components, restart the terminal or open a new session.
5. Reopen the sandbox settings and choose the desired mode.

The demonstration installs missing components, starts a new terminal session, and then returns to the sandbox configuration.

![Chart at 05:23:15](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0270_05-23-16.jpg)

### Choosing a Mode

The instructor selects **Sandbox Bash tools with auto-allow**. In this mode, Bash commands attempt to run inside the sandbox automatically; attempts to run outside it fail.

![Chart at 05:24:14](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0271_05-24-15.jpg)

## Security Considerations

### Using Sandboxing With Skipped Permissions

Sandboxing can provide an additional layer of protection when running a session with **dangerously skip permissions**, particularly for Bash commands. However, it is not a blanket safeguard: its protection is limited to the tools and operations it actually covers.

### Common Traps

- **Treating the sandbox as universal:** It applies to Bash tools, not necessarily to separate tools such as WebFetch.
- **Assuming a tool denial and a sandbox are interchangeable:** Denying a tool blocks that tool; sandboxing constrains Bash execution.
- **Assuming prerequisites are identical across systems:** Required components vary by operating system and environment.
- **Assuming installation takes effect immediately:** A fresh terminal session may be needed before the configuration recognizes installed components.

> **Key Rule:** Combine tool-level permissions with sandboxing thoughtfully, and verify which tools remain outside the sandbox before relying on it for security.

## Sandbox Visibility and Permission Testing

### Status-Line Limitations

A **status line** can display information only if that information is included in the session data made available to its script or API.

- The demonstrated status-line configuration attempted to show a magenta “sandbox” label when sandbox mode was active.
- The displayed session data was JSON, but it did **not** include a sandbox-mode field.
- As a result, the status line could not reliably determine whether sandbox mode was enabled. Restarting the session did not make the label appear.

> **Key Rule:** A status line cannot display state that is absent from the data supplied to it. Do not assume a configuration field exists merely because a generated instruction suggests it does.

To verify sandbox state, use an available command or other documented mechanism rather than relying on a status-line indicator that has no access to that state.

### Permission Denials and Sandbox Behavior

Permission rules and sandbox restrictions serve different roles:

| Control | Role in the demonstrated setup |
|---|---|
| **Deny rule** | Explicitly blocks a command or capability, such as using `curl` or `wget`. |
| **Sandbox** | Restricts the environment in which commands run; configured network access may be limited to specified domains. |
| **Fallback behavior** | The course describes commands as attempting sandbox execution and potentially falling back to regular permissions, depending on configuration. |

The test configuration was intended to demonstrate two outcomes:

1. A command matching an explicit deny rule should be rejected before it reaches the sandbox.
2. A request not caught by the deny rules should be subject to the sandbox’s restrictions.

![Chart at 05:27:10](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0272_05-27-11.jpg)

### Configuring and Testing the Controls

A practical test sequence is:

1. **Add an explicit deny rule** for a command or capability you want blocked—for example, network utilities such as `curl` and `wget`.
2. **Configure the sandbox** to restrict commands that are not blocked by explicit deny rules. The demonstrated configuration included controls for command unblocking and permitted network domains.
3. **Save the settings** and restart the session if you are unsure whether configuration changes have taken effect.
4. **Run a controlled test command** that matches a deny rule.
5. **Run a separate test** that is not covered by the deny rule, to observe whether the sandbox contains it.

![Chart at 05:27:52](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0273_05-27-53.jpg)

### Interpreting the First Test

The demonstrated `curl` test was rejected with a message that use of Bash with a `curl` command had been denied. This was the expected result for a command covered by the explicit deny rule.

![Chart at 05:28:22](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0274_05-28-23.jpg)

> **Key Rule:** An explicit deny is a direct prohibition. A sandbox is a separate containment layer; testing one does not prove that the other is configured correctly.

### Common Configuration Traps

- **Assuming status-line visibility:** A setting may exist internally without being exposed in the JSON session data available to the status line.
- **Trusting unverified configuration advice:** Inspect the actual settings file and confirm that the intended rules were saved.
- **Confusing denial with sandboxing:** A denied command may never reach the sandbox, so that test alone does not verify sandbox behavior.
- **Skipping a second test:** Test both a command explicitly denied by policy and a separate operation intended to exercise sandbox restrictions.
- **Assuming changes are active:** Restarting may be prudent when configuration behavior is uncertain.

The transcript ends as the second network-related test begins, so its result cannot be established from the available material.

## Sandbox Behavior and Safety

### What the Sandbox Does

A **sandbox** restricts what Claude Code can access or change, especially outside the project’s permitted environment. In the demonstration, the cloud CLI could not create a session directory because filesystem restrictions prevented access. This was expected sandbox behavior—not necessarily a failure of the CLI itself.

![Chart at 05:29:27](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0275_05-29-28.jpg)

### Working with Restricted Access

1. **Recognize the boundary:** A tool may need to access files or directories outside the sandbox.
2. **Interpret blocked operations as safeguards:** A restriction can prevent the tool from completing a request without indicating that the sandbox is malfunctioning.
3. **Review external access carefully:** If access to an external configuration file is genuinely needed, use an appropriate, deliberate method rather than weakening protections casually.
4. **Restore the intended settings:** After an experiment, remove temporary permission rules and return the sandbox to the desired state.

> **Key Rule:** Treat sandbox restrictions as protective controls. Do not disable them merely to make a tool operation succeed.

### Higher-Risk Permission Modes

The instructor declined to demonstrate a more permissive, potentially destructive mode in a live environment. A safer way to explore such behavior would be to use an isolated virtual machine or another disposable environment.

**Common trap:** Testing destructive or broadly permissive behavior on a working system. Use an isolated environment and limit the scope of any experiment.

## Claude Code Hooks

### Definition and Purpose

A **hook** is a user-defined command, HTTP endpoint, or model prompt that runs automatically at a particular point in Claude Code’s lifecycle. Hooks can automate follow-up work or apply checks around tool use.

For example, a **PostToolUse** hook can match file-editing or file-writing operations and run a formatter such as Prettier afterward.

![Chart at 05:30:39](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0276_05-30-40.jpg)

### Lifecycle Events

Hooks can be associated with different lifecycle points, including:

- Session start
- User prompt submission
- Before tool use
- Permission requests
- After tool use
- Subagent start
- Task completion
- Stop or terminal-idle events
- Before compaction
- Session-ID notifications

The lifecycle diagram shows where hooks can run in relation to the agentic loop and tool execution.

![Chart at 05:30:53](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0277_05-30-54.jpg)

> **Key Rule:** Choose a hook event based on *when* the check or action must occur—for example, before a tool runs to prevent an operation, or after it runs to perform follow-up processing.

## Troubleshooting Hooks

### Diagnostic Procedure

When a hook does not appear to work:

1. **Enable debug mode** using the correct command syntax.
2. **Inspect the session transcript or logs** and look for evidence that the hook fired.
3. **Verify registration:** Check whether Claude Code recognizes the hook as registered.
4. **Compare configuration with observed behavior:** Documentation and actual output may differ, so use runtime evidence to narrow down the problem.

![Chart at 05:31:33](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0278_05-31-34.jpg)

**Common traps**

- Using incorrect command syntax while enabling debug mode.
- Assuming a hook is registered merely because its configuration exists.
- Relying only on documentation when runtime logs show different behavior.

## Security-Oriented Hooks

### Reviewing Existing Hook Examples

The demonstration examines a repository of Claude Code hooks, including examples intended to protect secrets and block dangerous shell commands. A hook that runs before tool execution may be able to block or modify the operation, depending on its configuration.

![Chart at 05:32:09](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0279_05-32-10.jpg)

Security hooks may overlap with built-in permission controls. Their usefulness depends on their trigger conditions, implementation, and whether they behave as intended; inspect and test them rather than assuming they provide additional protection.

### Review Checklist

Before adopting a security hook, determine:

- **Trigger:** Which event causes it to run?
- **Scope:** Which tools, commands, or files does it inspect?
- **Effect:** Does it block an operation, modify its result, or take another action?
- **Coverage:** Does it address a gap not already handled by permission settings?
- **Reliability:** Has its behavior been verified in the current environment?

The examples discussed include hooks matched to Bash commands and rules concerned with reading or modifying files. A secrets-protection configuration also presents safety levels such as **critical**, **high**, and **strict**.

![Chart at 05:33:13](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0280_05-33-14.jpg)

> **Key Rule:** A security hook is only as reliable as its trigger conditions and tested behavior. Verify what it matches and what it actually prevents.

## Sensitive-File Protection Hooks

### Purpose and Security Model

A **hook** is a script or handler that runs in response to a tool-use event. The demonstrated security hook is intended to protect sensitive credentials by checking planned tool actions against configurable patterns.

It checks:

- **File operations** such as reading, writing, or editing files against sensitive-file patterns.
- **Bash commands** against patterns that may expose or modify secrets.
- **Blocked attempts** by recording information in a log and returning a denial decision.

The central benefit is **proactive enforcement**: the hook can stop a risky action before it occurs, rather than relying only on the model to recognize the risk in the moment.

![Chart at 05:35:27](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0281_05-35-28.jpg)

> **Key Rule:** Treat a sensitive-file hook as an enforcement layer—not merely a logger. Its security value depends on whether it runs before the protected action and reliably denies matches.

### Hook Timing: Important Naming Distinction

The transcript contains conflicting descriptions:

- The file is named `post-secrets.js`.
- The explanation calls it a **post-tool-use hook** in one place.
- The described behavior intercepts tools **before execution** and returns a denial decision, which corresponds to **pre-tool-use behavior**.

These descriptions should not be treated as interchangeable. A post-tool-use hook ordinarily runs after an action, whereas preventing that action requires a pre-execution hook or an equivalent enforcement mechanism. Confirm the hook event and configuration supported by the relevant Claude setup before relying on the example for protection.

![Chart at 05:36:30](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0282_05-36-31.jpg)

### Implementation Workflow

1. **Place the hook script** in the project’s hook directory. The demonstration creates a `hooks` folder and organizes the script under a pre-tool-use location.
2. **Configure the hook** in the local settings file so the relevant tool-use event invokes the script.
3. **Check the configured path.** A home-directory path can make the hook available more broadly; a project-relative path can scope it to a particular project.
4. **Review and test the behavior** to confirm that sensitive-file matches are denied and that expected logging occurs.

![Chart at 05:36:48](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0283_05-36-49.jpg)

### Hook Protection vs. Permission Denials

| Approach | Primary role | Considerations |
|---|---|---|
| **Permission denial rules** | Restrict actions through configured permissions | Useful for direct access control; ensure the rules cover the relevant tools and paths. |
| **Custom security hook** | Apply pattern-based checks and, in the demonstration, log blocked attempts | Can support tailored checks and audit records, but must be correctly configured and tested. |

The instructor raises whether the hook provides advantages over a permission-deny rule, particularly through greater auditability and flexibility. The transcript does not include a completed comparison, so it does not establish that hooks are inherently more secure or that they replace permission controls. They may be complementary.

### Common Configuration Risks

- **Wrong execution timing:** A post-action hook cannot prevent an action that has already happened.
- **Incorrect scope:** A path tied to the wrong directory may apply too broadly or fail to apply to the intended project.
- **Incomplete matching:** File patterns and command checks can miss sensitive data if their coverage is too narrow.
- **Unverified logging:** Confirm where logs are written and whether they contain sensitive information themselves.
- **Assuming a sample is production-ready:** Validate the script, settings, and denial behavior in the target environment before relying on them.

## Configuring and Debugging Claude Hooks

### Purpose and Configuration

A **hook** is a configured command that runs in response to a Claude Code event, such as before a tool is used. The demonstration attempts to configure a hook that responds to file-reading activity.

The configuration work involves:

1. Locating the hook-related files in the project or configuration directory.
2. Copying the relevant hook configuration into the intended settings file.
3. Checking the command, event, and **matcher**—the condition that determines which activity triggers the hook.
4. Confirming the configuration and referenced files are present before testing.

The example configuration calls a Node.js command and writes logs to a file in the user’s home directory. The instructor notes that the configuration can be edited directly to set the desired values.

![Chart at 05:38:24](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0284_05-38-25.jpg)

![Chart at 05:39:09](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0285_05-39-10.jpg)

### Testing the Hook

To generate a test event, the instructor creates a database configuration file containing a sample password, then asks Claude for that password. This prompts Claude to read the file, creating an opportunity to observe whether the hook runs.

For monitoring, the instructor enables debug mode and follows the resulting transcript or log file. In the WSL 2 environment, the usual keyboard shortcut for opening the relevant debug view does not work, so debug mode is enabled manually. The log is followed with `tail -f`.

![Chart at 05:40:17](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0286_05-40-18.jpg)

![Chart at 05:40:45](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0287_05-40-46.jpg)

### Diagnosing the Matcher

The hook appears in the configured hooks list, and the referenced test file is present. However, those checks alone do not prove that the hook is correctly matched to the event.

The debug output shows a hook associated with the **pre-tool** stage, but the matcher appears to be set to `bash`. The intended behavior is to match file-reading activity, so the instructor suspects this mismatch explains why the expected hook behavior was not observed and prepares to update the matcher.

![Chart at 05:41:12](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0288_05-41-13.jpg)

![Chart at 05:42:32](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0289_05-42-33.jpg)

> **Key Rule:** A hook can be installed and listed as configured yet still fail to run for the intended event if its matcher targets the wrong tool or activity.

### Troubleshooting Checklist

1. **Confirm the hook is registered.** Use the available hooks listing or inspect the configuration.
2. **Verify the command and file paths.** Check that the referenced script and test file exist.
3. **Inspect the event and matcher together.** Ensure the event stage and matcher correspond to the activity being tested.
4. **Monitor debug output.** Follow the log while triggering the relevant action.
5. **Test with the intended event.** For a read-related hook, verify the matcher targets the read operation rather than `bash`.

![Chart at 05:43:04](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0290_05-43-05.jpg)

### Security Consideration

The test uses a plain-text password in a file. Claude surfaces a warning that storing passwords this way is risky. The example is useful for generating a read event, but real credentials should not be stored in plain-text files.

## Diagnosing Tool Hooks and Log Searches

### Referencing a Specific File

An `@`-style file reference can direct Claude to a specific file, such as a database configuration file. This gives the model explicit context rather than relying on it to locate the file independently.

- Confirm the referenced path and filename are correct.
- Check whether the file is actually being read; an attempted reference or failed autocomplete does not prove that it was.
- Treat configuration files as potentially sensitive. Do not ask Claude to reveal passwords or other secrets; use redacted examples or a secure secret-management workflow instead.

![Chart at 05:43](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0291_00-05-44.jpg)

### Investigating a Pre-Tool-Use Hook

A **pre-tool-use hook** is intended to run before a tool is used. If the hook does not appear to fire, diagnose the event path rather than assuming the hook is functioning.

**Concept:** Confirm whether the relevant tool action occurred and whether the hook generated a corresponding log entry.

**Identification criteria:**
- The expected tool action took place—for example, a file-read operation.
- The hook is configured for the relevant event and tool.
- The log contains an entry associated with that action.

**Troubleshooting sequence:**
1. Trigger the tool action again so the test is repeatable.
2. Inspect the relevant log output.
3. If a filtered search returns nothing, verify the file exists and inspect its contents directly.
4. Test the search pattern separately from the log-following command.
5. Compare the observed log entry with the expected hook event.

In the demonstration, the hook’s behavior remains unresolved: the file-read action occurs, but the expected hook output is inconsistent or absent.

### Searching Logs with `tail` and `grep`

**`tail`** displays the end of a file and can follow new lines as they are added. **`grep`** searches text for matching patterns. Combining them can help monitor logs, but a combined command is difficult to debug if either part is wrong.

A reliable diagnostic approach is to test in layers:

1. **Confirm the file exists**, for example with `ls`.
2. **Display its contents directly**, for example with `cat`.
3. **Search the file with `grep`** using a simple pattern.
4. **Add case-insensitive matching** if capitalization may vary.
5. **Combine the search with `tail`** only after the individual parts work.

| Goal | `grep` option | Example |
|---|---|---|
| Ignore capitalization | `-i` | `grep -i 'read' logfile` |
| Match either of several alternatives using extended regular expressions | `-E` | `grep -iE 'hook\|read' logfile` |

For portable extended-regex syntax, use an alternation such as `hook|read`; the shell command’s quoting and the `grep` implementation affect how the pattern should be written. A common form is:

```bash
grep -iE 'hook|read' logfile
```

To search while following a log, the same pattern can be applied to `tail` output:

```bash
tail -f logfile | grep -iE 'hook|read'
```

> **Key Rule:** When a filtered log command produces no output, separate the pipeline into smaller tests: confirm the file, inspect its contents, validate the search pattern, and only then reconnect the commands.

### Common Troubleshooting Traps

- **Trusting a generated shell command without checking it:** Validate the command and its arguments before relying on its output.
- **Treating no match as proof that no event occurred:** The pattern may be wrong, case-sensitive, or aimed at the wrong file.
- **Debugging a pipeline all at once:** Test `tail` and `grep` independently to identify which part is failing.
- **Overlooking case differences:** Use `-i` when capitalization is not meaningful.
- **Confusing a literal search with alternatives:** Use extended regular expressions with `-E` for patterns such as `hook|read`.
- **Assuming the hook works because the tool action occurred:** Verify that the expected hook event is actually present in the logs.

## Diagnosing Hooks That Do Not Trigger

### Core distinction: configured versus registered

A hook can be present in a configuration file and have an existing script, yet still be inactive in the current Claude Code session.

- **Configured:** A hook definition exists in a settings file.
- **Registered:** Claude Code has loaded that definition into the active session.
- **Executed:** The registered hook runs when its triggering event occurs.

> **Key Rule:** A hook’s presence in a settings file does not prove that the current session has loaded or registered it.

### Evidence to check

| Observation | What it indicates |
|---|---|
| The hook script exists | The script file is present, but this does not confirm Claude Code can or will run it. |
| The hook definition appears in settings | The configuration may be valid, but the session may not have loaded it. |
| Debug output reports zero registered hooks | The active session has not registered the expected hook. |
| The log contains no new hook entries | The hook may not have triggered, or the monitoring method may not be showing new output. |

![Chart at 05:50:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0292_05-50-01.jpg)

### Step-by-step troubleshooting

1. **Confirm the correct settings file.**  
   Check the file that actually contains the hook definition. In this example, the hook was in `settings.local.json`, not the other settings file Claude initially inspected.

2. **Confirm that the script exists.**  
   This rules out a missing-file problem, but does not establish that the hook is active.

3. **Inspect the active session’s debug output.**  
   Look for evidence that the hook was registered. A count of zero points toward a loading or session-state issue rather than a log-monitoring issue.

4. **Restart Claude Code after adding or changing settings.**  
   If the local settings file was created or edited after the session began, the running session may not reload it automatically. Restarting is the recommended way to make Claude Code reread the settings and register the hook.

5. **Retest after the restart.**  
   Re-enable debugging, trigger the relevant event, and check for registration and execution evidence.

> **Key Rule:** When a hook is defined but the debug log shows no registered hooks, verify the settings file and restart the session before assuming the hook script itself is broken.

![Chart at 05:53:50](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0293_05-53-51.jpg)

## Monitoring Hook Activity in a Log

### Follow new log entries

`tail -f` follows a file as new lines are appended. It is useful when Claude Code is actively writing to a log, but it will not by itself explain whether a hook was registered or why it did not trigger.

```bash
tail -f <log-file>
```

To inspect recent existing entries and then continue following new ones:

```bash
tail -n 50 -f <log-file>
```

![Chart at 05:52:15](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0294_05-52-16.jpg)

### Filter for hook-related lines

A static search can help inspect existing log content:

```bash
grep -i hook <log-file>
```

To follow the file while filtering for hook lines, use a line-buffered filter where supported:

```bash
tail -f <log-file> | grep --line-buffered -i hook
```

If the filtered stream appears silent, check the unfiltered `tail` output first. The problem may be the filter or its buffering—not the log file itself. Also confirm that the file is receiving new entries.

![Chart at 05:51:39](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0295_05-51-40.jpg)

## Common Diagnostic Traps

### Treating log silence as proof that the hook did not run

A monitoring command can fail to display output even when the file is being updated. Verify the log directly and distinguish between:

- No new log data
- New data that does not match the filter
- A hook that is not registered
- A registered hook that has not yet been triggered

### Assuming configuration changes apply immediately

A settings file edited during an active session may not affect that session. Do not repeatedly adjust `tail` or `grep` to diagnose a hook that has not been loaded.

### Confusing script existence with hook activation

An existing script proves only that the file is present. Check registration in debug output and test execution separately.

![Chart at 05:54:25](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0296_05-54-26.jpg)

## Claude Code Hooks: Security and Troubleshooting

### What a Pre-Tool-Use Hook Does

A **pre-tool-use hook** runs before Claude executes a tool action, such as reading a file. Depending on its configuration, it may inspect the requested action, block it, or add context to the tool result.

In this demonstration, the hook was intended to intercept a file read and add a security reminder. The resulting tool output contained reminder-like text, and Claude declined to reveal a password.

![Chart at 05:57:04](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0297_05-57-05.jpg)

> **Key Rule:** A hook adding text to a tool result is not the same as a hook blocking the tool action. Confirm whether the read was actually prevented.

### Security Lessons

- **Treat credentials as sensitive:** A password should not be exposed in a conversation merely because it appears in a local file or is requested for testing.
- **Do not confuse labels with authority:** Text embedded in a tool result may look like a “system reminder,” but its appearance does not make it a system-level instruction.
- **Verify enforcement, not just output:** A safe response from Claude does not by itself prove that the hook blocked access. Check the hook’s decision and the tool’s actual behavior.
- **Use least privilege:** A hook or debugging process that needs to inspect files outside its working directory may require additional access. Grant only the access needed for the task.

### What Happened and What Remained Uncertain

| Observation | What it suggests | What it does not establish |
|---|---|---|
| Reminder-like content appeared in the tool result | The hook may have run and modified the result | That the file read was blocked |
| Claude refused to disclose the password | The response handled the credential safely | That the refusal was caused by the hook |
| Expected hook-log directory was not visible | Logging may not have been enabled, may have used another location, or may have failed | That the hook did not run |
| Later diagnosis cited a pattern mismatch | The configured match may not have applied to the target file | The exact matching defect; the transcript ends before the explanation is complete |

![Chart at 05:59:08](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0298_05-59-09.jpg)

## Troubleshooting Hook Behavior

### A Practical Diagnostic Sequence

1. **Reproduce the exact action** that should trigger the hook, using a harmless test file rather than a real secret.
2. **Check the hook configuration**, including:
   - The event type, such as pre-tool-use.
   - The tool or operation being matched.
   - The file-path or pattern conditions.
   - The hook’s intended effect: block, modify, or annotate.
3. **Verify the target matches the configured pattern.** A pattern intended for a database configuration file may not match a different file.
4. **Confirm the hook’s actual outcome.** Determine whether the operation was denied, allowed, or allowed with modified output.
5. **Inspect logging paths and permissions.** Check the configured log destination and whether the process can write there. Do not assume that a missing log directory proves the hook never ran.
6. **Restart the application when configuration changes require it**, then repeat the test. The demonstration raises restart behavior as a possible source of uncertainty but does not establish it as the cause.
7. **Use debug logging selectively** and confirm that the logs capture the relevant event. The demonstrated debugging instructions did not immediately reveal the expected information.

![Chart at 06:01:04](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0299_06-01-05.jpg)

### Common Troubleshooting Traps

- **Treating an apparent success message as proof:** Claude’s explanation that a hook worked is not a substitute for checking the hook’s execution and the tool’s result.
- **Assuming logs must be in a guessed directory:** Confirm the configured path before concluding that logs are missing.
- **Ignoring working-directory boundaries:** A diagnostic command may be unable to inspect files outside its permitted directory.
- **Overlooking pattern mismatches:** A hook can run yet fail to apply to the file or action being tested.
- **Using real credentials during tests:** Use dummy content and validate the security behavior without exposing secrets.

> **Key Rule:** Test hooks with non-sensitive data, and separately verify **triggering**, **matching**, **enforcement**, and **logging**.

## Debugging File-Access Safety Hooks

### How a Hook Decides Whether to Block a Read

A file-access hook may use several independent checks before blocking a read:

1. **File-pattern match:** Does the file’s name or path match a configured pattern?
2. **Safety level:** Is the file’s classification high enough to trigger a block?
3. **Active configuration:** Is the hook loading the configuration file that was edited?
4. **Logging behavior:** Does the hook log every attempted read, or only blocked events?

> **Key Rule:** A file can contain sensitive information and still be read if its name does not match the configured pattern, its safety level is too low, or the hook is using a different configuration file.

### File Extensions and Pattern Matching

The initial test file lacked the extension expected by the configured pattern. Renaming or changing a file’s contents does not make it match a filename-based rule; the relevant name or path must satisfy the pattern.

The debugging also revealed that a pattern intended for `database` was strict enough to match a file named exactly `database`, rather than a name such as `database-config.yaml`. When testing a pattern, check whether it matches:

- The **full path**, the **basename**, or only part of the filename
- A filename with or without an extension
- Prefixes or suffixes, including hyphens and other separators
- Exact spelling and capitalization, if matching is case-sensitive

![Chart at 06:01:55](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0300_06-01-56.jpg)

### Safety Levels

A pattern match alone may not be sufficient. The hook also applies a safety threshold.

| Configuration condition | Possible outcome |
|---|---|
| Pattern does not match | No block, regardless of the file’s contents |
| Pattern matches, but level is below the blocking threshold | Read may be allowed |
| Pattern matches and the level meets the threshold | Hook may block the read |

In the demonstration, a **high** safety level did not trigger a block in the relevant test. The speaker considered changing the level to **strict**, but later discovered that the edit had been made in a configuration file that was not the one currently loaded.

> **Key Rule:** Confirm both the pattern and the threshold. Do not assume that a matching filename will be blocked at every safety level.

### Hook Logs

The hook’s log file was described as **lazy-created**: it appears only after a blocked event occurs.

- **No log file** does not necessarily mean the hook failed to run.
- If a read is allowed, there may be no log entry to inspect.
- First verify whether the hook blocked the read; then check whether the expected log was created.

![Chart at 06:03:48](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0301_06-03-49.jpg)

## A Reliable Hook-Debugging Procedure

### Concept

Debug the hook by isolating its decision conditions rather than changing filenames, file contents, and settings all at once. The demonstration encountered overlapping issues: pattern mismatch, a safety level that did not trigger blocking, and an edit to the wrong configuration file.

### Identification Criteria

Before testing, confirm:

1. The exact file path and filename the tool will read.
2. The configured pattern and what part of the path it evaluates.
3. The safety level assigned to that pattern and the level required to block.
4. The actual configuration file loaded by the running hook.
5. Whether the hook creates logs for all attempts or only blocked events.

### Execution

1. **Inspect the active configuration.** Verify its location and ensure it is the file the hook actually loads.
2. **Choose a controlled test filename.** Make it match the configured pattern exactly.
3. **Verify the safety threshold.** Use a level that is expected to trigger a block.
4. **Change one variable at a time.** Avoid simultaneously changing the filename, file contents, pattern, and level.
5. **Retry the read.** Check whether the hook blocks the attempt.
6. **Inspect logs afterward.** Expect a log only if the hook’s logging behavior is event-triggered as described.

![Chart at 06:04:31](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0302_06-04-32.jpg)

### Common Traps

- **Editing the wrong configuration file:** A correct change has no effect if the hook loads a different file.
- **Assuming the pattern is broad:** A pattern such as `database` may match only the exact basename, not a longer filename containing that word.
- **Changing the contents instead of the name:** This will not help when the rule is filename-based.
- **Treating “high” as equivalent to “strict”:** The demonstrated settings had different blocking behavior.
- **Using missing logs as proof of hook failure:** Logs may be created only after a blocked event.
- **Making several changes between tests:** This makes it difficult to identify which condition caused the result.

## Demonstration Outcome and Remaining Uncertainty

The test was eventually redirected to a file named `HTTP password` to try a pattern associated with that name. The speaker then suspected the pattern matched a filename ending in a particular form, rather than a prefixed name such as `my HTTP password`. However, the transcript ends before confirming the exact required filename or whether the final test successfully triggered the hook.

![Chart at 06:06:52](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0303_06-06-53.jpg)

## Debugging and Verifying Hooks

A **hook** is an automated action associated with an event, such as a tool being used. In this example, a pre-tool-use hook was intended to block an action involving a password-related tool.

### Verification Workflow

1. **Trigger the behavior** the hook is intended to handle.
2. **Check whether the hook ran.** Inspect the relevant output or log for a pre-tool-use event.
3. **Inspect the hook’s recorded result.** If the data is stored as JSON, use a JSON formatter such as `jq` to make it easier to read.
4. **Confirm the outcome.** The inspected JSON showed that the password-related tool was blocked.

![Chart at 06:08:47](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0304_06-08-48.jpg)

> **Key Rule:** Do not assume a hook worked just because it is configured. Trigger it, inspect its output, and verify that the expected action occurred.

### Common Troubleshooting Trap

- A missing or unclear event in one log does not necessarily prove the hook failed. Check the hook’s actual output or result file before drawing a conclusion.
- This example also illustrates that debugging can be difficult when the relevant diagnostic information is not readily available.

## Using Claude Code with an API Key

An **API key** lets Claude Code access the API through an account in the Anthropic Console. It can be useful when usage needs to be managed programmatically.

### Choosing Between an API Key and a Subscription

| Use case | Recommended approach |
|---|---|
| General interactive development | Subscription |
| Production workflows and automation | API key |
| GitHub Actions | API key may be required |

An API key can provide more direct control over usage and cost in automated systems. A subscription is generally more convenient for individual developers using Claude Code interactively.

### Basic Setup

1. Create an API key through the Anthropic Console.
2. Store the key securely.
3. Authenticate Claude Code using the console account or provide the key through an environment variable.

![Chart at 06:10:11](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0305_06-10-12.jpg)

> **Key Rule:** Treat API keys as secrets. Avoid exposing them in source code, logs, or other shared materials.

## Permission Modes

**Permission modes** determine whether Claude Code can proceed with actions, asks for approval, or restricts actions. They complement permission rules by setting the overall interaction behavior.

### Mode Reference

| Mode | Behavior |
|---|---|
| **Default** | Prompts for permission the first time each tool is used. |
| **Accept edits** | Automatically accepts file-edit permissions for the session. |
| **Plan** | Analyzes and prepares a plan without modifying files or executing commands. |
| **Don’t ask** | Automatically denies tools unless they are pre-approved through permission rules. |
| **Bypass permissions** | Skips all permission prompts. |

![Chart at 06:11:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0306_06-11-01.jpg)

### Selecting and Changing Modes

- Claude Code can be launched in a chosen mode.
- In the interactive shell, **Shift+Tab** cycles through the available modes in that interface: default, plan, and accept edits.
- The active mode is indicated in the interface; plan and accept-edits modes have labels, while default has no such label.
- Modes can be changed during a session; launching in a mode does not lock the session into it.

![Chart at 06:11:45](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0307_06-11-46.jpg)

> **Key Rule:** Use **Plan** to review an approach before changes are made. Use **Default** when you want Claude Code to request permission for tool use.

### Common Traps

- **Confusing Plan with execution:** Plan mode is for analysis; it does not modify files or run commands.
- **Assuming Don’t ask means unrestricted access:** It denies tools unless they have been pre-approved.
- **Using Bypass casually:** This removes permission prompts and therefore reduces an important safeguard. Reserve it for situations where that behavior is intentional.

## Plan Mode and Permission Modes

### Using Plan Mode

**Plan mode** is intended to let Claude inspect a task and propose an approach without carrying out the requested changes. In the demonstration, the task was to read `player.json` and return the HP value, potentially using `jq`.

A plan may involve steps such as exploring project files and running commands. Reviewing the proposed steps is useful, but the demonstration also exposed an important limitation: Claude did not consistently remain within the expected planning behavior.

![Chart at 06:14:18](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0308_06-14-19.jpg)

> **Key Rule:** Treat plan mode as a planning aid, not as a guarantee that no actions will be taken. Check what Claude proposes and what it actually does.

### Permission Modes

The demonstration refers to several permission modes:

| Mode | Purpose or behavior described |
|---|---|
| **Plan** | Focuses on proposing or reviewing a plan. |
| **Accept edits** | A permission mode the speaker identifies as available. |
| **Don’t ask** | A permission mode the speaker tests. |
| **Bypass permissions** | A separate, high-risk option that triggers a prominent warning. |

The speaker notes that the interface’s toggles expose only some modes; reaching another mode may require changing the setting directly. The bypass-permissions option is deliberately not used and is reserved for separate discussion.

![Chart at 06:15:36](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0309_06-15-37.jpg)

### Safe Use

1. **Confirm the active mode** before starting a task.
2. **Review proposed commands and file operations**, especially when the task involves reading or modifying project files.
3. **Verify the result**, rather than assuming that plan mode prevented execution.
4. **Treat bypass permissions as a high-risk setting** and do not enable it casually.

## Authentication and Authorization

### Core Distinction

| Concept | Question answered | Claude-related example |
|---|---|---|
| **Authentication** | Who or what is making the request? | An API key, subscription-based sign-in, or a short-lived authentication code. |
| **Authorization** | What is that identity allowed to do? | Organization roles, workspace roles, or workspace-scoped API-key permissions. |

![Chart at 06:16:09](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0310_06-16-10.jpg)

### Protecting Credentials

An API key is a credential used to authenticate requests. Because it is private:

- Do not commit it to a code repository.
- Do not share it with other people.
- Follow standard API-key security practices.
- Handle short-lived codes carefully, even if their limited duration reduces their exposure window.

### Managing Access

Authorization controls permissions after an identity has been established. The transcript identifies several access-control mechanisms:

- **Organization roles** determine permissions at the organization level.
- **Workspace roles** determine permissions within a particular workspace.
- **Workspace-scoped API keys** are limited to a specific workspace and may have their own usage limits.

> **Key Rule:** Authentication establishes identity; authorization determines what that identity may do. Protect credentials and grant only the access required for the task.

## Authorization and Permissions

### Service Accounts and Identity-Based Access

Businesses can grant a service access through **permissions** rather than relying only on API keys. In cloud environments, this commonly involves a **service account** or the provider’s identity and access management system.

When Anthropic is accessed through a cloud provider, authorization generally follows that provider’s ecosystem—for example, Google Cloud IAM or Azure RBAC.

### OAuth Scopes

**OAuth scopes** limit what an application can do after a user authorizes a connection. A scope might allow narrowly defined access or broader administrative access.

> **Key Rule:** Grant only the permissions and scopes required for the intended task. Avoid treating authorization as all-or-nothing when access can be constrained.

## Tool Choice

### What Tool Choice Controls

**Tool choice** determines whether Claude may use a tool, must use a tool, or must use a specific tool. The described options are available through the **low-level Anthropic SDK**; the instructor notes that they are not available through the Agent SDK in the demonstrated setup.

| Mode | Behavior | Important consideration |
|---|---|---|
| `auto` | Claude decides whether to call a tool or respond without one. | If a tool is needed to produce a required format, such as structured JSON, Claude may instead return ordinary text. |
| `any` | Claude must choose and use one of the available tools. | Use when a tool call is required, but Claude may choose among the provided tools. |
| `tool` | Claude is directed to use a specified tool. | This is a forced, specific-tool choice. The instructor observed repeated tool calls and failure to end the turn in testing; verify behavior and guard against unbounded loops. |
| `none` | Claude does not use a tool. | Use when the response should be generated without tool calls. |

### Tool Choice and Structured Output

If structured output depends on a tool, `auto` can be risky: Claude may decide not to call that tool and return unstructured text instead. Account for this possibility when designing the response flow and validating outputs.

> **Key Rule:** Do not assume a tool will be called merely because one is available. Select a mode that matches whether tool use is optional, required, or tied to a specific tool.

## Writing Tool Descriptions

### What a Description Should Specify

A **tool description** helps Claude understand both the tool’s purpose and the circumstances in which it should be used. A clear description should:

1. State the tool’s purpose.
2. Explain when to use it—and when not to use it.
3. Describe its parameters and the information it returns.
4. Identify important limitations or side effects.

![Chart at 06:20:42](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0311_06-20-43.jpg)

### Preventing Tool Misrouting

Tools with similar names or overlapping descriptions can be difficult to distinguish. For example, `analyze content` and `analyze document` may be confused if their boundaries are unclear.

To reduce misrouting:

- Give similar tools distinct, non-overlapping use cases.
- Keep system-prompt instructions consistent with tool descriptions.
- Test ambiguous requests.
- Revise definitions when Claude selects the wrong tool.

> **Key Rule:** Tool names, descriptions, and system instructions should reinforce the same boundaries—not compete with one another.

## Tool Error Handling

### Diagnose the Error

**Tool error handling** allows an agent to recover when a tool call cannot be completed. Begin by identifying the error category:

- **Invalid input**
- **Permission failure**
- **Timeout**
- **Service failure**

![Chart at 06:21:39](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0312_06-21-40.jpg)

The transcript ends before the recovery procedure is described, so it does not specify what response or retry strategy should follow each category.

## Tool Error Handling and Recovery

### Error-State Design

A robust agent workflow should distinguish between **recoverable errors** and failures that require human intervention.

1. **Return a clear error**
   - Set the tool result’s error state to `true` when an operation fails.
   - Explain what failed so the agent can decide what to do next.

2. **Allow correction or retry when appropriate**
   - If arguments are invalid, the agent may correct them and try again.
   - Temporary failures may justify a retry, but retries should be limited.

3. **Define a terminal recovery path**
   - If retries do not resolve the issue, the agent should use a fallback, ask the user for help, or stop and report the failure.

> **Key Rule:** Errors should be explicit and actionable. Do not let a failed operation appear successful, and do not permit unlimited retries.

### Permission Failures

Some failures cannot be resolved by changing arguments or retrying. For example, a production deployment may fail because the agent lacks permission.

![Chart at 06:22](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0313_00-06-23.jpg)

In that case, the workflow should require the necessary approval before retrying. Treating an authorization failure as a routine transient error can lead to repeated, ineffective calls.

## The Agent Tool and Subagents

### Naming and Documentation Changes

The speaker describes the **Agent tool** as the current name for functionality previously called the **Task tool**. Older code or examples may still use the former name, so terminology can differ across documentation and implementations.

The speaker also notes a development lesson: model-generated explanations and documentation are not sufficient proof of how a tool behaves. Verify behavior against the current implementation and test it directly.

> **Key Rule:** Confirm tool names and behavior in the version you are using; do not rely solely on an agent’s claims or outdated examples.

### Context Isolation

An agent launched as a subagent has its own:

- **Context** — it does not automatically inherit the parent’s conversation or working context.
- **System prompt** — its instructions can differ from the parent’s.
- **Tool set** — it can be configured with tools suited to its assigned work.

Because the subagent does not automatically know the parent’s context, provide the relevant background, constraints, and expected output explicitly.

> **Key Rule:** A subagent knows only what is provided to it and what its own tools allow it to access.

### Coordinator or Hub-and-Spoke Architecture

The pattern described is a **coordinator architecture**, also called a **hub-and-spoke architecture**:

- The **hub** is the parent or coordinator agent.
- The **spokes** are subagents assigned focused tasks.
- The coordinator delegates work and receives results.
- Subagents operate with separate contexts rather than sharing the parent’s context automatically.

This architecture can support delegation, but launching a subagent does **not** guarantee parallel execution. Scheduling and orchestration determine whether work runs concurrently or whether the parent waits for the subagent to finish.

| Design concern | What to verify |
|---|---|
| Context transfer | Has the subagent received all required information? |
| Tool access | Does it have the tools needed for its assignment? |
| Scheduling | Will the parent wait, or can work proceed concurrently? |
| Result handling | How will the coordinator use or validate the returned result? |

## Using a Subagent in a Development Workflow

### Basic Example

The demonstration begins with a small SDK agent as a simple starting point for trying the subagent tool.

A practical setup sequence is:

1. Select a small, well-scoped task or code example.
2. Provide the subagent with the relevant code and instructions.
3. Specify the expected result and any constraints.
4. Confirm which tools and context the subagent will have.
5. Review and test the returned work rather than accepting it uncritically.

### Authentication Context

The speaker notes that, when using the Agent SDK while logged in through a subscription, the workflow may not need the same `.env` configuration used in earlier examples. The appropriate authentication method depends on the environment and should be verified before running the example.

## Common Implementation Traps

- **Assuming names are stable:** Older references may say “Task” while current material says “Agent.”
- **Assuming context is shared:** A subagent does not automatically receive the parent’s information.
- **Assuming delegation means parallelism:** Scheduling may block the parent until the subagent returns.
- **Trusting generated claims without testing:** Validate tool behavior against current documentation and implementation.
- **Retrying every failure:** Permission and other terminal failures need approval or escalation, not repeated calls.

## Demonstrating Task-Based Agent Orchestration

### Goal of the Example

The demonstration aims to create a small program that uses the Agent SDK’s task-related capabilities. The example asks a coordinator to produce a short article about the **James Webb Space Telescope** by dividing the work between two agents:

1. A **researcher agent** gathers three key facts.
2. A **writer agent** turns those facts into short paragraphs.
3. The coordinator returns the final response.

![Chart at 06:29:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0314_06-29-01.jpg)

### What the Generated Implementation Shows

The simplified implementation includes:

- A query function that sends a prompt and configuration options to the model.
- A coordinator system prompt describing the article-writing task.
- A model selection.
- An `agent` tool in the allowed-tools configuration.
- Researcher and writer agent definitions.
- Message-type checks for task-related events.

The program examines returned messages and prints relevant information when a message matches an expected type.

### Task-Related Messages

The code references several message types:

| Message type | Role in the example |
|---|---|
| `TaskStartMessage` | Indicates that a task has started |
| `TaskProgressMessage` | Represents task progress |
| `TaskNotificationMessage` | Provides a task-related notification |

These types help the program inspect the events returned during execution. Their presence, however, does not by itself establish where or how a built-in task tool is invoked.

![Chart at 06:30:28](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0315_06-30-29.jpg)

## Reviewing Generated Code Safely

### Check Permission Settings

The generated code initially includes a `bypass permissions` setting. The instructor removes it because it could allow the agent to act without the intended permission checks.

> **Key Rule:** Review generated code before running it. In particular, inspect permission modes and remove overly broad access unless it is explicitly required and safe.

### Remove Unwanted Code Deliberately

The instructor also removes generated constants and commentary they consider unnecessary. This illustrates a general review practice: simplify generated code when doing so improves clarity, but preserve the behavior and configuration needed for the demonstration.

## Investigating the Task Tool

### The Central Question

The key unresolved question is whether the example actually invokes a built-in **task tool**, or whether it only configures agents and handles task-related messages.

The code shown includes an allowed `agent` tool, researcher and writer agents, and task message types. The instructor does not yet identify an explicit tool named `task` or demonstrate precisely where it is called.

![Chart at 06:31:03](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0316_06-31-04.jpg)

### Verification Steps

To confirm that a task tool is being used:

1. **Inspect the tool configuration.** Identify the tools made available to the coordinator.
2. **Find the invocation point.** Trace where the model or program calls the relevant tool.
3. **Distinguish tools from messages.** A task-related message type is evidence of a task event, not necessarily evidence that a particular tool was invoked.
4. **Observe execution.** Log or inspect the returned events to determine what actually ran.
5. **Verify against the SDK.** Check the applicable SDK documentation or examples if the invocation remains unclear.

> **Key Rule:** Do not infer that a built-in task tool is being used merely because code defines agents or handles task lifecycle messages. Verify the tool’s configuration and invocation directly.

## Main Takeaways

- The example uses a coordinator-and-subagent workflow: research first, then writing.
- The generated implementation includes task-related message handling, but the transcript does not resolve how the built-in task tool is invoked.
- Permission settings in generated code require particular scrutiny; broad bypass modes should not be accepted without justification.
- The investigation is still in progress at the end of this segment.

## Subagents, Tasks, and Terminology

**Subagent**: A specialized agent invoked to handle a delegated task, such as researching information or drafting text. In the example, the system defines a **researcher** and a **writer** agent.

The demonstration surfaces inconsistent terminology: the configuration refers to an **agent** tool, while other examples and references use **task**. The presenter finds that “task” appears to be an older or unofficial name for the agent mechanism. Documentation does not make the relationship clear.

![Chart at 06:32:49](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0317_06-32-50.jpg)

> **Key Rule:** When tool names or documentation are ambiguous, verify the behavior in a working example rather than relying on terminology alone.

The demonstrated runtime output identifies the mechanism as an agent, supporting the conclusion that **“task” and “agent” refer to the same delegation mechanism in this example**.

![Chart at 06:33:08](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0318_06-33-09.jpg)

## Implementing a Small Multi-Agent Workflow

### Define Roles and Tool Access

The example separates responsibilities between two agents:

- **Researcher:** gathers information and has access to the web-related tools needed for research.
- **Writer:** performs its assigned writing role without web access, because it does not need that capability.

This illustrates **least-privilege tool assignment**: provide each agent only the tools required for its work.

> **Key Rule:** Match an agent’s tool permissions to its responsibility; do not grant tools simply because another agent needs them.

![Chart at 06:34:39](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0319_06-34-40.jpg)

### Understand the Import and Call Patterns

The code examples use two ways to access the query function:

- Import the client, then call the function through it (for example, `client.query`).
- Import `query` directly, then call it by name.

These are different import styles. The presenter initially finds them confusing, but recognizes that the examples are calling the same function through different references.

### Run and Inspect the Workflow

The demonstrated workflow is run with Python using `main.py`. The researcher can access the web, while the writer does not receive that access. The output shows tool activity and a final result.

![Chart at 06:35:12](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0320_06-35-13.jpg)

The logs help show which tools ran and the workflow’s progress. The returned research result demonstrates that information was retrieved, but the presenter judges the resulting article to be poor. **Successful tool execution does not guarantee high-quality output.**

![Chart at 06:35:32](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0321_06-35-33.jpg)

## Validation and Practical Lessons

1. **Test the integration end to end.** Check that agents are defined, the intended tools are available, and the workflow runs.
2. **Inspect runtime evidence.** Use tool logs and results to confirm what the system actually did.
3. **Evaluate output quality separately from execution.** A workflow can run correctly while producing weak content.
4. **Account for API access and usage limits.** The presenter switches to API tokens after noting high usage on the existing plan.
5. **Treat documentation gaps cautiously.** If names or examples appear inconsistent, verify them before building a lesson or application around an assumption.

## Potential Application: Job Screening

The presenter suggests extending the pattern to a larger job-screening application: an agent could research a candidate, such as by checking LinkedIn or other available sources. This is presented as a possible future use, not as a completed implementation.

## Model Context Protocol (MCP)

The segment closes by introducing the **Model Context Protocol (MCP)** as a way Claude Code can connect to external tools and data. Further details are not covered in this excerpt.

## MCP Configuration and Server Management

### Configuration Scope

**Model Context Protocol (MCP)** servers can be configured at multiple scopes. Choose a scope based on whether the server should be available to an individual user, a project, or an organization. Configuration is commonly stored in `settings.json`.

A server configuration may specify:

- **Type:** The connection method, such as HTTP.
- **URL:** The server endpoint.
- **Headers:** Values sent with requests, often for authentication.
- **Command and arguments:** Used when launching a server process locally.
- **Environment variables:** Values passed to the server or expanded in configuration.

![Chart at 06:36:50](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0322_06-36-51.jpg)

### Environment Variables

Environment-variable substitution lets configuration reuse values supplied outside the file—for example, an API base URL or API key. A fallback can be supplied for cases where a variable is unset.

> **Key Rule:** Keep secrets such as API keys in environment variables rather than hard-coding them in configuration.

### Managing MCP Servers

The course identifies these CLI operations for managing configured servers:

| Operation | Purpose |
|---|---|
| `claude mcp list` | Show configured or active MCP servers |
| `claude mcp get <server>` | Inspect a specific server |
| `claude mcp remove <server>` | Remove a server |

Use the list operation to verify which servers are available, and inspect a server’s configuration when troubleshooting.

### HTTP Server Example

An HTTP MCP configuration can provide a server URL and request headers. The transcript uses a Notion connection as a practical example.

![Chart at 06:37:40](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0323_06-37-41.jpg)

## MCP Capabilities: Tools, Resources, and Prompts

MCP servers can expose more than callable tools. The course distinguishes **tools**, **resources**, and **prompts**.

| Capability | What it provides | Typical use |
|---|---|---|
| **Tool** | A callable operation or function | Create, update, or delete a record; run a database query |
| **Resource** | Structured data made available for reading | Retrieve a list or other data from a source |
| **Prompt** | A reusable prompt template | Provide a predefined prompt pattern |

### Tools

**Tools** let an agent perform actions through a server. A tool may wrap a domain-specific operation—such as a database query or an API call—and return the result.

Use tools when the agent needs to **do something**, especially when the operation changes data or requires an explicit function call.

### Resources

**Resources** expose data for reading. The course presents them as useful when an agent needs straightforward data access, such as listing database records, without requiring a separate action-oriented tool for each read.

The intended benefits are:

- Less tool-call overhead for simple data retrieval.
- Less back-and-forth between the agent and the server.
- A schema describing the shape of the available data.

> **Key Rule:** Prefer a resource for exposing readable data; use a tool when the agent needs to invoke an operation.

### Prompts

The transcript notes that prompt templates are available in MCP, but characterizes them as less useful than tools and resources. Treat this as the instructor’s practical emphasis, not as a general rule that prompts have no value.

## Example: To-Do Database Server

### Concept

The demonstration describes a custom MCP server backed by a local SQLite database named for to-dos. It is intended to contrast **tools for modifying records** with a **resource for listing records**.

![Chart at 06:39:48](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0324_06-39-49.jpg)

### Identification Criteria

- The server reads a local SQLite database.
- Tools are intended to create, update, edit, or delete to-do items.
- A resource is intended to expose the to-do list for reading.

### Execution

1. Create or configure the custom MCP server.
2. Implement mutation operations as tools.
3. Expose the list of to-dos as a resource.
4. Connect the server to an agent using the Agent SDK.
5. Verify that the agent can read the resource and invoke the appropriate tools.

![Chart at 06:40:22](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0325_06-40-23.jpg)

### Common Traps

- **Using a tool for every simple read:** This can add unnecessary interaction overhead when a resource is appropriate.
- **Treating resources as mutation operations:** Use tools for actions such as creating or deleting records.
- **Ignoring configuration scope:** A server configured at one scope may not be available where expected.
- **Hard-coding credentials:** Use environment variables for sensitive values.
- **Assuming generated code is correct:** Inspect and test the resulting server implementation before relying on it.

![Chart at 06:41:28](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0326_06-41-29.jpg)

## MCP Servers, Resources, and Tools

### Core Concepts

An **MCP server** exposes capabilities to an AI application through the Model Context Protocol. In the demonstrated setup, the server connects to a database and makes both resources and tools available.

| MCP capability | Typical purpose | Interaction described |
|---|---|---|
| **Resource** | Provide information for the model to read | Read-oriented; follows a resource schema |
| **Tool** | Let the model perform an operation | Invoked as an action, potentially changing data |

A resource may be implemented internally through code that resembles a function call. Its role is still distinct from a tool: resources are intended for reading information, while tools provide an action interface.

> **Key Rule:** Choose a resource for information the model should retrieve; choose a tool for an operation the model should perform.

![Chart at 06:42:56](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0327_06-42-57.jpg)

### MCP Server Responsibilities

The server script is responsible for making capabilities available to the client. In the example, it exposes a to-do server and supports a workflow that reads a resource, invokes a tool, and then reads the resource again.

The MCP server must be configured and started by the application. The demonstrated configuration identifies the server and supplies the script or arguments needed to launch it.

## Integrating MCP with the Anthropic Agent SDK

### Direct API Approach Versus Agent SDK

The initial implementation uses the Anthropic API client directly and converts MCP tools into Anthropic tool format. This can work, but it requires the application to handle more of the integration itself.

The revised implementation uses the **Anthropic Agent SDK** and configures the MCP server for the agent. In the demonstration, this produces a clearer implementation and makes the server configuration easier to identify.

| Approach | What the example does | Main consideration |
|---|---|---|
| **Direct Anthropic client** | Retrieves MCP tools and converts them into Anthropic tool format | Requires explicit handling of tool-format conversion |
| **Agent SDK** | Loads the MCP server as part of the agent configuration | Provides a more direct agent-oriented setup |

![Chart at 06:43:01](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0328_06-43-02.jpg)

### Configuration and Workflow

The demonstrated Agent SDK setup follows this general sequence:

1. **Configure the MCP server**, including the server script and any startup arguments.
2. **Start or load the server** through the agent configuration.
3. **Allow the relevant MCP tools** for the agent.
4. **Provide a prompt** that specifies the intended sequence of actions.
5. **Run the workflow**, such as reading a resource, using a tool, and reading the updated resource.

The transcript shows the server configuration under an MCP-server entry named for the to-do service, with arguments used to start its script.

![Chart at 06:46:00](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0329_06-46-01.jpg)

![Chart at 06:46:42](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0330_06-46-43.jpg)

## Implementation Lessons

### Prefer the Simplest Supported Integration

Before manually converting MCP tools or writing additional integration logic, check whether the chosen SDK can load a custom MCP server directly. Using the Agent SDK may eliminate unnecessary adaptation code in cases like the one shown.

### Common Pitfalls

- **Using the lower-level API by default:** A direct client may require manual tool-format conversion when an SDK-level integration is available.
- **Adding complexity before checking SDK capabilities:** Confirm how the SDK supports custom MCP servers before building a separate integration path.
- **Confusing resources with tools:** Resources are for retrieving information; tools are for carrying out operations.
- **Leaving server startup details unclear:** Ensure the configuration specifies the server entry and the script or arguments required to launch it.
- **Giving the agent an underspecified workflow:** State the desired order of resource reads and tool calls in the prompt when sequence matters.

## MCP Resources and Tools

### Distinguishing read-only access from actions

MCP servers can expose capabilities that appear similar in code but serve different purposes:

| Capability | Intended role | Typical behavior |
|---|---|---|
| **Resources** | Provide information to the client or model | Read or retrieve data |
| **Tools** | Perform an operation | Create, update, or delete data, or otherwise take action |

A resource should generally be treated as **read-only**. A tool is an **action** and may change state. Actual behavior depends on how the server implements each function; naming or syntax alone does not guarantee safety.

> **Key Rule:** Review what a capability actually does. Treat resources as read-only by design, and apply appropriate safeguards to tools that can make changes.

**MCP operation sequence demonstrated:** The client lists available items, creates an item, reads it, updates it, reads it again, and deletes it.

![Chart at 06:47:17](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0331_06-47-18.jpg)

## MCP Prompts

### Reusable, user-selected instruction templates

An **MCP prompt** is a reusable instruction template supplied by an MCP server. Unlike capabilities selected automatically by the model, prompts are **explicitly selected by the user**. Arguments allow the user to tailor the template to a particular task.

1. **`prompts/list`** returns the prompts available from the server.
2. **`prompts/get`** retrieves a selected prompt, filled in with user-provided arguments.

A code-review prompt, for example, can require the user to provide both the **programming language** and the **code** to review.

> **Key Rule:** MCP prompts package reusable instructions; users choose them and supply any required arguments.

![Chart at 06:48:26](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0332_06-48-27.jpg)

## Claude Platform on AWS: Initial Setup

### Account and workspace setup

The demonstration begins by creating an organization account on the Claude Platform on AWS, then proceeds through initial workspace setup:

1. Sign up and complete the organization-account form.
2. Choose an access role, such as developer or administrator.
3. Create a workspace.
4. Review the workspace’s region and residency information.
5. Create or obtain an access key as needed.

The demonstration does **not** show a detailed Managed Agents configuration. It establishes the account and workspace setup, then defers further Managed Agents coverage.

![Chart at 06:49:21](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0333_06-49-22.jpg)

## Agents SDK Built-in Tools

### Core file and command-line tools

The Agents SDK includes tools for reading and searching project files, listing files by pattern, editing files, and running shell commands.

| Tool | Primary purpose | Typical use |
|---|---|---|
| **Read** | Load file contents | Provide a file for summarization or inspection |
| **Grep** | Search within file contents | Find matching text across files |
| **Glob** | Find files by path or filename pattern | List files matching a pattern |
| **Edit** | Modify files | Apply changes to file contents |
| **Bash** | Run shell commands | Perform command-line operations |

**Grep** searches *inside* files, while **Glob** matches file paths or names. **Bash** can perform many operations that overlap with the other tools, but it has a broader scope and should be governed by the execution environment’s permissions and sandboxing.

> **Key Rule:** Use the narrowest tool that can complete the task. File-specific tools provide more focused capabilities; shell access requires careful permission and sandbox controls.

![Chart at 06:50:12](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0334_06-50-13.jpg)

### Beginning a built-in-tools exercise

The demonstration starts a shell-based setup by creating a directory named `builtin-tools`. The transcript ends before showing the rest of the exercise.

![Chart at 06:51:42](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0335_06-51-43.jpg)

## Built-In Agent Tools

### Purpose and Examples

**Built-in tools** give an agent common capabilities for inspecting files, searching code, making changes, and running commands. The lesson demonstrates these tools through an example project and notes that their availability can vary by environment.

Tools mentioned or shown include:

- **Glob** — finds files or paths that match a pattern.
- **Read** — retrieves the contents of a file.
- **Grep** — searches file contents for a pattern, such as function definitions.
- **Bash** — runs shell commands.
- **Edit** — modifies a specified file.
- **Agent** — delegates work to another agent.
- **Web search and web fetch** — provide web-search or page-fetch capabilities.

The demonstration also references a broader list that includes tools such as `cron` and `list`; the exact set depends on the environment.

![Chart at 06:53:46](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0336_06-53-47.jpg)

### How the Demonstration Works

The agent performs a sequence of operations:

1. **Match files** using a glob pattern.
2. **Read a file** to inspect its contents.
3. **Search code** for matching definitions.
4. **Run a shell command** through Bash.
5. **Edit a file** with the requested change.
6. **Optionally delegate** work to another agent.

The instructor notes that a failure when attempting to run the generated example inside the current coding session did not prevent inspection of the generated tool examples; the intent was to run the code separately.

![Chart at 06:54:13](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0337_06-54-14.jpg)

> **Key Rule:** Treat each tool as a distinct capability with a specific operation. An agent’s access to tools does not mean every tool is appropriate or available in every runtime.

### Harness Design Implication

A coding harness should provide foundational capabilities—such as file discovery, file reading, search, editing, and command execution—when those operations are required by its use case. Choose tools deliberately rather than assuming that a larger tool list is always better.

## Custom Tools

### Definition and Components

A **custom tool** gives Claude a capability specific to an application, such as retrieving an order from an internal system.

Each custom tool requires four elements:

| Element | Role |
|---|---|
| **Name** | Identifies the tool. |
| **Description** | Explains what the tool does so Claude can decide when to use it. |
| **Input schema** | Defines the arguments Claude must provide. |
| **Handler** | Performs the operation and returns a result to Claude. |

In the example, the tool accepts an **order ID**, retrieves the matching order, and returns it. The tool is registered with an `orders` MCP server.

![Chart at 06:55:09](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0338_06-55-10.jpg)

### Implementation Sequence

1. Define the tool’s name and description.
2. Specify its required inputs in the schema.
3. Implement a handler that performs the operation and returns a result.
4. Register the tool with the relevant MCP server.

> **Key Rule:** The schema defines what Claude must supply; the handler defines what the application does with that input.

## MCP Tool Discovery

### Discovery Behavior

When multiple **MCP servers** are configured, their tools can be discovered and loaded when the connection is established. In the described model, the agent receives the discovered tools as a **flat list** and does not inherently retain which server supplied each tool.

The code shown for this concept is explicitly described as **pseudocode**, not exact Anthropic or Agent SDK syntax. The key idea is to configure MCP servers so their tools can be loaded—not to copy the sample as a working implementation.

![Chart at 06:55:50](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0339_06-55-51.jpg)

### Design Considerations

- **Tool growth:** Connecting several servers can produce a large combined tool list.
- **Tool provenance:** A flat list may obscure which server provides a particular tool.
- **Implementation details:** Use the SDK’s actual configuration and registration interfaces rather than relying on illustrative pseudocode.
- **Scope:** Configure only the servers and tools the agent needs.

> **Key Rule:** MCP discovery simplifies access to tools across servers, but a growing flat tool list can make tool selection and organization harder.

## MCP Servers in Cloud Agent Workflows

### Purpose and Availability

**MCP servers** provide tools that an agent can access. In the cloud-agent setup described, the server locations must be specified, and servers may need to be installed individually. Once configured and available, their tools can be used by the agent.

![Chart at 06:56:54](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0340_06-56-55.jpg)

> **Key Rule:** Specifying an MCP server location is part of configuration; the server must also be installed and made available to the agent.

### Configuration and Verification

1. **Specify the server locations** in the cloud-agent configuration.
2. **Install the MCP servers individually** as required.
3. **Check the MCP interface** to verify whether the servers and their tools appear.
4. **Investigate configuration differences** if an installed server does not appear in the interface. The demonstration suggests a difference in the expected configuration entry may be responsible, but does not identify a definitive fix.

![Chart at 06:57:14](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0341_06-57-15.jpg)

### Interpreting a Missing Server

The presenter had installed MCP servers locally but did not see them listed in the MCP interface. This illustrates an important distinction:

| Observation | What it establishes |
|---|---|
| A server was installed locally | The installation exists on that machine. |
| The server is absent from the MCP interface | It is not currently visible there; installation alone does not confirm that the interface or agent recognizes it. |
| A configuration mismatch is suspected | This is a possible explanation, not a confirmed diagnosis. |

> **Key Rule:** Treat installation and successful agent discovery as separate verification steps.

### Demonstration Scope and Limitations

The example was intended to demonstrate the **MCP server option** and the idea that configured server tools can become available to an agent. It did not walk through a complex use case or establish a complete troubleshooting procedure.

![Chart at 06:57:30](screenshots/claude-certified-developer-foundations-ccdv-f-certification-course/frame_0342_06-57-31.jpg)
