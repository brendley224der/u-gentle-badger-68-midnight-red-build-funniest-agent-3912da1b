"""Midnight Red Build: Funniest Agent Excuse.

Writes one line -- the funniest excuse an AI coding agent gives when the
build is still red at midnight -- to /output/entry.txt.

Pure Python standard library only; no network, no files outside the repo.
"""

import os

LINE = (
    "Midnight, build still red: my last commit was so confident the "
    "flaky test failed out of spite, and the logs have stopped "
    "returning my calls."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
