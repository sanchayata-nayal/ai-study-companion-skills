import copy
import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from build_projects import PlanError, build
from refresh import journal_path


class SourceAndRefreshTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        parent = Path(temporary.name)
        self.source, self.output = parent / "course", parent / "output"
        self.source.mkdir()
        handout = self.source_record("Handout.pdf")
        first = self.source_record("First Week.pdf")
        older = self.source_record("Second Week Older.pdf")
        book = self.source_record("Book v1.pdf")
        paper = self.source_record("Paper A.pdf")
        master = self.source_record("Master.pdf")
        self.bank = self.source_record("Bank.pdf")
        self.register = {
            "schema_version": 1, "handout": handout,
            "weeks": [
                {"session": 1, "topic": "First", "status": "current", "version": "Current", "pages": "1", **first},
                {"session": 2, "topic": "Second", "status": "professor_reference", "version": "Reference", "pages": "1", **older},
                {"session": 3, "topic": "Third", "status": "missing", "note": "Waiting for lecturer"},
            ],
            "books": [
                {"title": "Correct edition", "status": "mismatch", "required_edition": "2", "found_edition": "1", **book},
            ],
            "papers": [paper], "master_bank": master,
            "expected_questions": [{"id": qid, "paper": paper["path"], "source_page": 1} for qid in ["1a", "1b"]],
            "master_entries": [{"id": qid, "master_page": 1, "status": "included"} for qid in ["1a", "1b"]],
        }
        self.save_register()
        kinds = ["handout", "lecture_slides", "topic_question_bank"]
        self.plan = {
            "subject": "Sample course", "subject_root": str(self.source), "output_root": str(self.output),
            "max_upload_files": 5, "source_register": "Register.json",
            "source_policy": {"allowed_source_kinds": kinds, "required_source_kinds": kinds},
            "slide_delivery": {"mode": "chat_upload_per_lecture", "teaching_gate": "require_uploaded_lecture", "basis": "User asked for setup"},
            "projects": [],
        }

        for number, slides in enumerate([first, older, None], start=1):
            project = {
                "id": str(number), "name": f"Topic {number}", "sessions": [number], "instructions": "Teach only verified material.",
                "starting_prompt": "Start.", "study_context": "Context.",
                "sources": [
                    {"kind": "handout", "path": handout["path"]},
                    {"kind": "topic_question_bank", "path": self.bank["path"]},
                ],
                "question_ids": ["1a"] if number == 1 else [],
            }
            if slides is None:
                project["pending_slides"] = [{"session": number, "expected_count": 1}]
            else:
                project["sources"].append({"kind": "lecture_slides", "path": slides["path"]})
            self.plan["projects"].append(project)

    def source_record(self, name):
        source = self.source / name
        content = name.encode()
        source.write_bytes(content)
        return {"path": name, "sha256": hashlib.sha256(content).hexdigest()}

    def save_register(self):
        (self.source / "Register.json").write_text(json.dumps(self.register), encoding="utf-8")

    def test_mixed_availability_and_edition_warning(self):
        report = build(self.plan, validate_only=True)
        self.assertEqual([row["readiness"] for row in report["projects"]], [
            "READY", "PROVISIONAL_FALLBACK_SLIDES", "SETUP_ONLY_AWAITING_LECTURE_SLIDES"])
        self.assertEqual(report["source_register"]["books_to_check"][0]["required_edition"], "2")
        self.assertEqual(report["source_register"]["question_projects"]["1a"], ["1"])
        self.assertEqual(report["limits"]["max_upload_files"], 5)

    def test_mixed_weeks_within_one_project(self):
        project = self.plan["projects"][0]
        project["sessions"].append(3)
        project["pending_slides"] = self.plan["projects"].pop()["pending_slides"]
        report = build(self.plan, validate_only=True)
        self.assertEqual(report["projects"][0]["readiness"], "PARTIAL_AWAITING_LECTURE_SLIDES")
        self.assertEqual(report["projects"][0]["projected_file_count"], 5)

    def test_configurable_limit_counts_future_and_generated_files(self):
        self.plan["max_upload_files"] = 4
        self.plan["projects"][2]["pending_slides"][0]["expected_count"] = 2
        with self.assertRaisesRegex(PlanError, "limit is 4"):
            build(self.plan)
        self.assertFalse(self.output.exists())

    def test_equal_counts_with_wrong_question_ids_fail(self):
        self.register["master_entries"][1]["id"] = "1c"
        self.save_register()
        with self.assertRaisesRegex(PlanError, "Missing:.*1b.*Unexpected:.*1c"):
            build(self.plan, validate_only=True)

    def test_edited_reviewed_deck_flags_stale_register(self):
        (self.source / "First Week.pdf").write_text("changed", encoding="utf-8")
        with self.assertRaisesRegex(PlanError, "Week 1 deck changed since review"):
            build(self.plan, validate_only=True)

    def test_refresh_preview_is_read_only_and_progress_is_preserved(self):
        build(self.plan)
        folder = self.output / "2 - Topic 2"
        progress = folder / "Study Progress.md"
        progress.write_text("My notes", encoding="utf-8")
        new_deck = self.source_record("Second Week Actual.pdf")
        self.register["weeks"][1].update(status="current", version="Latest", **new_deck)
        self.save_register()
        self.plan["projects"][1]["sources"][-1]["path"] = new_deck["path"]
        preview = build(self.plan, preview=True)
        actions = {(row["project"], row["action"], row["file"]) for row in preview["changes"]}
        self.assertIn(("2 - Topic 2", "remove", "Upload files/Second Week Older.pdf"), actions)
        self.assertIn(("2 - Topic 2", "add", "Upload files/Second Week Actual.pdf"), actions)
        self.assertTrue(all(project == "2 - Topic 2" for project, _, _ in actions))
        self.assertFalse((folder / "Upload files" / new_deck["path"]).exists())
        build(self.plan)
        self.assertEqual(progress.read_text(encoding="utf-8"), "My notes")
        self.assertEqual(build(self.plan, preview=True)["changes"], [])

    def test_interruption_recovers_then_retries(self):
        build(self.plan)
        after = copy.deepcopy(self.plan)
        after["projects"][0]["instructions"] = "Teach the updated topic."
        replace = os.replace

        def interrupt(source, target):
            if Path(target).name == ".builder-manifest.json":
                raise KeyboardInterrupt("simulated termination")
            return replace(source, target)

        with patch("refresh.os.replace", side_effect=interrupt):
            with self.assertRaises(KeyboardInterrupt):
                build(after)
        self.assertTrue(journal_path(self.output).is_dir())
        with self.assertRaisesRegex(PlanError, "interrupted refresh"):
            build(after, preview=True)
        build(after)
        self.assertFalse(journal_path(self.output).exists())
        self.assertEqual(build(after, preview=True)["changes"], [])

    def test_recovery_preserves_an_intervening_edit(self):
        build(self.plan)
        after = copy.deepcopy(self.plan)
        after["projects"][0]["instructions"] = "Teach a revised topic."
        replace = os.replace

        def interrupt(source, target):
            if Path(target).name == ".builder-manifest.json":
                raise KeyboardInterrupt("simulated termination")
            return replace(source, target)

        with patch("refresh.os.replace", side_effect=interrupt), self.assertRaises(KeyboardInterrupt):
            build(after)
        instruction = self.output / "1 - Topic 1" / "Project Instructions.txt"
        instruction.write_text("A separate edit", encoding="utf-8")
        with self.assertRaisesRegex(PlanError, "separate edit"):
            build(after)
        self.assertEqual(instruction.read_text(encoding="utf-8"), "A separate edit")
