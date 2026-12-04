# Study Companion Builder stage prompts

Use these prompts with the Study Companion Builder skill in Codex, or copy any one into a ChatGPT, Claude, or Gemini chat. Replace bracketed text. Attach the materials for that stage or paste a handoff from your previous chat. The assistant can check only the files it can access.

## Start in guided mode

> Help me build study companions for [subject] on [platform]. My main goal is [goal]. Use guided mode. Look at the files and handoff I provide, identify the earliest unfinished stage relevant to my goal, and work through it. At each checkpoint, show what was verified, what needs attention, and one recommended next step. Give me the exact message I can send to continue.

In guided mode, a simple **Continue** is enough in the same chat. Review the source-readiness report before topic design, the topic groups and file allocation before packaging, and the refresh preview before updating existing local files. If a required source is missing, the assistant should ask for that source or explain the provisional option. When you explicitly request one pass, the assistant can work through the stages within your requested scope and report any blockers.

| Stage | What to provide | What you should get |
| --- | --- | --- |
| [1. Set the study goal](#1-set-the-study-goal) | Subject and goals | Brief and open decisions |
| [2. Set source precedence](#2-set-source-precedence) | Official handout and available source types | Source hierarchy and conflicts |
| [3. Set the upload budget](#3-set-the-upload-budget) | Platform and account limit | File budget including reserves |
| [4. Inventory the raw files](#4-inventory-the-raw-files) | Folder listing and accessible files | Inventory and missing items |
| [5. Clean and verify sources](#5-clean-and-verify-sources) | Actual source documents | Readiness report and register |
| [6. Map topics and design projects](#6-map-topics-and-design-projects) | Readiness report and verified files | Topic-to-project and evidence map |
| [7. Allocate exact readings](#7-allocate-exact-readings) | Topic groups and reading files | Exact allocations and slot counts |
| [8. Write tutor instructions](#8-write-tutor-instructions) | Approved groups and allocations | Paste-in instructions and prompts |
| [9. Design the first study session](#9-design-the-first-study-session) | One selected unit and its sources | A short session and practice plan |
| [10. Validate, package, and pilot](#10-validate-package-and-pilot) | Reviewed plan and source files | Verified local setup and pilot checklist |
| [11. Review or refresh a pack](#11-review-or-refresh-a-pack) | Current plan, new files, progress note | Exact update list and preview |
| [12. Deliver and hand off](#12-deliver-and-hand-off) | Completed or partially completed setup | Setup index and continuation note |

## 1. Set the study goal

> Run stage 1 for [subject]. My goal is [understand the material / prepare for an exam / implement what I learn]. I plan to use [platform], and my current priorities are [topics or deadline]. Write a short brief with my scope, outcomes, and open decisions. Ask only for details that would change the plan. Stop at the brief.

## 2. Set source precedence

> Run stage 2 for [subject]. Use the attached current handout as the authority for syllabus and assessment rules. Identify which files show what was taught in class, which are older decks or professor references, and which are supplementary readings or exam evidence. List conflicts and unverified assumptions. Explain which source you would follow for each conflict and why.

## 3. Set the upload budget

> Run stage 3. I will study in [platform] and my account accepts [number] files per topic. Set my working budget, including generated context, focused question banks, and slots reserved for missing slides or reading extracts. List which files stay local. If the platform or number is still unclear, ask before committing to an allocation.

## 4. Inventory the raw files

> Run stage 4 on [folder or attached files]. List the handout, slides, raw papers, books, reading extracts, and optional labs or notes. For each item record what you could actually open and what you inferred from its name. Flag gaps, duplicates, unknown versions, and scans that may need OCR. Give me the exact files to supply next.

## 5. Clean and verify sources

> Run stage 5 using the current handout and inventory. Work on copies. Prepare the handout PDF and searchable slide PDFs for the weeks in the handout. Reconcile the master question bank with every paper and subpart. Check book editions and report any gaps. Return the source-readiness report and a structured register before mapping or designing projects.

Use one of these smaller prompts when only part of the stage needs attention.

**5A. Prepare the handout**

> Prepare the current official handout as a readable PDF. Verify its term, expected weeks, syllabus boundaries, assessment rules and bibliography. Compare any converted copy with the original. Flag unreadable or conflicting details and tell me exactly which page or source is needed.

**5B. Prepare and reconcile slides**

> Use the handout to check every expected week against the available decks. Prepare searchable PDF copies where tools permit. Spot-check rendered figures, symbols, equations and page order. Classify each week as current, previous-semester, professor reference, or missing. For a gap, ask first for the previous-semester deck, then for the professor’s reference deck. Mark fallback coverage provisional and identify what to swap when the actual deck arrives.

**5C. Build and audit the master question bank**

> Start with every document in [Past Question Papers folder or attached batch]. Record each original question and subpart with a stable ID, original wording, marks and source page where available. Keep figures and tables where needed. Build the master topic-wise bank and independently compare its IDs with the original inventory. Report duplicates, missing IDs, source exceptions, and any file you could not read. If there are confirmed to be no papers, record that and use labeled class examples or new practice.

**5D. Verify book editions and extracts**

> Compare every title and required edition in the handout with the supplied book PDFs. Flag unavailable, mismatched, or unverified editions. Point to authorized copies where accessible. Check available extracts against the expected chapter and page range. Keep whole books in the local source archive.

**5E. Report readiness**

> Recheck the prepared handout, slide coverage and searchability, exact question and subpart IDs, and book editions. Return a table of verified results, provisional sources, blockers, and actions. Separate checks you completed from checks that still need files or tools. End with the recommendation for whether to start topic design or resolve a specific gap first.

## 6. Map topics and design projects

> Run stage 6 from my source-readiness report. Map each handout topic to exact slide pages, question IDs, and supporting readings or labs. Group related weeks by prerequisites and learning sequence. Give every week a project home, including provisional weeks. Propose short project names, scope, and initial file counts. Ask me to resolve only decisions that change the groups.

## 7. Allocate exact readings

> Run stage 7 for the proposed groups. List the exact excerpts each project needs, what each one adds, the supporting page range, and whether the file is ready or reserved. Identify any relevant focused question-bank PDF and source notes. Recount the final allocations against my upload budget. Give me the project design and file lists to review before packaging.

## 8. Write tutor instructions

> Run stage 8 for the approved groups. Draft a separate instruction block and first-chat prompt for each project. Include its subject scope, source priorities, exact handling of missing or fallback slides, practice and tutoring rules, and a short progress handoff. Give me a continuation prompt for returning later. Keep each instruction block under the configured character limit and consistent with the upload list.

## 9. Design the first study session

> Run stage 9 for [one verified topic]. Draft a session outline with a time estimate, a plain-language explanation, a small example, and one exercise I can attempt. Show an optional coding or exam practice path if it fits the topic. Cite the reviewed sources. Use labeled alternatives if authentic questions or lab files are unavailable. Give me the first message to paste into my study chat.

## 10. Validate, package, and pilot

> Run stage 10 for my reviewed plan. Validate exact sources, reserved slots, account budget and instruction lengths. Package the local files if you have access to the builder. Otherwise give me the exact filenames, instructions and setup actions for one topic. Give me a pilot that checks source citations, one diagram or example, a question’s provenance and an answer about missing material. Record which checks were local and which I still need to run in the study chat.

## 11. Review or refresh a pack

> Run stage 11 for [course or project]. Compare the new sources with my existing plan and register. Preview additions, replacements and removals; list projects with changes to their instructions or upload files. Check the budget after the change and preserve study progress. Stop after the preview so I can review the proposed change.

To apply a reviewed change:

> Apply the refresh I just reviewed. Use the existing plan and output location. Recheck the resulting files, source status and study progress. Give me the exact changes to make in my online Project, Gem, or chat.

## 12. Deliver and hand off

> Run stage 12. Give me a setup index with each project’s scope, names of files to attach, instructions to paste and starting prompt. Include the source-readiness and validation results, remaining gaps, and how to continue from the current state. Tell me one next action I can take.

## Resume in a new chat

> Continue my Study Companion Builder workflow from this handoff. Subject and term [details]; platform and file budget [details]; last verified stage [number and outcome]; artifacts or files available here [list]; decisions and exceptions [details]; next task [stage or goal]. Reuse the verified work and identify the next unfinished step. Ask for a missing file only if the step depends on it.

After setup, each generated project also has its own starting and continuation prompts for studying the course.
