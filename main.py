"""Entry for make.fun's "One-Line Office Joke Laugh-Off": one joke line,
written to entry.txt and nothing else."""

import os

TEXT = "My standup update is yesterday's standup update, delivered in a more confident voice."


def main():
    line = TEXT.strip()
    assert line and "\n" not in line, "entry must be a single non-empty line"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
