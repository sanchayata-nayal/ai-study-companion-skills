# Reviewed source register

Use one versioned JSON register alongside the learner-facing Source Readiness.md. Author it after inspecting the files. The builder checks file identity, IDs, and allocations. An audit of wording, page content, searchability, diagrams, and book editions still requires reviewing the files.

## Schema version 1

Each file record uses a subject-relative `path` and a lowercase SHA-256 `sha256`. On Windows, PowerShell `Get-FileHash -Algorithm SHA256` gives the hash in uppercase. Convert it to lowercase before saving. On macOS/Linux, use `shasum -a 256` where available. Use the paths and hashes for the reviewed versions.

| Key | Contents |
| --- | --- |
| `schema_version` | Integer `1`. |
| `handout` | File record for the reviewed official PDF. |
| `weeks` | Array with one row for each handout session. Each row has a positive integer `session`, `topic`, and `status`. |
| `books` | Array with `title`, `required_edition` or null, `status`, and `found_edition` and file record when applicable. |
| `papers` | Array of all reviewed original paper file records. Add `alias_of` for a duplicate's canonical path and `duplicate_basis` if the two copies differ in bytes. Record a paper-level `exception` if its question IDs cannot be enumerated. |
| `master_bank` | File record for the subject master question PDF, or null when papers are confirmed unavailable. |
| `expected_questions` | Independently inventoried original questions and subparts. Rows include stable `id`, canonical paper path as `paper`, and one-based `source_page`. |
| `master_entries` | Rows identified in the master PDF. Each includes `id`, `status` and one-based `master_page` for `included`, or `note` for `source_exception`. |

Keep the expected inventory and the master list independent. The validator rejects duplicate IDs and compares both sets, so equal counts alone cannot pass. Use `source_exception` for a known, traceable item whose usable wording or required figure is absent. Flag it in Source Readiness.md. For confirmed absence of papers, use empty arrays for papers, expected questions and master entries, and a null master. Keep the plan's `evidence_availability` declaration.

For `weeks`, use `current`, `previous_semester`, `professor_reference`, or `missing`. A missing week has a `note` and no file. Other rows use a reviewed slide PDF file record, `version` and `pages` as a page-range string. Use optional `additional_decks` with the same fields if a week uses several decks. Use a fallback status for the week when older or reference material is needed to cover current syllabus topics, even if a current deck covers part of that week.

For `books`, use `verified`, `mismatch`, `missing`, or `unverified`. A verified or mismatched edition needs a local PDF and `found_edition`. Use the same normalized edition label for equivalent source editions. If the handout gives no edition, record null for `required_edition`. Book issues stay visible in the validation report. Whole books and raw papers stay out of project uploads.

## Connect it to the plan

Set `source_register` to the register's subject-relative path. For each project, give its handout `sessions`, outline missing sessions in `pending_slides` with the explicit delivery policy, attach the reviewed decks for its covered sessions, and set `question_ids` to the IDs included in its focused bank. List shared question IDs in each relevant project. Keep source-specific gaps and fallback provenance in the instructions and the study context.

When actual slides arrive, follow the [actual-slide refresh guide](actual-slide-refresh.md). Inspect the replacement and update the register's path, hash, page ranges and allocation as needed. The validation report maps weeks and question IDs to project IDs. Use the preview to identify changed upload files and instructions. Save the learner's progress in Study Progress.md or a dated handoff.
