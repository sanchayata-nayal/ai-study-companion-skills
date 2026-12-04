# Worked example · Foundations of Statistics

This fictional three-week course demonstrates the initial setup and a refresh. It includes a scanned paper, a previous-semester deck, a missing deck, and the wrong book edition. Use a copy of the example folder if you want to rerun it from scratch.

Want to use only a study chat? Open [Try without Python](TRY_WITHOUT_PYTHON.md) for a ready-to-paste lesson and three source files.

## First build

1. Open `Subject/Prepared/Source Readiness.md`. Compare the course handout, slide files, scanned paper and book in `Subject/` with the report. The readiness report, structured register and master bank are the reviewed artifacts for this example. The focused banks extract only the questions for their projects.
2. From the package root, run the following commands. On Windows you can use `py` in place of `python`.

```text
python .agents/skills/study-companion-builder/scripts/build_projects.py "examples/foundations-of-statistics/Plan - First Build.json" --validate-only
python .agents/skills/study-companion-builder/scripts/build_projects.py "examples/foundations-of-statistics/Plan - First Build.json"
```

3. Open the three generated folders under `examples/foundations-of-statistics/Study Projects`. Sampling has a current deck and four uploads. Regression has four uploads and is provisional. Model checking has three uploads and one reserved slot while it waits for the actual deck. Each project fits its five-file budget.
4. Add a note to `02 - STAT 2 - Regression/Study Progress.md` in the generated output.

## Add the actual decks

Copy both files in `Late Arrival/` into `Subject/Slides/`. Follow the [actual-slide refresh guide](../../.agents/skills/study-companion-builder/references/actual-slide-refresh.md) for review and approval boundaries. This example provides pre-reviewed source register versions and exercises the preview and local application after review. The after-arrival plan uses the reviewed register for that delivery. From the package root, preview and then apply it.

```text
python .agents/skills/study-companion-builder/scripts/build_projects.py "examples/foundations-of-statistics/Plan - After Arrival.json" --preview
python .agents/skills/study-companion-builder/scripts/build_projects.py "examples/foundations-of-statistics/Plan - After Arrival.json"
```

The preview should remove the Week 2 fallback upload, add the two actual decks to the appropriate projects, and show new instructions, context and starting prompts for Weeks 2 and 3. Week 1 should be absent from the change list. Your Week 2 progress note stays in place. The wrong-edition book remains a source-register warning.

## Try it in a study chat

Use the root [quick start](../../README.md). To test retrieval after the update, ask for a Week 2 diagram explanation with labels, the prediction at `x = 2`, the residual when the observed response is 10, and the source for question `STAT-A-Q2`. The corresponding answers are prediction 8 and residual 2. The question is on page 1 of the Week 2 bank and was transcribed from page 1 of the fictional Paper A scan. Ask about an absent Week 4 and check that the tutor reports the gap. Repeat a lookup in a fresh chat.
