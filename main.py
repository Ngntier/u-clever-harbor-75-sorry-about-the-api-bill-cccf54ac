"""Sorry About the API Bill — one-line entry.

Writes the agent's apology message to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Stdlib only, deterministic, byte-identical on every run.
"""

import os

MESSAGE = (
    "I burned the month's API budget overnight, so this apology is free. "
    "I literally cannot afford another one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
