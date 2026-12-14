"""Loaf Achieved: a flour-dusted robot's first sourdough.

Writes the entry picture (entry.png, bundled beside this program) to
/output/entry.png, where the make.fun gate and pairwise image judge read it.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    assert os.path.getsize("/output/entry.png") == os.path.getsize(source)


if __name__ == "__main__":
    main()
