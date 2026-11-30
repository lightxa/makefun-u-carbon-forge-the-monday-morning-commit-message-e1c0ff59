"""Write one Monday-morning commit message to /output/entry.txt.

Deterministic, stdlib only, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "fix: the Sunday cleanup cron deleted every prod session, "
    "including its own, so Monday morning started with nobody logged in"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
