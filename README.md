# Study Companion Builder

Build a study project from course files or recheck an existing one. The workflow shows the evidence at every stage and gives the learner a choice before continuing.

## Follow the workflow in your chat

Choose **Build new** or **Check existing**. The assistant displays all named stages, the active stage and the percentage verified for that run. For example, **Workflow completion — 8/20 applicable stages verified · 40%**. The stage result includes evidence and gaps, then offers the next stage, a correction, or a pause. See the [chat progress format](.agents/skills/study-companion-builder/references/chat-progress.md) for how the percentage is calculated.

## Start in ChatGPT, Claude, or Gemini

1. Open a new chat and paste the prompt from [PASTE_INTO_ANY_ASSISTANT.md](PASTE_INTO_ANY_ASSISTANT.md).
2. Attach your current handout and the first batch of actual course files. Start with one topic if attachment capacity is tight. Keep the full original course files in your own approved storage.
3. Choose a route in the prompt. A setup with files ready can start with Stage 4. A check of an existing project starts at Stage 1 and follows each stage again.
4. Use the generated instructions and attach the listed material. Start with one topic and try the retrieval checks below.

Use the [stage prompts](.agents/skills/study-companion-builder/references/stage-prompts.md) for the scope, output and next options for each stage. Source validation, the source-readiness report, and the MasterMap are separate stages. The assistant offers the next eligible choice at the end of every stage.

| Where to study | Where to put the instructions | Where to attach reviewed study files |
| --- | --- | --- |
| ChatGPT Project | Project settings → Instructions | Project files or Sources |
| Claude Project | Set project instructions | Project knowledge |
| Gemini Gem | Instructions when creating or editing the Gem in Gemini web | Knowledge → Add files |
| Regular chat | Paste the instructions as the first message | Attach the relevant files to that chat |

Availability and file limits vary. Check the receiving account and enter its upload budget. You can use the same instructions in a regular chat and paste a progress handoff when you return. File conversion, OCR and local folder creation depend on the tools available to the assistant. Use the study chat for review and tutoring, and the local builder for repeatable packaging.

Official setup guides: [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Claude Projects](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) · [Gemini Gems](https://support.google.com/gemini/answer/15235603?hl=en).

## Check a project you already made

Send: **Use `$study-companion-builder` to check my existing project for [subject]. Start at Stage 1. Show every stage. Ask for my comments and give next choices after each one.**

Provide the project folder and course files, or the settings, instructions, and source list you can share. The [checker guide](.agents/skills/study-companion-builder/references/existing-project-checker.md) covers source provenance, question-bank completeness, MasterMap, topic grouping, actual uploads, tutor prompts and a retrieval pilot. Choose a correction or approve a refresh when you want changes applied.

## Add new actual slides

Use the [actual-slide refresh guide](.agents/skills/study-companion-builder/references/actual-slide-refresh.md). It covers when to add a deck, what to do if you used a fallback, what Codex verifies, what to update in the existing online Project, and how to test retrieval afterward.

## Reuse prompts

Copy routines from [PROJECT_CHAT_PROMPTS.md](PROJECT_CHAT_PROMPTS.md) when you need them. To invoke them by name in a project chat, put the routines in the existing Study Context or upload the prompt file as a Project Source if you have room. Add the short instruction included in that file.

## Study modes

Every companion includes a choice of **Implementation**, **Research**, **Industry relevance**, and **Semester 4 dissertation guide**, alongside class learning and exam practice. The [mode guide](.agents/skills/study-companion-builder/references/implementation-and-research.md) explains the evidence and outputs each mode uses.

## Try the worked example

[Foundations of Statistics](examples/foundations-of-statistics/README.md) takes you from a three-week handout, scanned paper, and mismatched book edition to three local study projects. Then add two late decks and preview precisely which projects change. All course material in the example is fictional.

For a study-chat pilot, ask it to locate a concept with its filename and page, explain the regression diagram, compute the example prediction, retrieve a traceable paper question, and report a missing source. Retry a lookup in a fresh chat. If the platform cannot read an embedded figure, attach the relevant rendered page and rerun that check. Record the platform used and the result.

## Use Codex or the local builder

1. Clone the repository or download and extract its ZIP.
2. Open the folder that contains this README in local Codex. The skill is already in `.agents/skills/study-companion-builder/`.
3. Add a local subject folder alongside this README or under `subjects/`. Use the actual path in your first message. If you already have `MLOps/` at the root, keep it there.
4. Send `Use $study-companion-builder. Run Stage 4 — Inventory raw files only for MLOps/. Give me next-step options and wait.`

[Where Codex loads repository skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

The optional local builder uses Python 3.10 or later and the standard library. The Tkinter interface offers Validate, Preview, and Build. Both interfaces enforce the plan's file budget, package reviewed inputs and preserve learner-owned progress. A structured source register tracks evidence versions, real question IDs and slide availability. Semantic review still comes from inspecting the course files.

- [Detailed workflow](.agents/skills/study-companion-builder/references/detailed-workflow.md)
- [Reviewed plan schema](.agents/skills/study-companion-builder/references/plan-schema.md)
- [Source register format](.agents/skills/study-companion-builder/references/source-register.md)

Keep private learner records, course materials and credentials out of a shared skill repository.
