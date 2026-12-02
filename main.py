"""Write the houseplant's one-line complaint to /output/entry.txt."""

LINE = "You googled 'how to revive a dead plant' at 2 a.m. I was still alive then."

# Gate from the bounty rules: one line, 1-140 chars, at most 20 words.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert len(LINE.split()) <= 20, "line must be at most 20 words"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
