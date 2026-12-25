# Wisp golf card: copy the shipped picture to the gate path.
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "wisp-golf.jpg")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
# gate: 1024x1024 JPEG shipped in repo, under 1 MiB
# wisp golfer, lantern light, ninth green at dusk
