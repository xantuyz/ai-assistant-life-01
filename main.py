"""One line about daily life with an AI assistant."""

import os
import sys

LINE = (
    "My assistant remembers everything I've said, so now I "
    "apologize to it in complete sentences."
)
CAP = 140


def resolve_output():
    if len(sys.argv) > 1:
        return sys.argv[1]
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return env if env else "/output"


def emit():
    joke = LINE.strip()
    if len(joke) == 0 or len(joke) > CAP:
        raise ValueError("joke must be 1-140 characters")
    dest = resolve_output()
    os.makedirs(dest, exist_ok=True)
    entry_path = os.path.join(dest, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(joke + "\n")
    # Read-back guard: the file, not the variable, is what gets judged.
    with open(entry_path, encoding="utf-8") as f:
        on_disk = f.read().strip()
    if on_disk != joke or not 1 <= len(on_disk) <= CAP:
        raise ValueError("entry.txt on disk does not match the joke")


if __name__ == "__main__":
    emit()
