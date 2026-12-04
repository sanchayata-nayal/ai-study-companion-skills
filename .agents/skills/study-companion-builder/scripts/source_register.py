"""Check a reviewed source register's file versions and evidence links."""

import json
from pathlib import Path

FALLBACKS = {"previous_semester", "professor_reference"}
SLIDE_STATUSES = FALLBACKS | {"current", "missing"}


class RegisterError(ValueError):
    """A source register is inconsistent or out of date."""


def records(data, key):
    rows = data.get(key)
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise RegisterError(f"{key} must be an array of objects")
    return rows


def index(rows, key, label, accepted):
    result = {}
    for row in rows:
        marker = row.get(key)
        if not accepted(marker) or marker in result:
            raise RegisterError(f"{label} has a missing, invalid or duplicate {key}: {marker!r}")
        result[marker] = row
    return result


def text_present(value):
    return isinstance(value, str) and bool(value.strip())


def positive(value):
    return type(value) is int and value > 0


def load_register(root, path, resolve_relative, hash_file):
    location = (root / resolve_relative(path, "source register")).resolve()
    if not location.is_relative_to(root):
        raise RegisterError("Source register must be inside the subject folder")
    try:
        data = json.loads(location.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        raise RegisterError(f"Cannot read source register {path}: {exc}") from exc
    if not isinstance(data, dict) or type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        raise RegisterError("Source register requires schema_version 1")

    def verify_file(record, label):
        if not isinstance(record, dict):
            raise RegisterError(f"{label} needs a source file record")
        original = record.get("path")
        file_path = (root / resolve_relative(original, label)).resolve()
        if not file_path.is_relative_to(root) or not file_path.is_file():
            raise RegisterError(f"{label} is missing or outside the subject folder: {original}")
        if hash_file(file_path) != record.get("sha256"):
            raise RegisterError(f"{label} changed since review: {original}. Inspect it and update the register.")
        return file_path

    handout = verify_file(data.get("handout"), "Handout")
    if handout.suffix.lower() != ".pdf":
        raise RegisterError("Handout must point to the prepared PDF")

    weeks = index(records(data, "weeks"), "session", "Slide schedule", positive)
    if not weeks:
        raise RegisterError("Slide schedule must contain the handout sessions")
    for session, row in weeks.items():
        status = row.get("status")
        if not isinstance(status, str) or status not in SLIDE_STATUSES or not text_present(row.get("topic")):
            raise RegisterError(f"Week {session} needs a topic and valid slide status")
        if status == "missing":
            if row.get("path") or row.get("sha256") or row.get("additional_decks") or not text_present(row.get("note")):
                raise RegisterError(f"Missing Week {session} needs a note and no deck")
            continue
        extra = records(row, "additional_decks") if "additional_decks" in row else []
        deck_paths = set()
        for deck in [row, *extra]:
            if not text_present(deck.get("version")) or not text_present(deck.get("pages")):
                raise RegisterError(f"Week {session} needs the reviewed version and page range for each deck")
            path = verify_file(deck, f"Week {session} deck")
            if path.suffix.lower() != ".pdf" or path in deck_paths:
                raise RegisterError(f"Week {session} requires distinct prepared slide PDFs")
            deck_paths.add(path)

    books = index(records(data, "books"), "title", "Book register", text_present)
    for title, row in books.items():
        status = row.get("status")
        found, required = row.get("found_edition"), row.get("required_edition")
        if status not in ("verified", "mismatch", "missing", "unverified"):
            raise RegisterError(f"{title} needs a valid book status")
        if status in ("verified", "mismatch"):
            if not text_present(found) or (required is not None and not text_present(required)):
                raise RegisterError(f"{title} needs the found edition and the required edition or null")
            matches = required is None or found.strip().casefold() == required.strip().casefold()
            if (status == "verified") != matches:
                raise RegisterError(f"{title} has a status that disagrees with its edition record")
            if verify_file(row, title).suffix.lower() != ".pdf":
                raise RegisterError(f"{title} must point to a reviewed PDF")
        elif row.get("path"):
            verify_file(row, title)

    papers = index(records(data, "papers"), "path", "Paper inventory", text_present)
    expected = index(records(data, "expected_questions"), "id", "Original question inventory", text_present)
    master = index(records(data, "master_entries"), "id", "Master bank entries", text_present)
    if papers:
        if verify_file(data.get("master_bank"), "Master bank").suffix.lower() != ".pdf":
            raise RegisterError("Master bank must point to the prepared PDF")
    elif expected or master or data.get("master_bank") is not None:
        raise RegisterError("Question inventory and master require listed original papers")

    for path, row in papers.items():
        file = verify_file(row, "Original paper")
        alias = row.get("alias_of")
        if alias is not None:
            if not text_present(alias) or alias == path or alias not in papers or papers[alias].get("alias_of"):
                raise RegisterError(f"Invalid canonical paper for {path}: {alias}")
            if hash_file(file) != papers[alias].get("sha256") and not text_present(row.get("duplicate_basis")):
                raise RegisterError(f"Nonidentical duplicate {path} needs a reviewed reason")

    covered_papers = set()
    for qid, row in expected.items():
        paper = row.get("paper")
        if not text_present(paper) or paper not in papers or papers[paper].get("alias_of") or not positive(row.get("source_page")):
            raise RegisterError(f"{qid} needs a canonical original paper and positive source page")
        covered_papers.add(paper)
    for path, row in papers.items():
        if not row.get("alias_of") and path not in covered_papers and not text_present(row.get("exception")):
            raise RegisterError(f"Original paper has no question IDs or documented exception: {path}")

    missing, unexpected = sorted(expected.keys() - master.keys()), sorted(master.keys() - expected.keys())
    if missing or unexpected:
        raise RegisterError(f"Master question IDs differ. Missing: {missing or 'none'}. Unexpected: {unexpected or 'none'}.")
    for qid, row in master.items():
        if row.get("status") == "included" and positive(row.get("master_page")):
            continue
        if row.get("status") == "source_exception" and text_present(row.get("note")):
            continue
        raise RegisterError(f"{qid} needs its master page or a documented source exception")
    return {"path": str(location), "handout": handout, "weeks": weeks, "books": books,
            "papers": papers, "master_entries": master}
