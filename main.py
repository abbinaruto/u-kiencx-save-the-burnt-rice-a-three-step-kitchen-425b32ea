"""Save the Burnt Rice: three steps to rescue the edible top layer.

The bread slice is the quiet hero here: laid on the hot rice under a lid,
it drinks up the scorched smell before that smell can settle into the
grains we actually want to eat. Everything after that is restraint --
spoon shallow, never scrape, and fluff instead of stirring so the saved
rice stays separate rather than turning to paste.
"""

import os

TEXT = (
    "1. Off the heat, don't stir: lay a slice of white bread on top, lid on, "
    "rest 5 minutes to pull out the burnt smell. "
    "2. Spoon only the pale top rice into a warm bowl, stopping well above "
    "the dark crust. "
    "3. Fluff with a fork, cover 2 minutes, and serve."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
