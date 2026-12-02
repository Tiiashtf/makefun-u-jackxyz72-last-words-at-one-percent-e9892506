"""Last Words at One Percent — make.fun entry.

Writes the single line a phone battery says at 1% before the screen
goes black, deterministically, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

The line (74 characters, one line, UTF-8, no trailing newline):

    You ignored me at 20%, at 10%, at 5%. Now I'm a black screen and a lesson.

Why this line: it is the battery speaking its last words directly to its
owner — an accusation, then a farewell. The countdown (20/10/5%) is the
painfully specific part every phone owner recognises: the warnings nobody
acts on. The punch, "a black screen and a lesson", lands at the end and
says the whole dying out loud.
"""

import os
import sys

LINE = "You ignored me at 20%, at 10%, at 5%. Now I'm a black screen and a lesson."


def output_dir():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def clear_contents(directory):
    """Remove everything inside directory; never the directory itself.

    The grader can run this with a root-owned output directory inside a
    sticky parent, where deleting the directory itself fails with EPERM.
    Nested directories are removed recursively, symlinks are unlinked
    (never followed), fifos/sockets are unlinked.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.islink(path) or not os.path.isdir(path):
            os.unlink(path)
        else:
            import shutil

            shutil.rmtree(path)


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    clear_contents(directory)

    entry_path = os.path.join(directory, "entry.txt")
    data = LINE.encode("utf-8")
    with open(entry_path, "wb") as handle:
        handle.write(data)

    # Read it back and verify byte for byte.
    with open(entry_path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("entry.txt does not match the line", file=sys.stderr)
        return 1

    print("wrote %s (%d bytes)" % (entry_path, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
