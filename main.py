"""Hamster vs. Croissant: The Wordless Rescue (r3).

The picture was drawn first, before this program: a tiny hamster with a
miniature backpack hauling an enormous croissant by a red ribbon across a
sunlit kitchen counter, feet skidding through a butter slick, while a giant
cat paw reaches in from off-frame. No words anywhere -- the gag is the
strain, the scale, and the paw. This stdlib-only program copies that image
to the output path the harness judges.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    os.chmod("/output/entry.png", 0o644)


if __name__ == "__main__":
    main()
