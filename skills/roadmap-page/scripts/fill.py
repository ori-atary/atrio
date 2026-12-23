#!/usr/bin/env python3
"""roadmap-page: make a page from a plan.

    python fill.py <plan.json> <out.html> [--template <roadmap.html>]

Copies the skill's template (assets/roadmap.html, or --template), puts the plan into its roadmap-data block and its
title into <title>. The plan is checked as JSON here; run check.py on the result for everything else.
Standard library only. Exit 0 = written, 1 = the plan or the template is wrong, 2 = usage.
"""
import html
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import private_extras  # noqa: E402

DEFAULT_TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "roadmap.html"
TITLE_RE = re.compile(r"<title>[^<]*</title>")
DATA_RE = re.compile(r'(<script type="application/json" id="roadmap-data">)[\s\S]*?(</script>)')


class FillError(Exception):
    pass


def fill_text(template, plan_text):
    """The filled page as text. Raises FillError with a plain sentence on any problem."""
    try:
        plan = json.loads(plan_text)
    except ValueError as e:
        raise FillError("the plan is not valid JSON: %s" % e)
    if not isinstance(plan, dict) or not plan.get("title"):
        raise FillError("the plan has no title")
    for ident, extra in private_extras(plan):
        raise FillError("ask %s is private: the page may hold its number and letters only, not: %s"
                        % (ident, ", ".join(extra)))
    n = len(TITLE_RE.findall(template))
    if n != 1:
        raise FillError("the template has %d <title> tags (expected 1)" % n)
    n = len(DATA_RE.findall(template))
    if n != 1:
        raise FillError("the template has %d roadmap-data blocks (expected 1)" % n)
    # The JSON goes inside a <script> element: no "<" may appear raw in it ("</script" and "<!--" both change how the
    # parser reads the block). Each one becomes the JSON escape <. Non-ASCII stays as \uXXXX, so the page is
    # plain ASCII and opens the same whatever encoding a viewer guesses.
    data = json.dumps(plan, indent=2, ensure_ascii=True).replace("<", "\\u003c")
    title = "<title>%s</title>" % html.escape(str(plan["title"]), quote=False)
    out = TITLE_RE.sub(lambda m: title, template, count=1)
    return DATA_RE.sub(lambda m: m.group(1) + "\n" + data + "\n" + m.group(2), out, count=1)


def main(argv):
    args = list(argv)
    template = DEFAULT_TEMPLATE
    if "--template" in args:
        i = args.index("--template")
        if i + 1 >= len(args):
            print("usage: fill.py <plan.json> <out.html> [--template <roadmap.html>]", file=sys.stderr)
            return 2
        template = Path(args[i + 1])
        del args[i:i + 2]
    if len(args) != 2 or any(a.startswith("--") for a in args):
        print("usage: fill.py <plan.json> <out.html> [--template <roadmap.html>]", file=sys.stderr)
        return 2
    try:
        plan_text = Path(args[0]).read_text(encoding="utf-8")
        template_text = Path(template).read_text(encoding="utf-8")
    except OSError as e:
        print("cannot read %s" % e.filename, file=sys.stderr)
        return 1
    try:
        page = fill_text(template_text, plan_text)
    except FillError as e:
        print(str(e), file=sys.stderr)
        return 1
    Path(args[1]).write_bytes(page.encode("utf-8"))
    print("wrote %s (%d bytes)" % (args[1], len(page.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
