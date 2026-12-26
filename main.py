import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")
    os.chmod("/output/entry.png", 0o644)


if __name__ == "__main__":
    main()
