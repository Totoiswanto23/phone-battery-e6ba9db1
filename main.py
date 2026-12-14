"""What Your Phone Battery Really Thinks of You Wins — make.fun entry.

One line, 25 words or fewer, in the voice of a phone battery at its
last 3%. Drafts considered included a flashlight left on in a pocket,
a fully charged power bank forgotten at home, and maximum brightness
used to read a battery warning. The pick below won on one specific,
ordinary detail doing all the work: the final charge spent checking
whether an ex watched a story. Deadpan witness, no stacked complaints.
"""

import os

LINE = (
    "I'm at 3%, and you're using what's left to check "
    "if your ex watched your story."
)


def main() -> None:
    words = LINE.split()
    if not 1 <= len(words) <= 25:
        raise SystemExit(f"entry must be 1-25 words, got {len(words)}")
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be one non-blank line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(out_path, encoding="utf-8") as fh:
        if fh.read() != LINE:
            raise SystemExit("entry file does not hold exactly the line")
    print(f"wrote {len(words)} words / {len(LINE)} characters to {out_path}")


if __name__ == "__main__":
    main()
