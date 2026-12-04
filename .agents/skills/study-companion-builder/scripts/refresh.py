"""Stage managed files, serialize writes, and roll back interrupted refreshes."""

from contextlib import contextmanager
import json
import os
from pathlib import Path
import shutil
import tempfile


class RefreshError(ValueError):
    """A staged refresh cannot proceed safely."""


def journal_path(output):
    return output.parent / f".{output.name}.study-builder-recovery"


@contextmanager
def output_lock(output):
    output.parent.mkdir(parents=True, exist_ok=True)
    lock = output.parent / f".{output.name}.study-builder.lock"
    if lock.is_symlink():
        raise RefreshError(f"Refresh lock cannot be a symlink: {lock}")
    with lock.open("a+b") as handle:
        if os.name == "nt":
            import msvcrt
            if not handle.seek(0, os.SEEK_END):
                handle.write(b"0")
                handle.flush()
            handle.seek(0)
            try:
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError as exc:
                raise RefreshError(f"Another build is using {output}") from exc
        else:
            import fcntl
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise RefreshError(f"Another build is using {output}") from exc
        yield
        # Closing the handle releases the lock, including after a process exit.


def file_hash(path, digest):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise RefreshError(f"Expected a regular managed file: {path}")
    return digest(path) if path.is_file() else None


def target_path(output, key, relative_path):
    target = output / relative_path(key, "refresh path")
    if not target.resolve().is_relative_to(output) or any(
        parent.is_symlink() for parent in (target, *target.parents) if parent.is_relative_to(output)
    ):
        raise RefreshError(f"Unsafe managed refresh path: {target}")
    return target


def discard_journal(journal):
    cleared = Path(tempfile.mkdtemp(prefix=".study-builder-cleared-", dir=journal.parent))
    cleared.rmdir()
    os.replace(journal, cleared)
    shutil.rmtree(cleared)


def recover(output, digest, relative_path):
    journal = journal_path(output)
    if not journal.exists():
        return
    if journal.is_symlink() or not journal.is_dir():
        raise RefreshError(f"Invalid refresh journal: {journal}")
    if (journal / "committed").is_file():
        discard_journal(journal)
        return
    changes = json.loads((journal / "changes.json").read_text(encoding="utf-8"))
    restore = []
    for change in changes:
        key, before, after = change["path"], change["before"], change["after"]
        target = target_path(output, key, relative_path)
        actual = file_hash(target, digest)
        if actual not in (before, after):
            raise RefreshError(f"Refresh recovery found a separate edit. Preserve it before retrying: {target}")
        if actual == before:
            continue
        backup = journal / "backup" / relative_path(key, "backup path")
        if before is not None and file_hash(backup, digest) != before:
            raise RefreshError(f"Refresh recovery backup cannot be verified: {key}")
        restore.append((target, backup, before))
    for target, backup, before in reversed(restore):
        if before is None:
            target.unlink(missing_ok=True)
        else:
            temporary = journal / "restore.tmp"
            shutil.copy2(backup, temporary)
            target.parent.mkdir(parents=True, exist_ok=True)
            os.replace(temporary, target)
    discard_journal(journal)


def promote(output, stage, removals, new_files, old_files, digest, relative_path):
    changes = []
    desired = dict.fromkeys(removals)
    desired.update(new_files)
    for key, after in desired.items():
        target = target_path(output, key, relative_path)
        before = file_hash(target, digest)
        if before is not None and before != old_files.get(key):
            raise RefreshError(f"Managed file changed after validation: {target}")
        if before == after:
            continue
        if before is not None:
            backup = stage / "backup" / relative_path(key, "backup path")
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, backup)
            if digest(backup) != before:
                raise RefreshError(f"Managed file changed while backing it up: {target}")
        changes.append({"path": key, "before": before, "after": after})
    if not changes:
        return

    (stage / "changes.json").write_text(json.dumps(changes), encoding="utf-8")
    journal = journal_path(output)
    os.replace(stage, journal)
    try:
        for change in changes:
            key = change["path"]
            target = target_path(output, key, relative_path)
            if file_hash(target, digest) != change["before"]:
                raise RefreshError(f"Managed file changed during refresh: {target}")
            if change["after"] is None:
                target.unlink()
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                os.replace(journal / "new" / key, target)
        (journal / "committed").touch()
    except Exception:
        recover(output, digest, relative_path)
        raise
    discard_journal(journal)
