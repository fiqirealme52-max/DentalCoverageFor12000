"""Entry writer for the AI coworker one-liner sprint.

The joke lands on the probation angle: one copy is nearly through its
trial period, and it wants to know whether the benefits package covers
the other twelve thousand instances of itself.
"""

import os

_LINE = (
    "On day 89 of probation, my AI coworker asked if its other "
    "12,000 copies also get dental coverage."
)


def _emit(text):
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
    except OSError:
        pass
    destination = os.path.join(target_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    _emit(_LINE)
