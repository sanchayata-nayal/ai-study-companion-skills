# Study Companion Builder

Turn raw course materials into topic-based study companions. Pick the easiest route for the tools you already use.

## Start in ChatGPT, Claude, or Gemini

1. Open a new chat and paste the prompt from [PASTE_INTO_ANY_ASSISTANT.md](PASTE_INTO_ANY_ASSISTANT.md).
2. Attach your current handout and the first batch of actual course files. Start with one topic if attachment capacity is tight. Keep the full original course files in your own approved storage.
3. Check the source-readiness report. The assistant suggests the next stage and pauses for your direction. Reply **Continue** when you are satisfied with the stated evidence and gaps.
4. Use the generated instructions and attach the listed material. Start with one topic and try the retrieval checks below.

For a particular task, start with the [stage prompts](study-companion-builder/references/stage-prompts.md). They cover all 12 stages, the source-preparation checks, and resuming in a new chat. Request one pass if you prefer to proceed through independent stages without pausing at each checkpoint.

| Where to study | Where to put the instructions | Where to attach reviewed study files |
| --- | --- | --- |
| ChatGPT Project | Project settings → Instructions | Project files or Sources |
| Claude Project | Set project instructions | Project knowledge |
| Gemini Gem | Instructions when creating or editing the Gem in Gemini web | Knowledge → Add files |
| Regular chat | Paste the instructions as the first message | Attach the relevant files to that chat |

Availability and file limits vary. Check the receiving account and enter its upload budget. You can use the same instructions in a regular chat and paste a progress handoff when you return. File conversion, OCR and local folder creation depend on the tools available to the assistant. Use the study chat for review and tutoring, and the local builder for repeatable packaging.

Official setup guides: [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Claude Projects](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) · [Gemini Gems](https://support.google.com/gemini/answer/15235603?hl=en).

## Try the worked example

[Foundations of Statistics](examples/foundations-of-statistics/README.md) takes you from a three-week handout, scanned paper, and mismatched book edition to three local study projects. Then add two late decks and preview precisely which projects change. All course material in the example is fictional.

For a study-chat pilot, ask it to locate a concept with its filename and page, explain the regression diagram, compute the example prediction, retrieve a traceable paper question, and report a missing source. Retry a lookup in a fresh chat. If the platform cannot read an embedded figure, attach the relevant rendered page and rerun that check. Record the platform used and the result.

## Use Codex or the local builder

Copy the `study-companion-builder` folder into your Codex skills directory. On Windows the default is `%USERPROFILE%\.codex\skills\` and on macOS/Linux it is `~/.codex/skills/`. If you set `CODEX_HOME`, use its `skills` folder. Invoke `$study-companion-builder` and give it your course folder.

The optional local builder uses Python 3.10 or later and the standard library. The Tkinter interface offers Validate, Preview, and Build. Both interfaces enforce the plan's file budget, package reviewed inputs and preserve learner-owned progress. A structured source register tracks evidence versions, real question IDs and slide availability. Semantic review still comes from inspecting the course files.

- [Detailed workflow](study-companion-builder/references/detailed-workflow.md)
- [Reviewed plan schema](study-companion-builder/references/plan-schema.md)
- [Source register format](study-companion-builder/references/source-register.md)

Keep private learner records, course materials and credentials out of a shared skill repository.
