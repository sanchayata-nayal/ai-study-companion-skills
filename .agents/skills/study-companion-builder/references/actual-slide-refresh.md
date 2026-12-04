# Add new actual slides to a study project

Start when you get the real current-cohort lecture deck or a corrected official version, even if you already used a fallback for that session. Keep the original download and current upload pack available for comparison. Use a local course folder such as `MLOps/Slides/` and a distinct filename or version for the incoming deck. Record its date and source if known.

## Decide how the deck will be used

| Situation | Next step |
| --- | --- |
| The first study pack is still being planned | Select **5B — Audit the slides**. Add the verified actual deck to the plan before packaging. |
| The study project already exists | Select **5B — Audit the slides** for the incoming deck. Then update the affected readiness evidence and preview a refresh. |
| The learner wants one lesson before the refresh | Attach the deck in that lesson chat and ask for Stage 5B for the selected session. Once reviewed, it can support that lesson. To make it available across the project, complete the project-source update below. |
| The deck’s term or coverage is unclear | Keep the status **Awaiting evidence** or **Needs review**. Ask for the instructor source, handout, or exact pages that resolve the gap. |

## Review, preview, and apply

Repeat the approval pause after each stage.

1. **5A, if the handout changed.** Confirm the current official handout, session boundaries and assessed scope. Use an already verified handout when it still applies.
2. **5B — Audit the slides.** Open the new file and verify its version, handout session, and topic and page coverage by content. For PPT/PPTX or image-only slides, prepare a searchable PDF working copy where tools permit. Check that the visible page order, figures, worked examples and notation survived. Compare exact pages with the current file or fallback. Classify it as new coverage, full replacement, partial overlap, or duplicate. Identify what remains unverified.
3. **5G — Update source readiness.** Update the affected session row in the source register with the verified source path, checksum, version, pages and coverage. Use `current` when the actual evidence covers the registered scope. Keep provisional provenance where earlier material still supplies part of the scope. Clear only satisfied `pending_slides` reservations and include every applicable deck in the file count. Carry forward unchanged audited areas. Reopen the relevant evidence map, project design or allocation stage if the scope or file budget changes.
4. **11A — Preview the changes.** Run the reviewed local plan with `--preview` if available. Show the exact project names, files to add, files to replace or retain, current and resulting counts, remaining reservations, and affected context or instructions. Keep fallback pages only when they supply useful distinct coverage, and label their role. Flag any outdated page citations, teaching gates, or affected reading assignments. Ask the learner to choose apply, revise, or pause.
5. **11B — Apply after approval.** Build the updated pack in the same output folder using the approved plan. Verify the included file, allocation and manifest, and preserve the learner’s progress log and existing notes. Show the exact edits for the online project. A local build and its manifest are separate from the online upload.

## Update the online ChatGPT Project

In the affected **existing Project**, open the **Sources** list and upload the verified actual PDF from that project's updated upload pack. Use the preview to identify which existing source it replaces. When at the file limit, first confirm which file is superseded and keep its local copy, then remove that file from the Project Sources list to make space. In a shared project, removing a source affects everyone in that project. For a same-name upload, confirm the source list contains the intended version. Uploading a same-name file can create another source. Replace the project’s Study Context or paste amended Project Instructions only when the preview identifies a change. [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

**10C — Retrieval check.** In a fresh chat in the same Project, ask for one exact detail from the new deck, with the filename and PDF page. Try a prompt that previously depended on the fallback. Verify it gives the current evidence priority and accurately labels any retained fallback. If an embedded figure is inaccessible, attach the exact page as an image and repeat that check. Record which checks actually passed. [PDF image handling](https://help.openai.com/en/articles/8555545-uploading-files-and-audio-to-chatgpt)

## First message for the review

> Run Stage 5B only for the actual slide at [path or attachment]. Compare it with the verified handout and current project source list. Show me exactly what it covers, what it replaces or supplements, and what still needs evidence. Show the workflow percentage and ask for my choice before previewing or changing any project.
