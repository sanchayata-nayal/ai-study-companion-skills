# Study Companion Builder stage prompts

Run one stage at a time in Codex, ChatGPT, Claude, or Gemini. Replace bracketed text with your subject and attach the files needed for that stage. Reply **Continue** only when you want the one recommended next stage.

## Choose a path

> Build a new study companion for [subject]. Show the complete named stage board. Run Stage 4 (Inventory raw files) only if you have the course folder. Tell me what you found, ask for my comments, then offer the next stage, a correction, or a pause and wait.

> Check my existing study project for [subject/project]. Start at Stage 1 (Set the study goal). Keep the whole workflow visible while you review each stage again, one stage per turn. Work from the project and source evidence I supply. Show what is verified, needs review, or awaits evidence. Keep the review read-only unless I approve a specific correction.

See the [existing-project checker](existing-project-checker.md) for what to inspect at each stage. Follow the complete stage board and the verified-stage percentage in the chat. See the [chat progress format](chat-progress.md). After every stage ask **“Any comments or corrections before we move on?”** Show the recommended next stage, a recheck or correction, and a pause option. Wait for the learner to choose.

| Stage | Expected result |
| --- | --- |
| [1. Set the study goal](#1-set-the-study-goal) | A brief and any decisions that affect the goal. |
| [2. Set source precedence](#2-set-source-precedence) | A source hierarchy and a list of known conflicts. |
| [3. Set the upload budget](#3-set-the-upload-budget) | A working file limit with a reservation rule. |
| [4. Inventory raw files](#4-inventory-raw-files) | An inventory of accessible files, types, counts, and apparent gaps. |
| [5A. Verify the handout](#5a-verify-the-handout) | The verified handout and official list of sessions. |
| [5B. Audit the slides](#5b-audit-the-slides) | A session-to-deck ledger and a list of missing or provisional decks. |
| [5C. Prepare the past papers](#5c-prepare-the-past-papers) | A paper inventory, reviewed working copies where needed, and stable original question IDs. |
| [5D. Build the master question bank](#5d-build-the-master-question-bank) | A single subject-wide topic bank with source citations. |
| [5E. Audit question coverage](#5e-audit-question-coverage) | Exact coverage reconciliation and a list of exceptions. |
| [5F. Verify the book editions](#5f-verify-the-book-editions) | An edition and table-of-contents register with unresolved sources. |
| [5G. Report source readiness](#5g-report-source-readiness) | The learner-facing readiness report and structured source register. |
| [5H. Create or review the MasterMap](#5h-create-or-review-the-mastermap) | A verified chapter-to-session map or a clearly marked draft. |
| [6A. Map the evidence](#6a-map-the-evidence) | A joined evidence map across sessions, slides, questions, readings and labs. |
| [6B. Design the topic projects](#6b-design-the-topic-projects) | Proposed topic groups, prerequisites, and initial file counts. |
| [7. Allocate the project files](#7-allocate-the-project-files) | Exact upload lists, focused question banks, extract reservations and counts. |
| [8. Write the tutor instructions](#8-write-the-tutor-instructions) | Project-specific instructions, a teaching-coverage and character-count review, starter prompts, and continuation prompts. |
| [9. Design the first study session](#9-design-the-first-study-session) | A short first session and one practice path. |
| [10A. Validate the plan](#10a-validate-the-plan) | A validation report and exact changes for review. |
| [10B. Package the local files](#10b-package-the-local-files) | The verified local upload pack. |
| [10C. Pilot one online study project](#10c-pilot-one-online-study-project) | Pilot results or a named pending check. |
| [11A. Preview a refresh](#11a-preview-a-refresh) | An exact add, replace, retain or remove list for an existing pack. |
| [11B. Apply the reviewed refresh](#11b-apply-the-reviewed-refresh) | The updated pack and verified progress preservation. |
| [12. Deliver the setup](#12-deliver-the-setup) | A handoff with file locations, limits and pending checks. |

## 1. Set the study goal

> Run **Stage 1 — Set the study goal only**. Confirm my subject, learning goal, intended study platform, and any real deadline. Keep known decisions and ask only for the missing information that affects the setup. Report the result, give me options for what to do next, and wait for my choice.

## 2. Set source precedence

> Run **Stage 2 — Set source precedence only**. Set the evidence rules for this course. Identify which material governs syllabus and assessment, what shows actual teaching, and what serves as supporting material. Record any known conflicts or unknowns. Report the result, give me options for what to do next, and wait for my choice.

## 3. Set the upload budget

> Run **Stage 3 — Set the upload budget only**. Record the receiving platform's per-topic file limit. Count generated context and reserve space for pending uploads. Report the budget and defer file allocation. Report the result, give me options for what to do next, and wait for my choice.

## 4. Inventory raw files

> Run **Stage 4 — Inventory raw files only**. List the files for this subject under their actual paths. Count them by type, note which files can be opened and flag apparent gaps and numbering anomalies. Treat the filename observations as provisional. Finish with the inventory and options. Leave conversions, week-to-deck matching, past-paper analysis, and the MasterMap for their own stages. Report the result, give me options for what to do next, and wait for my choice.

## 5A. Verify the handout

> Run **Stage 5A — Verify the handout only**. Check the current handout, course term, session list, bibliography, and assessment rules. If needed, prepare a readable PDF working copy and verify the conversion. Use only facts supported by the handout. Report the result, give me options for what to do next, and wait for my choice.

## 5B. Audit the slides

> Run **Stage 5B — Audit the slides only**. Match actual deck topics and pages to the verified handout sessions. Check searchability and important visuals. Prepare searchable working copies as needed. Record missing weeks and label fallbacks by provenance. Report the result, give me options for what to do next, and wait for my choice.

## 5C. Prepare the past papers

> Run **Stage 5C — Prepare the past papers only**. Record every original paper or archive member, its printed identity, and duplicates or exceptions. Make searchable working copies where needed. Record stable IDs for each original question and subpart. Keep the originals in place. Report the result, give me options for what to do next, and wait for my choice.

## 5D. Build the master question bank

> Run **Stage 5D — Build the master question bank only**. Build the master topic-wise bank from the reviewed papers using handout topics. Preserve original wording, marks, visuals, question IDs and source pages. Clearly label any solution-only or unusable material. Report the result, give me options for what to do next, and wait for my choice.

## 5E. Audit question coverage

> Run **Stage 5E — Audit question coverage only**. Independently compare each original question and subpart against the master bank. Check exact ID sets, rendered wording, marks and source pages. Report omissions, duplicates and traceability gaps. Report the result, give me options for what to do next, and wait for my choice.

## 5F. Verify the book editions

> Run **Stage 5F — Verify the book editions only**. Compare the bibliography against the supplied books and authorized tables of contents. Verify title, edition, format and chapter names. Flag unavailable, mismatched or unverified sources. Leave chapter-to-session mapping to Stage 5H. Report the result, give me options for what to do next, and wait for my choice.

## 5G. Report source readiness

> Run **Stage 5G — Report source readiness only**. Summarize the reviewed handout, slide, paper and book evidence. Record totals, source versions, gaps and provisional branches. Show what is ready for the next stage and the decisions needed for unresolved inputs. Report the result, give me options for what to do next, and wait for my choice.

## 5H. Create or review the MasterMap

> Run **Stage 5H — Create or review the MasterMap only**. Use the reviewed handout, slide ledger and verified contents pages to build Books/MasterMap.md. If a draft exists, review it against those inputs and preserve useful work. Include session, topic, slide page, book edition, exact section, rationale and status. Report the result, give me options for what to do next, and wait for my choice.

## 6A. Map the evidence

> Run **Stage 6A — Map the evidence only**. Join the approved source records by handout topic. Keep exact slide, paper and reading references and visible provenance. Report unresolved gaps before choosing project groupings. Report the result, give me options for what to do next, and wait for my choice.

## 6B. Design the topic projects

> Run **Stage 6B — Design the topic projects only**. Use the evidence map to group related topics and place every verified or provisional session. Propose short names and rough file counts. Leave file allocation and tutor instructions to their own stages. Report the result, give me options for what to do next, and wait for my choice.

## 7. Allocate the project files

> Run **Stage 7 — Allocate the project files only**. Review each proposed group. Allocate exact sources and reading extracts, produce focused banks from the reviewed master, and count generated files plus reservations. Show the list for review before instructions or packaging. Report the result, give me options for what to do next, and wait for my choice.

## 8. Write the tutor instructions

> Run **Stage 8 — Write the tutor instructions only**. Use the teaching contract and the Stage 8 checklist to write separate, paste-ready instructions and a first-chat prompt for each approved group. Give each project its own unit route, source and exam rules, teach-and-build steps, practice, progress handoff, and four optional study modes. For an 8,000-character ChatGPT field, aim for 7,300–7,900 and keep both Unicode and UTF-16 counts below 8,000. Adapt to a verified lower platform limit. Report those counts and teaching coverage by project, with a reason for any shorter draft. Show my choices and wait.

**Revisit Stage 8 for an existing pack** when its topic scopes and sources are already reviewed. Attach a reference instruction file if you have one.

> Run **Stage 8 — Tutor instruction correction only** for every project in [subject folder]. Read the actual instructions, plan, teaching contract and approved course sources. Use my attached example, if supplied, for structure and depth. Use this subject's evidence for all course and learner facts. Show a per-project table with old and proposed Unicode/UTF-16 counts, teaching gaps, and what the revision adds. Draft the revised `instructions` fields, or edit those fields if I have approved the correction. Keep the existing packs, source files, study progress and online settings intact during this stage. Show what to review next and wait for my choice before validation or refresh.

## 9. Design the first study session

> Run **Stage 9 — Design the first study session only**. Plan one verified topic for the selected study project. Include an adjustable time estimate, a small example and a task the learner can try. Cite the evidence and label any newly authored practice. Report the result, give me options for what to do next, and wait for my choice.

## 10A. Validate the plan

> Run **Stage 10A — Validate the plan only**. Check the finished plan, required files, projected counts and instruction lengths. Run the local builder in validation or preview mode if available. Report what will be generated. Leave writing the upload pack to Stage 10B. Report the result, give me options for what to do next, and wait for my choice.

## 10B. Package the local files

> Run **Stage 10B — Package the local files only**. Build from the approved plan. Verify the on-disk upload folders, exact files, counts, and instructions. If local build tools are unavailable, give the exact manual packaging steps. Report the result, give me options for what to do next, and wait for my choice.

## 10C. Pilot one online study project

> Run **Stage 10C — Pilot one online study project only**. Review a pilot for one topic. Check its source citations, one visual or worked example, provenance of a question, and response to a missing source. If I need to perform a check in the study app, tell me exactly what to run. Report the result, give me options for what to do next, and wait for my choice.

## 11A. Preview a refresh

> Run **Stage 11A — Preview a refresh only**. Compare newly reviewed evidence with the existing plan, sources and progress. Preview the exact changes, including revised counts, without applying them. Ask whether to apply, revise, or pause. Report the result, give me options for what to do next, and wait for my choice.

## 11B. Apply the reviewed refresh

> Run **Stage 11B — Apply the reviewed refresh only**. Apply the reviewed changes to the existing pack. Recheck the resulting files, source status and study progress. Tell me which online sources or settings I need to update. Report the result, give me options for what to do next, and wait for my choice.

## 12. Deliver the setup

> Run **Stage 12 — Deliver the setup only**. Give me a concise setup index with each project's scope, files, instructions and starting prompt. Link the readiness report and validation results and summarize any remaining work. Report the result, give me options for what to do next, and wait for my choice.

## Resume after a prior run jumped ahead

> Show the current stage, what was actually verified, and where its output is. Keep any work produced ahead of its stage as a draft for later review. Give me the next eligible stage, a review option and a pause option. Wait for my choice.

## Resume in a new chat

> Continue from this handoff for [subject]. Last verified stage [ID, evidence and files]. Current blocker [detail, if any]. I choose [one stage or review action]. Reuse confirmed work, stay within that stage, and stop after showing the next choices.

## When actual slides arrive

> Run Stage 5B only for the actual deck at [path or attachment]. Verify the version, session and pages from the handout, and identify what it replaces or supplements. Show the workflow percentage and the next-stage choices. Pause before changing sources.

Use the [actual-slide refresh guide](actual-slide-refresh.md) for source readiness, preview, approved local refresh, online upload, and retrieval verification. Use PROJECT_CHAT_PROMPTS.md for reusable study-chat routine names.

## Choose a study mode

In a prepared study project, use any of these prompts for a particular topic. See the [four-mode guide](implementation-and-research.md) for expected evidence and outputs.

> Implementation mode for [topic]. Give me a small runnable baseline, an edge case, one failure case, and a check I can explain.

> Research mode for [topic]. Review published work as of today with dated primary sources. Show representative methods, what they evaluated, limitations, and plausible future work. Give me one question or experiment to explore.

> Industry relevance mode for [topic]. Show documented current uses and real team requirements. Cite dated sources and explain the trade-offs and one practical application.

> Semester 4 dissertation guide for [topic]. Assess the candidate using scope, gap, feasibility, evaluation, and contribution. Explain how strong it is, what it could pair with, the first test, and what to verify with my supervisor.
