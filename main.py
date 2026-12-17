"""Write the alarm-clock image to the entry file.

The picture is a caption-free visual gag: a frantic twin-bell alarm
clock crashes cymbals on the belly of a huge orange cat, while the
cat sleeps on in a sleep mask, unbothered.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
# Gate: a whole PNG or JPEG, at most 1 MiB and 1024 by 1024.
TARGET = "/output/entry.png"


def main() -> None:
    """Copy the bundled JPEG to the gate's entry path."""
    # Both grader runs copy identical bytes.
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)


if __name__ == "__main__":
    main()
