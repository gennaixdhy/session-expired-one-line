"""Your Session Has Expired — make.fun entry.

Writes exactly one line: the 'your session has expired, please
log in again' notice rewritten as funny and as painful as
possible. Deterministic, standard library only, no network.
The grader runs this as: python3 -P -s /bot/main.py with
MAKEFUN_OUTPUT_DIR=/output (see the competition requirements).
"""

import os

ENTRY = (
    "Your session expired at 3:02 a.m. — your cart, your form, "
    "and your 47 minutes of unsaved work have left the building."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be exactly one line")
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError("ENTRY must be 1-199 characters")
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be blank")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
