# Show workflow progress in the chat

Show the same progress panel when beginning a stage and when reporting its result. Keep it in the assistant’s reply so the learner can read it and choose what to do next. The full workflow uses the 23 named stages in [stage prompts](stage-prompts.md).

## Calculate completion from evidence

- State the route and scope first, for example **Existing project check · MLOps** or **Targeted refresh · MLOps, Contact Session 10**.
- The numerator is the number of applicable stages marked **✓ Verified** for that scope. Mark a stage verified after inspecting its evidence and confirming its required output. A locally built pack by itself does not verify the online retrieval check.
- The denominator is all applicable stages in the stated scope, including stages still ahead or awaiting evidence. Exclude a stage only when it is documented as inapplicable. State the reason for an exclusion and explain any change in the denominator. During a full check, future stages remain included until there is a basis for exclusion.
- Calculate `floor(100 × verified ÷ applicable)`. If the applicable count is zero or genuinely unknown, show the count and **Percentage pending**. Report separate source coverage counts only when you have a defined denominator.
- On reopening a finding, remove its verified mark until the correction is checked. Carry forward a prior verification only when its exact evidence is available and still applies. A partial or blocked stage contributes zero verified stages.

Use a visible line such as **Workflow completion — 8/20 applicable stages verified · 40%**. If useful, add a ten-segment bar with `■` for every complete 10 percentage points and `□` for the remainder. The numbers are authoritative. The percentage measures workflow verification for the stated scope.

## Keep all stages visible

Use the exact named stages. Group rows by setup, sources, design, and validation to keep the table compact. Show the symbol and its text label so it works without color.

| Status | Meaning |
| --- | --- |
| ◉ Active | The learner selected this stage for the current turn. |
| ✓ Verified | Its required result and evidence were checked. |
| △ Needs review | A finding or incomplete check needs attention. |
| ⏸ Awaiting evidence | A missing file, access or decision blocks verification. |
| ○ Ahead | The stage is still ahead. |
| — Inapplicable | A stated branch or approved scope makes this stage unnecessary. |

Show the active stage in **bold**. At the end of the stage, state its resulting status even while you wait for feedback. Give the learner the files or pages checked, what the result means, and any gaps. Ask **“Any comments or corrections before we move on?”** Offer the next eligible stage, a recheck or correction, and a pause. When blocked, offer the missing-evidence action and any supported provisional path. Stop and wait. In a new chat, recover the status table from a handoff and verify the linked files before trusting old statuses.
