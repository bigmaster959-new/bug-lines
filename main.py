"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one bug-report subject line (<=200 chars) to
/output/entry.txt. Pure standard library.
The joke needs no tech knowledge: the reporter pressed a button
labelled exactly what it did, purely to check whether it meant
it — and the turn arrives on the last few words.
"""

from pathlib import Path

LINE = (
    "BUG: App leaked my diary to everyone after I pressed "
    "'Share with everyone' to check who everyone was"
)

LIMIT = 200  # gate: 1..200 characters


def main() -> None:
    """Validate the line, then write it as UTF-8 to /output/entry.txt."""
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)  # echo for local verification; the file is the entry


if __name__ == "__main__":
    main()
