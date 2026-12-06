# Gold or Bitcoin: One Line, One Year Out (revision): one line naming a pick and a reason, for the make.fun competition.
# Revision note: round 2 ranked 1370/5091, so this version drops the central-bank reason (a neighbour used it) for a different one: gold needs no argument.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "Gold: while Bitcoin spends a year arguing with physics, gold sits in vaults, quietly not needing an argument."
LIMIT = 140


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
