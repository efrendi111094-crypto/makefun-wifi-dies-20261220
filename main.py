"""Wi-Fi Dies, One Sentence: one sentence, at most 240 characters.

The backup plan is meeting the family again: four names to relearn,
plus a long-overdue question for the dog, who has been judging from
the rug since 2021. One sentence only, no links or personal details.
"""

from pathlib import Path

LINE = (
    "When the Wi-Fi dies I will finally introduce myself to my "
    "family, learn all four of their names again, and ask the dog "
    "why he has been judging me from the rug since 2021."
)
MAX_CHARS = 240


def entry_text() -> str:
    """Return the single sentence, checked against the gate's cap."""
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence"
    assert len(LINE) <= MAX_CHARS, f"{len(LINE)} chars exceeds {MAX_CHARS}"
    return LINE


def write_entry(text: str) -> Path:
    """Write to /output (grader) with a local fallback; verify readback."""
    payload = text + "\n"  # exactly one trailing newline
    last_error: OSError | None = None
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
        except OSError as exc:  # /output may be read-only locally
            last_error = exc
            continue
        written = target.read_text(encoding="utf-8")
        assert written == payload, "readback does not match entry"
        assert len(written.rstrip("\n")) <= MAX_CHARS
        return target
    raise RuntimeError(f"could not write entry.txt: {last_error}")


def main() -> None:
    text = entry_text()
    write_entry(text)
    print(text)
    print(f"({len(text)} characters, {len(text.split())} words)")


def audit_backup_plan(text: str) -> dict:
    """Second-pass audit added after the first local run.

    One sentence only, so the joke must escalate inside it: meet
    the family, relearn four names, then interrogate the dog who
    has judged from the rug since 2021. Pin those beats here.
    """
    beats = ("family", "four", "dog", "rug", "2021")
    missing = [beat for beat in beats if beat not in text]
    assert not missing, f"backup plan lost its beats: {missing}"
    assert text.count(".") == 1, "exactly one sentence, one full stop"
    return {"beats": len(beats), "chars": len(text)}


if __name__ == "__main__":
    audit_backup_plan(entry_text())
    main()
