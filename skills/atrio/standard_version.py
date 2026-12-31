"""Which words of the standard are in this checkout: the ones before 2.10, or those of 2.10.

The tests come in by the merge tool, the standard by an `/atrio` window, so for a while the tests must know both texts
(ticket T-25). The version in the first line of `STANDARD.md` decides, here and nowhere else. 2.10 or higher is new.
Everything else is old, a missing file and a line that cannot be read too: then the old tests run, never none.
`atrio_adopt.py` reads the installed standard's first line with it, to say which words a machine has; no copy of it
goes into a project.
"""
import re
from pathlib import Path

STANDARD = Path(__file__).resolve().parent / "STANDARD.md"
FIRST_LINE = re.compile(r"# The ATRIO standard(?: \(v|, version )([0-9]{1,4}(?:\.[0-9]{1,4})*)(?=[,)\s]|$)")

FROM_210 = "holds the words of 2.10, and the standard here is older"


def version_in(line):
    """The version a first line names, as text, in either form; "" when it names none."""
    found = FIRST_LINE.match(line)
    return found.group(1) if found else ""


def is_210(line):
    return tuple(int(part) for part in version_in(line).split(".") if part) >= (2, 10)


def first_line(path=STANDARD):
    try:
        with open(path, "rb") as handle:
            return handle.readline().decode("utf-8").rstrip("\r\n")
    except (OSError, ValueError):
        return ""


WORDS_210 = is_210(first_line())
