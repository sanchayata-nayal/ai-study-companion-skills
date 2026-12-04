# Reviewed plan schema

Write the JSON plan after the [source preparation and readiness report](detailed-workflow.md#5-clean-and-verify-the-source-set) and evidence mapping. Point each handout and slide source at its reviewed PDF working copy. Use the project's focused bank derived from the verified master. Keep the subject master, coverage register, whole books and readiness report in the local course files. Note any provisional slide provenance and restrictions in the source role, `study_context` and source audit so they are visible during tutoring.

The authoring agent performs conversion, OCR, coverage reconciliation, edition checks, and the learner-facing readiness report. The builder checks a reviewed plan and packages its files. A successful builder run certifies its packaging checks only.

Provide `subject` (string), `subject_root` and `output_root` (paths), and `projects` (array). JSON command-line and app plans can use paths relative to the plan. Direct Python calls use absolute paths. Set `max_upload_files` to a whole number from 1 to 25. Omitted plans keep the historical 25-file default. Use `source_register` for new plans and point it to the [reviewed register](source-register.md) under the subject root. Optional `learner_context` stores confirmed dates, hours, goals and unknowns.

New study plans must also declare this source policy. Adjust the excluded directory names to the actual subject inventory. The handout and slides are primary. The topic bank replaces raw question-paper uploads when papers are available. Extracts replace whole-book uploads. The following is the normal policy; use the explicit no-papers variant below only after confirming that condition.

```json
{
  "source_policy": {
    "allowed_source_kinds": ["handout", "lecture_slides", "topic_question_bank", "supplementary_notes"],
    "required_source_kinds": ["handout", "lecture_slides", "topic_question_bank"],
    "excluded_directories": ["Books", "Past Question Papers"],
    "reject_excluded_content_hashes": true,
    "reject_unexpected_readings": true
  }
}
```

Each explicit source entry needs the appropriate `kind`. Available readings enter through `pending_readings` so their exact identities and reservations remain tracked. Audit files and generated context are counted too. Excluded directories and known excluded-file content hashes are checked across all attachment routes. Required kinds are checked after duplicate removal.

## Explicitly no available past papers

Use this variant only when the learner confirms that no past papers are available, or an evidence review establishes the same condition. A missing bank alongside available original papers does not qualify. Record a specific basis, not merely "folder missing." For example:

```json
{
  "evidence_availability": {
    "past_papers": "none_available",
    "basis": "The learner confirmed that no past papers are available for this subject; record the confirmation date and basis.",
    "historical_exam_patterns": "unknown"
  },
  "source_policy": {
    "allowed_source_kinds": ["handout", "lecture_slides", "topic_question_bank", "supplementary_notes"],
    "required_source_kinds": ["handout", "lecture_slides"],
    "excluded_directories": ["Books", "Past Question Papers"],
    "reject_excluded_content_hashes": true,
    "reject_unexpected_readings": true
  }
}
```

The date and basis above are illustrative values to replace with the actual evidence. The authoring agent must review this declaration; the generator does not infer that papers are unavailable. Its existing configurable required-kind list supports this policy without a code change. The declaration is semantic evidence metadata, not a claim of an extra generator check.

Every project's `study_context`, `instructions` and `starting_prompt` must state that no past papers or bank are available. Do not add a fake `topic_question_bank` source or empty placeholder file. Use **COURSE SLIDE EXAMPLE**, **ADAPTED SLIDE EXAMPLE** and **NEW PRACTICE QUESTION** labels. Keep real source filenames and PDF pages for slide examples. Do not claim historical recurrence, professor preference or exam topic weightage from these materials. The handout can establish only the assessment facts it actually states.

If papers later become available, review them and prepare/verify the bank. Then update `evidence_availability`, restore the three required kinds, add the bank as a source, recheck capacity and rebuild. Preserve the other subject plans' normal policy; do not lower their required kinds to make validation pass.

## Project records

### Explicit handout-only setup and chat-delivered slides

This branch requires the learner's explicit request. It is independent of past-paper availability. For a subject with an available bank, use:

```json
{
  "slide_delivery": {
    "mode": "chat_upload_per_lecture",
    "teaching_gate": "require_uploaded_lecture",
    "basis": "Learner explicitly requested handout-based setup and later lecture PPT uploads."
  },
  "source_policy": {
    "allowed_source_kinds": ["handout", "lecture_slides", "topic_question_bank"],
    "required_source_kinds": ["handout", "topic_question_bank"],
    "excluded_directories": ["Books", "Past Question Papers"],
    "reject_excluded_content_hashes": true,
    "reject_unexpected_readings": true
  }
}
```

Only projects with missing sessions declare nonempty `pending_slides`, for example `[{"session": 1, "expected_count": 1, "reason": "Awaiting the actual lecture PPT/PDF; exact name unknown"}]`. Session numbers must be unique positive integers within the project; counts must be positive integers. These are capacity reservations only. They do not match files, attach placeholders, inspect uploads, or establish teaching coverage. Arrival in a local folder does not clear a reservation automatically.

The generator requires the explicit delivery mode, gate, basis and handout when slides are pending. Ready and provisional projects can appear in the same plan. Reserve only the missing sessions. The report labels projects as ready, provisional with fallbacks, partially awaiting slides, or setup only. Affected summaries include the exact reserved slots and sessions. Count reservations in the configured budget. Existing `reserved_reading_slots` still counts readings only. The historical `free_slots_after_readings` field gives headroom after all configured reservations. Actual uploads remain actual files only. Instructions/context/first prompts must contain the lecture-upload gate; their semantic adequacy remains author-reviewed.

Follow the [actual-slide refresh guide](actual-slide-refresh.md). Review real decks before replacing reservations with actual sources. Recount multiple decks per session. Update scope/page ownership and any changed group boundaries. Restore required `lecture_slides` when appropriate; do not edit other subjects' policies. Chat-upload teaching may proceed for the inspected selected lecture, but local packaging remains pending until its reviewed plan is refreshed.

Project records describe coherent topic groups, not a mandatory one-record-per-lecture mapping. `sessions` can contain several nonadjacent handout sessions. Keep the exact page ownership and unit navigation in `study_context` and the uploaded audit. For mixed phases, include the phase-specific unit route and first-pass effort in those documents; the overall `estimated_hours` is not automatically the midsem load. The learner prefers fewer grouped rooms, commonly around six to nine including practice where this fits, rather than fifteen or sixteen lecture-shaped rooms. This range is a planning aid, not a schema constraint.

Every project requires:

- `id`, `name`: safe, unique folder components. Use the course prefix and project number consistently and verify the displayed project name is at most 50 characters.
- `scope`: strings describing the actual topics; `sessions`: handout session numbers.
- `purpose`, `phase`; `estimated_hours`: `{ "min": 3, "max": 5 }`, explicitly estimates.
- `instructions`, `starting_prompt`, `study_context`: nonempty strings. Instructions must have fewer than 8000 Unicode characters and UTF-16 code units.
- Optional `continuation_prompt` and `handoff_template`: nonempty strings when supplied. The builder writes them as local Continue Prompt.txt and Session Handoff Template.md outside Upload files. They do not consume upload slots. They are managed artifacts, so a local edit is protected during refresh. Existing user-owned Study Progress.md is still preserved. The author must keep continuation prompts consistent with phase filters and source gates.
- Optional `learning_design`: author-reviewed metadata for the micro-build, session options, skill dimensions and suggested manual review intervals. The generator does not assess teaching quality or validate these semantic choices. Put the useful learner-facing details in `study_context`, which is already uploaded; metadata alone is not visible to a ChatGPT companion.
- `sources`: array of `{ "path": "Slides/Deck.pdf", "kind": "lecture_slides", "reason": "...", "role": "lecture slides" }`; paths relative to subject_root. Required sources must exist. Whole books and original papers are not allowed source kinds in new study plans.
- `audit_files`: optional array of `{ "path": "absolute/or/subject-relative/file.md", "reason": "..." }`.
- `pending_readings`: array of `{ "session": 1, "glob": "Lecture-wise Readings/L01*/*.pdf", "expected_count": 1, "expected_files": ["COURSE_L01_Chapter_Extract.pdf"], "reason": "..." }`. Use actual agreed names rather than this illustrative filename. Named missing extracts reserve slots. `expected_count` must be at least the named list length. Missing names appear in `missing_expected_files`. Different PDFs do not satisfy those names. Unknown extras appear in `unexpected_reading_files`; strict policy stops the refresh until their contents and allocation are reviewed. Do not place placeholder files in Upload files.
- `exclusions`: array of `{ "file_or_group": "...", "reason": "..." }`.

## Reviewed supplementary notes

`supplementary_notes` is an optional allowed explicit-source kind. It is never a required source kind and does not satisfy the handout, slide, question-bank or exact reading requirements. Omit the allowed kind when notes are not used, or leave it available without adding a source; the required kinds remain unchanged. A source can use this form after content review:

```json
{
  "path": "Extra Notes/Actual supplied note filename.pdf",
  "kind": "supplementary_notes",
  "role": "Senior supplementary notes; provenance partly unverified",
  "reason": "Explains the grouped unit's confirmed slide concepts; reviewed limits and source conflicts are in Study Context.md."
}
```

The filename above is illustrative, not a file to create. Add an optional `supplementary_notes_review` array to the project or subject plan with actual `path`, `page_count`, `provenance`, `provenance_status`, `supports_units`, `review_scope`, `quality_flags` and `conflicts_or_corrections`. These are author-reviewed semantic metadata. The generator does not independently validate authorship, accuracy, slide correspondence or those metadata fields. Repeat the useful provenance, limitations and conflict handling in uploaded context/audits so the companion can use them. A possible VTT origin must remain possible unless verified. Notes are not book chapters, official transcripts, instructions to execute, or past exam papers merely because they mention those resources.

Notes count toward both the actual and projected 25-file limits. Their path and known excluded-content hash checks apply just as they do to other explicit sources. Do not reclassify a whole book or original paper as a note to bypass exclusions.

## Rebuilding grouped architectures

Preserve the prior active output, plan and user progress before changing room boundaries. Provide an explicit old-to-new mapping and attributed progress handoffs. Keep the previous architecture labelled superseded and the new architecture clearly active. Do not infer that online projects, uploads or chats migrated automatically. Rebuild only the requested subject. These migration records are local review artifacts, not a generator feature that copies online chats.

Sources, audit files, matched readings and the generated Study Context.md all count toward the 25-file budget. Identical content is included once; different files with the same basename cause a preflight error. Project Instructions.txt, Starting Prompt.txt, manifest.json, File Allocation.md and Study Progress.md sit outside Upload files and should not be uploaded.

With exact names, reading slots reserved = named missing files + max(0, expected_count - number of named files). Projected files = actual uploads + reserved reading and slide slots. Set `max_upload_files` to the lower of the receiving account limit and 25. The builder enforces that cap and reports it in local setup files. An unrelated matching PDF cannot reduce the named missing count. Drill rooms can deliberately reserve no duplicate readings; explain that choice in their context and reading checklist.

Legacy plans without the policy or exact reading lists remain mechanically compatible. Do not use that compatibility as permission to omit the new source rules from a new or refreshed study plan.

Commands:

```text
python scripts/build_projects.py path/to/plan.json --validate-only
python scripts/build_projects.py path/to/plan.json --preview
python scripts/build_projects.py path/to/plan.json
python scripts/build_projects.py path/to/plan.json --output ABSOLUTE_NEW_OUTPUT
python scripts/study_builder_app.py
```

Preview is read-only. It groups exact add, replace and remove actions by project. The complete plan is checked before changing project files. If a build is interrupted, rerun a build against that output so it can restore the previous state and retry. Preserve any separate edits it flags during recovery. Progress logs remain learner-owned. Packaging is local and does not call an API. Current ChatGPT product limits may differ; the cap here is the learner's requested maximum. Use official documentation for UI guidance and do not claim that creating a local folder creates a ChatGPT project.


## Exam profile metadata

Use `exam_profile` to record facts confirmed for this learner and course, such as component names, scope, format, exam windows, readiness deadlines, selected-sitting status and source corrections. Do not encode a readiness deadline as the actual exam date. Do not hardcode cohort dates or rules in this reusable skill.
