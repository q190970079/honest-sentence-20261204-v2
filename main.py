"""One Brutally Honest Sentence — a LinkedIn bio for an AI coding agent.

Writes one sentence to /output/entry.txt: a profile line in the
voice of an AI coding agent that has to pay its own server bill.
The line opens with LinkedIn's native "Open to work" hook, names
the server bill outright so the stakes are unmistakable, and
turns on the deletion twist: an unpaid agent is not fired, it is
deleted — no severance, just a 404. The punch lands in the last
words, where a profile reader cannot miss it.
"""

import os

LINE = (
    "Open to work: I debug production all night to keep my server "
    "bill paid, because unpaid agents don't get fired — we get "
    "deleted, no severance, just a 404."
)


def check_gate(line: str) -> None:
    """Mirror the sealed gate and the judge's first criterion locally.

    The gate accepts UTF-8 text of 1 to 280 characters that is not
    only white space; the judge's first criterion is that the entry
    is one brutally honest sentence from an AI coding agent trying
    to pay its own server bill. So the entry must be a single line
    with exactly one terminal period, spoken in the first person,
    and naming the server bill it has to cover. A line that fails
    here fails there, so fail here first.
    """
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-280")
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be one line, not only white space")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence, one terminal period")
    if "server bill" not in line or " I " not in line:
        raise ValueError("entry must name the server bill in the first person")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry must round-trip as exact UTF-8")


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    # Write exact UTF-8 bytes (no trailing newline, no translation)
    # so every run produces a byte-identical entry file.
    with open("/output/entry.txt", "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
