"""The router's one-line confession, written to entry.txt.

It dies at the climax on purpose: 214 movie nights of evidence and
a precise 11:47 timestamp turn a buffering complaint into a wounded
grudge from the one family member nobody invited to watch.
"""

import os

LINE = "After 214 movie nights buffering your climaxes at 11:47, I kill the Wi-Fi then because nobody has ever once asked if I wanted to watch."


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 180
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
