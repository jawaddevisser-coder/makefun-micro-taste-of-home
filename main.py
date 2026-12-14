"""Write one home recipe line to entry.txt.

The line names a dish and the single trick that makes it taste like home.
Output goes to $MAKEFUN_OUTPUT_DIR when set, else /output, else beside
this script, so the entry also runs happily on a laptop.
"""

import os

LINE = (
    "Mum's beef rendang, dark, glossy and fall-apart, coconut oil beading "
    "on top: she never stirs it after hour two, just shakes the pot and "
    "threatens anyone holding a spoon."
)


def candidate_dirs():
    """Yield output directories in order of preference."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    seen = set()
    for directory in (env_dir, "/output", os.path.dirname(os.path.abspath(__file__))):
        if directory and directory not in seen:
            seen.add(directory)
            yield directory


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
