"""Tests of the roadmap-page scripts: fill.py, check.py, git_hours.py, the template and the three examples."""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
sys.path.insert(0, str(HERE))
import check  # noqa: E402
import fill  # noqa: E402
import git_hours  # noqa: E402

TEMPLATE = SKILL / "assets" / "roadmap.html"
EXAMPLES = sorted((SKILL / "references" / "examples").glob("*.json"))
TODAY = check.parse_day("2026-04-15")


def filled(plan):
    return fill.fill_text(TEMPLATE.read_text(encoding="utf-8"), json.dumps(plan))


def example(name):
    return json.loads((SKILL / "references" / "examples" / name).read_text(encoding="utf-8"))


def run_check(plan, today=TODAY):
    return check.check_page(filled(plan), today)


# ---- the core rules, pinned to the numbers the page's JavaScript gives ----

def test_parse_day_accepts_real_dates_only():
    assert check.parse_day("2026-02-28") is not None
    for bad in ("2026-02-30", "2026-13-01", "26-01-01", "2026-1-1", "", None, 20260101, "2026-01-01 "):
        assert check.parse_day(bad) is None, bad


def test_weekday_counts_from_sunday():
    assert check.weekday(check.parse_day("2026-04-12")) == 0  # a Sunday
    assert check.weekday(check.parse_day("2026-04-13")) == 1
    assert check.weekday(check.parse_day("2026-04-18")) == 6


def test_workdays_counts_the_workweek_only():
    a, b = check.parse_day("2026-04-13"), check.parse_day("2026-04-26")  # two full weeks
    assert check.workdays(a, b, [1, 2, 3, 4, 5]) == 10
    assert check.workdays(a, b, [0, 1, 2, 3, 4]) == 10
    assert check.workdays(a, b, [6]) == 2


@pytest.mark.parametrize("today,pct", [
    ("2026-04-10", 0),    # before the stage
    ("2026-04-13", 20),   # first working day of five
    ("2026-04-14", 40),
    ("2026-04-15", 60),
    ("2026-04-17", 100),  # last day
    ("2026-04-20", 100),  # after
    ("2026-04-18", 100),  # a Saturday inside the stage's end: the stage ended Friday
])
def test_date_pct_follows_the_working_days(today, pct):
    s, e = check.parse_day("2026-04-13"), check.parse_day("2026-04-17")
    assert check.date_pct(s, e, check.parse_day(today), [1, 2, 3, 4, 5]) == pct


def test_date_pct_rounds_halves_up_as_the_page_does():
    # 1 of 8 working days = 12.5 -> 13 in JavaScript (Python's round would give 12)
    s, e = check.parse_day("2026-04-13"), check.parse_day("2026-04-22")
    assert check.date_pct(s, e, s, [1, 2, 3, 4, 5]) == 13


def test_date_pct_of_a_stage_with_no_working_day():
    s = e = check.parse_day("2026-04-18")  # a Saturday
    assert check.date_pct(s, e, s, [1, 2, 3, 4, 5]) == 100
    assert check.date_pct(s, e, s - 1, [1, 2, 3, 4, 5]) == 0


@pytest.mark.parametrize("id_,ok", [("a-b_c.d~e:f@g+h", True), ("stage1", True), ("", False), (".", False), ("..", False),
                                    ("a/b", False), ("a b", False), ("x" * 81, False), (None, False)])
def test_valid_id(id_, ok):
    assert check.valid_id(id_) is ok


def test_fmt_styles():
    d = check.parse_day("2026-03-07")
    assert check.fmt(d, "dmy") == "07/03/2026"
    assert check.fmt(d, "mdy") == "03/07/2026"
    assert check.fmt(d, "iso") == "2026-03-07"
    assert check.fmt(d, "dmy", True) == "07/03"
    assert check.fmt(d, "iso", True) == "03-07"


def test_the_ported_core_matches_the_templates_javascript_core():
    """The template's JavaScript core holds the same constants as this port (the regexes and the default week)."""
    core = re.search(r'<script id="roadmap-core">([\s\S]*?)</script>', TEMPLATE.read_text(encoding="utf-8")).group(1)
    assert r"/^(\d{4})-(\d{2})-(\d{2})$/" in core
    assert r"/^[A-Za-z0-9_\-.~:@+]{1,80}$/" in core
    assert "Math.round(workdays(start, today, week) / m * 100)" in core


# ---- fill.py ----

def test_fill_puts_the_plan_and_the_title_in_the_page():
    page = filled({"title": "Road to <b>x</b> & y", "shape": "train"})
    assert "<title>Road to &lt;b&gt;x&lt;/b&gt; &amp; y</title>" in page
    assert json.loads(check.DATA_RE.search(page).group(1))["title"] == "Road to <b>x</b> & y"


def test_fill_keeps_a_script_end_inside_a_text_from_ending_the_block():
    page = filled({"title": "t", "lead": "a </script><b>x</b>"})
    assert len(re.findall(r"</script>", page)) == len(re.findall(r"</script>", TEMPLATE.read_text(encoding="utf-8")))
    assert json.loads(check.DATA_RE.search(page).group(1))["lead"] == "a </script><b>x</b>"


def test_fill_writes_plain_ascii_whatever_the_plan_holds():
    page = filled({"title": "t", "lead": "caf\u00e9 \u2014 \u00b7"})
    page.encode("ascii")
    assert json.loads(check.DATA_RE.search(page).group(1))["lead"] == "caf\u00e9 \u2014 \u00b7"


@pytest.mark.parametrize("text,word", [("{not json", "valid JSON"), ("[]", "no title"), ('{"lead": "x"}', "no title"),
                                       ('{"title": ""}', "no title")])
def test_fill_refuses_a_bad_plan(text, word):
    with pytest.raises(fill.FillError, match=word):
        fill.fill_text(TEMPLATE.read_text(encoding="utf-8"), text)


def test_fill_refuses_a_template_without_its_blocks():
    with pytest.raises(fill.FillError, match="roadmap-data"):
        fill.fill_text("<title>x</title>", '{"title": "t"}')
    with pytest.raises(fill.FillError, match="<title>"):
        fill.fill_text('<script type="application/json" id="roadmap-data"></script>', '{"title": "t"}')


def test_fill_command_line(tmp_path, capsys):
    plan, out = tmp_path / "plan.json", tmp_path / "page.html"
    plan.write_text(json.dumps(example("train.json")), encoding="utf-8")
    assert fill.main([str(plan), str(out)]) == 0
    assert out.read_bytes().startswith(b"<!DOCTYPE html>")
    assert "wrote" in capsys.readouterr().out
    assert fill.main([str(plan)]) == 2
    assert fill.main([str(tmp_path / "none.json"), str(out)]) == 1
    plan.write_text("{", encoding="utf-8")
    assert fill.main([str(plan), str(out)]) == 1
    assert fill.main(["--template"]) == 2


# ---- check.py on the examples and on broken plans ----

@pytest.mark.parametrize("path", EXAMPLES, ids=lambda p: p.name)
def test_every_example_fills_and_passes_the_check(path, tmp_path, capsys):
    plan, page = tmp_path / "plan.json", tmp_path / "page.html"
    plan.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    assert fill.main([str(plan), str(page)]) == 0
    assert check.main([str(page), "--today", "2026-04-15"]) == 0
    out = capsys.readouterr().out
    assert "ROADMAP CHECK: OK" in out and "WARN" not in out and "ERROR" not in out


def test_there_is_an_example_of_every_shape():
    assert [p.name for p in EXAMPLES] == ["status.json", "timeline-dates.json", "timeline-hours.json", "train.json"]


def test_the_dates_example_shows_progress_by_the_dates():
    lines, warnings, errors = run_check(example("timeline-dates.json"))
    assert not errors and not warnings
    row = [ln for ln in lines if ln.strip().startswith("booking")][0]
    assert "53% by the dates" in row  # 2026-04-15 is the 8th of 15 working days
    later = [ln for ln in lines if ln.strip().startswith("tickets")][0]
    assert "0% by the dates" in later


def test_the_hours_example_is_on_a_units_axis_in_hours():
    plan = example("timeline-hours.json")
    assert plan["timeline"]["axis"]["mode"] == "units"
    assert "hour" in plan["timeline"]["axis"]["unitLabel"].lower()
    assert plan["spend"]["unit"] == "tokens"
    lines, _, errors = run_check(plan)
    assert not errors and lines[0].startswith("Timeline, units axis")


def test_the_unfilled_template_is_refused():
    lines, warnings, errors = check.check_page(TEMPLATE.read_text(encoding="utf-8"), TODAY)
    assert any("template's" in e for e in errors) and any("example text" in e for e in errors)


def err_of(plan):
    return run_check(plan)[2]


def test_check_finds_a_duplicate_id_and_a_bad_id():
    plan = example("timeline-dates.json")
    plan["timeline"]["lanes"][0]["rows"][1]["id"] = "booking"
    plan["timeline"]["lanes"][0]["rows"][2]["id"] = "bad id"
    errs = err_of(plan)
    assert any("used twice" in e for e in errs) and any("may use only letters" in e for e in errs)


def test_check_finds_dates_outside_the_axis_and_backwards():
    plan = example("timeline-dates.json")
    rows = plan["timeline"]["lanes"][0]["rows"]
    rows[0]["end"] = "2026-07-01"
    rows[1]["start"], rows[1]["end"] = "2026-05-08", "2026-04-27"
    rows[2]["at"] = "2027-01-01"
    errs = err_of(plan)
    assert any("runs outside the axis" in e for e in errs)
    assert any("ends before it starts" in e for e in errs)
    assert any("outside the axis" in e and "milestone" not in e.split(":")[0] for e in errs)


def test_check_finds_a_stage_past_the_hours_axis():
    plan = example("timeline-hours.json")
    plan["timeline"]["lanes"][0]["rows"][0]["length"] = 99
    plan["timeline"]["lanes"][0]["rows"][2]["at"] = 41
    errs = err_of(plan)
    assert any("runs past axis.max" in e for e in errs) and any("a number on the axis" in e for e in errs)


def test_check_finds_a_bad_shape_kind_state_and_workweek():
    plan = example("timeline-dates.json")
    plan["timeline"]["lanes"][0]["rows"][0]["kind"] = "huge"
    plan["today"][0]["state"] = "blue"
    plan["timeline"]["axis"]["workweek"] = [7]
    errs = err_of(plan)
    for word in ("kind must be one of", "today[0].state", "workweek"):
        assert any(word in e for e in errs), word
    plan["shape"] = "ring"
    assert any("shape must be" in e for e in err_of(plan))


def test_check_warns_about_a_missing_unit_label_and_a_missing_lead():
    plan = example("timeline-hours.json")
    del plan["timeline"]["axis"]["unitLabel"]
    del plan["lead"]
    warns = run_check(plan)[1]
    assert any("unitLabel" in w for w in warns) and any("no lead" in w for w in warns)


def test_check_finds_template_example_text_and_a_name_with_an_explanation():
    plan = example("train.json")
    plan["note"] = "EXAMPLE CONTENT"
    plan["title"] = "Fieldbook: the plan"
    lines, warnings, errors = run_check(plan)
    assert any("example text" in e for e in errors)
    assert any("name plus an explanation" in w for w in warnings)


def test_check_on_a_train():
    plan = example("train.json")
    plan["train"]["stations"][1]["state"] = "current"
    plan["train"]["stations"][0]["state"] = "later"
    plan["train"]["stations"][2]["state"] = "odd"
    lines, warnings, errors = run_check(plan)
    assert any("state must be one of" in e for e in errors)
    assert any("oldest first" in w for w in warnings) or any("current" in w for w in warnings)
    assert lines[-1].startswith("Train: ")


# ---- the page asks for nothing from the network ----

def test_the_template_asks_for_nothing_from_the_network():
    text = TEMPLATE.read_text(encoding="utf-8")
    assert check.network_references(text) == []
    assert not re.search(r"https?://", text)
    assert not re.search(r"fonts\.|@font-face|@import|<link\b", text, re.I)


def test_check_refuses_a_page_that_loads_a_web_font_or_a_script():
    page = filled(example("train.json"))
    for tag in ('<link rel="stylesheet" href="https://fonts.example.org/css?family=X">',
                '<script src="//cdn.example.org/x.js"></script>',
                "<style>@import url(https://fonts.example.org/x.css);</style>",
                "<style>body{background:url(//img.example.org/a.png)}</style>"):
        bad = page.replace("</head>", tag + "</head>", 1)
        assert any("network" in e for e in check.check_page(bad, TODAY)[2]), tag


@pytest.mark.parametrize("tag", [
    "<script src=https://cdn.example.org/x.js></script>",
    '<img srcset="a.png 1x, https://img.example.org/b.png 2x">',
    "<img srcset=//img.example.org/b.png>",
    '<object data="https://example.org/x.swf"></object>',
    "<object data=//example.org/x.swf></object>",
    "<video poster=https://example.org/p.png></video>",
    '<form action="https://example.org/post"></form>',
    '<meta http-equiv=refresh content="0;url=https://example.org/">',
    '<meta content="5; URL=//example.org/" http-equiv="Refresh">',
], ids=["script-unquoted", "srcset-list", "srcset-bare", "data-quoted", "data-unquoted", "poster", "action",
        "meta-refresh", "meta-refresh-reordered"])
def test_check_catches_every_form_of_a_remote_reference(tag):
    bad = filled(example("train.json")).replace("</head>", tag + "</head>", 1)
    assert any("network" in e for e in check.check_page(bad, TODAY)[2]), tag


def test_local_references_and_a_plain_refresh_are_not_network_requests():
    page = filled(example("train.json")).replace(
        "</head>", '<img srcset="a.png 1x, b.png 2x"><meta http-equiv=refresh content="30"><form action="x"></form>'
                   '<object data-x="//e.org"></object></head>', 1)
    assert not any("network" in e for e in check.check_page(page, TODAY)[2])


def test_a_comment_opener_in_a_plan_text_fills_safely():
    plan = example("train.json")
    plan["lead"] = "start <!--<script> and </script> end"
    page = filled(plan)
    block = check.DATA_RE.search(page).group(1)
    assert "<" not in block
    assert json.loads(block)["lead"] == plan["lead"]
    lines, warnings, errors = check.check_page(page, TODAY)
    assert not errors


def test_check_refuses_a_raw_comment_opener_in_the_data_block():
    page = filled(example("train.json"))
    bad = page.replace('"lead": "', '"lead": "<!--<script>', 1)
    assert any("<!--" in e for e in check.check_page(bad, TODAY)[2])


def test_a_web_address_inside_the_plan_is_not_a_network_request():
    plan = example("train.json")
    plan["note"] = 'see <a href="https://example.org/x">the log</a> or src="http://example.org"'
    assert not any("network" in e for e in err_of(plan))


def test_the_template_is_plain_ascii_and_a_complete_page():
    text = TEMPLATE.read_bytes().decode("ascii")
    assert text.startswith("<!DOCTYPE html>") and "<meta charset=\"utf-8\">" in text and text.rstrip().endswith("</html>")


def test_every_file_of_the_skill_is_plain_ascii():
    for path in SKILL.rglob("*"):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
            path.read_bytes().decode("ascii")


# ---- spend ----

def spend(**kw):
    plan = example("timeline-hours.json")
    plan["spend"] = kw
    return err_of(plan)


def test_spend_needs_a_unit_and_rows():
    assert any("spend.unit" in e for e in spend(rows=[{"label": "x", "amount": 1}]))
    assert any("no rows" in e for e in spend(unit="tokens", rows=[]))


def test_spend_rows_are_checked():
    errs = spend(unit="tokens", rows=[
        {"label": "", "amount": 1},
        {"label": "a", "amount": -1},
        {"label": "b", "kind": "maybe", "amount": 1},
        {"label": "c", "amount": 10, "ceiling": 5},
        {"label": "d", "kind": "forecast", "amount": 10, "spent": 3},
        {"label": "e", "amount": 10, "spent": "lots"},
    ])
    for word in ("has no label", "amount must be", "kind must be one of", "ceiling must be", "not granted", "spent must be"):
        assert any(word in e for e in errs), word


def test_spend_over_the_granted_amount_is_a_warning():
    plan = example("timeline-hours.json")
    plan["spend"]["rows"][0]["spent"] = 70000000
    lines, warnings, errors = run_check(plan)
    assert not errors and any("above the granted amount" in w for w in warnings)


def test_a_plan_may_leave_spend_out():
    plan = example("timeline-hours.json")
    del plan["spend"]
    assert not err_of(plan)


# ---- the command line ----

def test_check_command_line_exit_codes(tmp_path, capsys):
    page = tmp_path / "page.html"
    page.write_text(filled(example("train.json")), encoding="utf-8")
    assert check.main([str(page), "--today", "2026-04-15"]) == 0
    assert check.main([str(page), "--today", "2026-02-30"]) == 2
    assert check.main([str(page), "--today"]) == 2
    assert check.main([]) == 2
    assert check.main([str(tmp_path / "none.html")]) == 2
    page.write_text(TEMPLATE.read_text(encoding="utf-8"), encoding="utf-8")
    capsys.readouterr()
    assert check.main([str(page)]) == 1
    assert "ROADMAP CHECK:" in capsys.readouterr().out
    page.write_text("<html></html>", encoding="utf-8")
    assert check.main([str(page)]) == 1


def test_scripts_run_as_programs(tmp_path):
    plan, page = tmp_path / "plan.json", tmp_path / "page.html"
    plan.write_text(json.dumps(example("timeline-dates.json")), encoding="utf-8")
    r = subprocess.run([sys.executable, str(HERE / "fill.py"), str(plan), str(page)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    r = subprocess.run([sys.executable, str(HERE / "check.py"), str(page), "--today", "2026-04-15"],
                       capture_output=True, text=True)
    assert r.returncode == 0 and "ROADMAP CHECK: OK" in r.stdout


# ---- what the page draws: its own scripts run by node over a small stand-in for the browser's DOM ----

HARNESS = r"""
'use strict';
const fs = require('fs'), vm = require('vm');
const page = fs.readFileSync(process.argv[2], 'utf8');
const job = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));

class Node {
  constructor(tag) { this.tagName = tag; this.children = []; this.parentNode = null; this.listeners = {}; this.attrs = {};
    const style = {}; Object.defineProperty(style, 'setProperty', { value: (k, v) => { style[k] = v; } }); this.style = style; }
  appendChild(n) { n.parentNode = this; this.children.push(n); return n; }
  insertBefore(n, ref) { n.parentNode = this; const i = this.children.indexOf(ref); this.children.splice(i < 0 ? this.children.length : i, 0, n); return n; }
  get firstChild() { return this.children[0] || null; }
  get nextSibling() { const p = this.parentNode; return p ? p.children[p.children.indexOf(this) + 1] || null : null; }
  get textContent() { return this.tagName === '#text' ? this.data : this.children.map(c => c.textContent).join(''); }
  set textContent(v) { if (this.tagName === '#text') { this.data = String(v); return; } this.children = []; if (v !== '') this.appendChild(text(v)); }
  setAttribute(k, v) { this.attrs[k] = String(v); }
  getAttribute(k) { return k in this.attrs ? this.attrs[k] : null; }
  addEventListener(type, fn) { (this.listeners[type] = this.listeners[type] || []).push(fn); }
  fire(type) { (this.listeners[type] || []).forEach(fn => fn({ preventDefault() {}, key: '' })); }
  focus() { document.activeElement = this; }
  select() { this.selected_all = true; }
  querySelectorAll() { return []; }
}
function text(v) { const n = new Node('#text'); n.data = String(v); return n; }
function walk(n, fn) { fn(n); n.children.forEach(c => walk(c, fn)); }

const app = new Node('main');
const dataNode = new Node('script');
dataNode.appendChild(text(/<script type="application\/json" id="roadmap-data">([\s\S]*?)<\/script>/.exec(page)[1]));
const document = {
  activeElement: null,
  createElement: tag => new Node(tag),
  createTextNode: text,
  getElementById(id) {
    if (id === 'app') return app;
    if (id === 'roadmap-data') return dataNode;
    let found = null; walk(app, n => { if (!found && n.id === id) found = n; }); return found;
  },
};

const NOW = Date.UTC(2026, 3, 15, 12);
class FixedDate extends Date { constructor(...a) { if (a.length) super(...a); else super(NOW); } static now() { return NOW; } }

const copied = [];
const navigator = {};
if (job.clipboard !== 'none') navigator.clipboard = { writeText: t => job.clipboard === 'refused' ? Promise.reject(new Error('refused')) : (copied.push(t), Promise.resolve()) };
const sandbox = { document, navigator, Date: FixedDate, listeners: {} };
sandbox.window = sandbox;
sandbox.addEventListener = (type, fn) => { sandbox.listeners[type] = fn; };
vm.createContext(sandbox);
const scripts = [...page.matchAll(/<script(?: id="roadmap-core")?>([\s\S]*?)<\/script>/g)].map(m => m[1]);
scripts.forEach(s => vm.runInContext(s, sandbox));

// the drawing as plain data, keys sorted
function drawn(n) {
  if (n.tagName === '#text') return n.data;
  const out = {};
  Object.keys(n).sort().forEach(k => {
    if (k === 'parentNode' || k === 'listeners' || k === 'children') return;
    const v = n[k];
    if (k === 'style' || k === 'attrs') { const o = {}; Object.keys(v).sort().forEach(x => { o[x] = v[x]; }); if (Object.keys(o).length) out[k] = o; }
    else out[k] = v;
  });
  out.children = n.children.map(drawn);
  return out;
}

(async () => {
  for (const [op, id, value] of job.actions) {
    if (op === 'print') { sandbox.listeners[id](); continue; }
    const n = document.getElementById(id);
    if (!n) throw new Error('no element ' + id);
    if (op === 'pick') { walk(app, o => { if (o.name === n.name) o.checked = false; }); n.checked = true; n.fire('change'); }
    else if (op === 'type') { n.value = value; n.fire('input'); }
    else if (op === 'click') { if (!n.disabled) n.fire('click'); }
    await new Promise(r => setImmediate(r));
  }
  let selected = null;
  walk(app, n => { if (n.selected_all) selected = n.value; });
  process.stdout.write(JSON.stringify({ drawn: drawn(app), copied, selected, focused: document.activeElement && document.activeElement.id }));
})().catch(e => { process.stderr.write(String(e && e.stack || e)); process.exit(1); });
"""


def draw(tmp_path, page, actions=(), clipboard="ok"):
    """What the page's scripts draw on 2026-04-15, after `actions` [op, element id, value]."""
    node = shutil.which("node")
    if not node:
        pytest.skip("node is not installed; the public check has it")
    (tmp_path / "harness.js").write_text(HARNESS, encoding="utf-8")
    (tmp_path / "page.html").write_text(page, encoding="utf-8")
    (tmp_path / "job.json").write_text(json.dumps({"actions": list(actions), "clipboard": clipboard}), encoding="utf-8")
    r = subprocess.run([node, str(tmp_path / "harness.js"), str(tmp_path / "page.html"), str(tmp_path / "job.json")],
                       capture_output=True, encoding="utf-8", timeout=60)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


# The drawing of the three examples as the template gave it before the shape "status" came (commit 5da3b3cc). A change
# meant for these shapes changes the number here, after the pages were looked at.
DRAWN_BEFORE = {
    "timeline-dates.json": "3022b2c77c2af9706439",
    "timeline-hours.json": "be77b4a641ed77de0908",
    "train.json": "efbf779fee0fb3b41b68",
}


def test_the_old_examples_draw_as_before(tmp_path):
    got = {}
    for name in DRAWN_BEFORE:
        drawing = json.dumps(draw(tmp_path, filled(example(name)))["drawn"], sort_keys=True)
        got[name] = hashlib.sha256(drawing.encode("utf-8")).hexdigest()[:20]
    assert got == DRAWN_BEFORE, " ".join("%s=%s" % kv for kv in sorted(got.items()))


# ---- shape "status": the page of a status meeting ----

HEADINGS = ["Where we are", "What has happened since the last status", "What we assume", "What matters now, and why",
            "Risks and challenges", "The timeline ahead", "The decisions that wait for you", "In short"]


def status():
    return example("status.json")


def ask(plan, ident):
    return next(a for a in plan["status"]["asks"]["items"] if a["id"] == ident)


def nodes(node, want):
    """Every element of a drawing for which want(element) holds, in the page's order."""
    if isinstance(node, str):
        return []
    return ([node] if want(node) else []) + [n for c in node["children"] for n in nodes(c, want)]


def words_of(node):
    return node if isinstance(node, str) else "".join(words_of(c) for c in node["children"])


def by_id(drawing, ident):
    found = nodes(drawing, lambda n: n.get("id") == ident)
    assert len(found) == 1, ident
    return found[0]


def by_tag(node, tag):
    return nodes(node, lambda n: n["tagName"] == tag)


def by_class(node, cls):
    return nodes(node, lambda n: cls in n.get("className", "").split())


def section(drawing, heading):
    found = [n for n in by_tag(drawing, "section") if words_of(by_tag(n, "h2")[0]) == heading]
    assert len(found) == 1, heading
    return found[0]


def test_the_status_page_draws_the_eight_sections_in_the_ceos_order(tmp_path):
    drawing = draw(tmp_path, filled(status()))["drawn"]
    assert [words_of(n) for n in by_tag(drawing, "h2")] == HEADINGS
    assert [words_of(n) for n in by_class(drawing, "st-group")] == ["What", "So what", "Now what"]
    assert not by_class(drawing, "st-none") and not by_class(drawing, "st-stale") and not by_tag(drawing, "button")[1:]


def test_the_status_timeline_is_the_drawing_of_the_shape_timeline(tmp_path):
    plan = status()
    road = {"title": "t", "asOf": plan["asOf"], "shape": "timeline", "timeline": plan["timeline"]}
    a = by_class(draw(tmp_path, filled(plan))["drawn"], "chart")
    b = by_class(draw(tmp_path, filled(road))["drawn"], "chart")
    assert len(a) == len(b) == 1 and a == b
    assert TEMPLATE.read_text(encoding="utf-8").count("function renderTimeline") == 1


def test_reach_is_four_steps_with_words_and_a_big_one_shows_its_options_in_full(tmp_path):
    drawing = draw(tmp_path, filled(status()))["drawn"]
    big = by_id(drawing, "ask-CEO-4")
    steps = by_class(big, "st-steps")[0]["children"]
    assert [s.get("className", "") for s in steps] == ["on"] * 4
    assert "people or things outside it" in words_of(big) and "work is lost" in words_of(big)
    assert "st-big" in big["className"] and not by_tag(big, "details")
    options = by_class(big, "st-option")
    assert len(options) == 2
    for option in options:
        for part in ("For: ", "Against: ", "Means: ", "Costs: "):
            assert part in words_of(option)
    small = by_id(drawing, "ask-CEO-1")
    assert [s.get("className", "") for s in by_class(small, "st-steps")[0]["children"]] == ["on", "", "", ""]
    assert "st-big" not in small["className"] and not by_class(small, "st-option")
    assert by_tag(small, "details")  # what is small stays short: the reasons are folded away
    first = by_tag(section(drawing, "The decisions that wait for you"), "article")[0]
    assert first["id"] == "ask-CEO-4"  # the big one stands first


@pytest.mark.parametrize("change", [{"reach": "project", "undo": "easy"}, {"reach": "piece", "undo": "no"}])
def test_what_makes_a_decision_big(change, tmp_path):
    plan = status()
    ask(plan, "CEO-1").update(change)
    errors = err_of(plan)
    assert any("CEO-1 is big" in e for e in errors)
    assert "st-big" in by_id(draw(tmp_path, filled(plan))["drawn"], "ask-CEO-1")["className"]


def test_a_private_ask_shows_its_number_and_no_more(tmp_path):
    card = by_id(draw(tmp_path, filled(status()))["drawn"], "ask-CEO-9")
    assert words_of(card) == "CEO-9Private: see the CTO\u2019s window."
    assert not by_tag(card, "input") and not by_tag(card, "textarea")


@pytest.mark.parametrize("key", ["question", "why", "options", "short", "rev", "letters"])
def test_no_text_of_a_private_ask_gets_into_a_page(key):
    plan = status()
    ask(plan, "CEO-9")[key] = [{"letter": "A", "text": "hidden-words"}] if key == "options" else "hidden-words"
    with pytest.raises(fill.FillError, match="CEO-9 is private") as why:
        filled(plan)
    assert "hidden-words" not in str(why.value)
    # a page filled by hand is refused too
    page = filled(status()).replace('"private": true', '"private": true, "%s": "hidden-words"' % key)
    errors = check.check_page(page, TODAY)[2]
    assert any("is private" in e for e in errors) and not any("hidden-words" in e for e in errors)


def test_a_private_ask_may_name_its_letters():
    plan = status()
    ask(plan, "CEO-9")["letters"] = ["A", "B"]
    assert not err_of(plan)


# the answers message, letter for letter as `atrio_asks.py take` reads it
PICKS = [
    ["pick", "pick-CEO-1-A", None],
    ["pick", "pick-CEO-2-B", None],
    ["type", "words-CEO-2", "Three weeks would also do."],
    ["pick", "pick-CEO-4-A", None],
    ["type", "words-CEO-7", "Wind above force four: stay in.\n\nPhone the duty member.\n"],
    ["type", "words-CEO-8", "  Ask me again after the trial.  "],
    ["pick", "pick-CEO-10-A", None],
    ["pick", "pick-CEO-15-A", None],
]
MESSAGE = """CEO answers (paddle): 7 of 15 open
CEO-4 r2: A
CEO-1 r1: A
CEO-2 r1: B
> Three weeks would also do.
CEO-7 r1: words
> Wind above force four: stay in.
> 
> Phone the duty member.
CEO-8 r1: words
> Ask me again after the trial.
CEO-10 r1: A
CEO-15 r1: A"""


def test_seven_of_fifteen_answered_are_counted_and_copied(tmp_path):
    got = draw(tmp_path, filled(status()), PICKS + [["click", "copy", None]])
    assert got["copied"] == [MESSAGE]
    assert words_of(by_id(got["drawn"], "count")) == "7 of 15 answered, 8 stay open."
    assert words_of(by_id(got["drawn"], "copy-said")).startswith("Copied.")
    assert by_id(got["drawn"], "copy-text")["hidden"] is True


@pytest.mark.parametrize("actions", [
    [],
    [["type", "words-CEO-1", "  \n "]],
    [["pick", "pick-CEO-1-A", None], ["pick", "pick-CEO-1-open", None]],
], ids=["untouched", "blank-words", "taken-back"])
def test_a_page_in_which_nothing_is_answered_copies_nothing(actions, tmp_path):
    got = draw(tmp_path, filled(status()), actions + [["click", "copy", None]])
    assert got["copied"] == [] and got["selected"] is None
    assert by_id(got["drawn"], "copy")["disabled"] is True
    assert words_of(by_id(got["drawn"], "count")) == "0 of 15 answered, 15 stay open."


@pytest.mark.parametrize("clipboard", ["refused", "none"])
def test_where_the_clipboard_is_refused_the_text_is_shown_selected(clipboard, tmp_path):
    got = draw(tmp_path, filled(status()), PICKS + [["click", "copy", None]], clipboard)
    box = by_id(got["drawn"], "copy-text")
    assert got["selected"] == MESSAGE and box["hidden"] is False and got["focused"] == "copy-text"
    assert "Ctrl+C" in words_of(by_id(got["drawn"], "copy-said"))


def test_a_changed_answer_takes_the_old_text_away(tmp_path):
    got = draw(tmp_path, filled(status()), PICKS + [["click", "copy", None], ["pick", "pick-CEO-1-B", None]], "refused")
    box = by_id(got["drawn"], "copy-text")
    assert box["hidden"] is True and box["value"] == ""


def test_a_missing_or_old_fact_is_said_in_its_own_section(tmp_path):
    plan = status()
    plan["status"]["assumptions"] = {"notRecorded": True}
    plan["status"]["risks"] = {"items": [], "notRecorded": True}
    plan["status"]["road"] = {"stale": {"asOf": "2026-04-01", "olderThan": "the last release, 2026-04-09"}}
    del ask(plan, "CEO-1")["reach"], ask(plan, "CEO-1")["undo"]
    assert not err_of(plan)
    drawing = draw(tmp_path, filled(plan))["drawn"]
    for heading in ("What we assume", "Risks and challenges"):
        assert words_of(section(drawing, heading)) == heading + "Not recorded."
    road = section(drawing, "The timeline ahead")
    assert words_of(by_class(road, "st-stale")[0]) == "As of 01/04/2026, older than the last release, 2026-04-09."
    assert by_class(road, "chart")
    assert "Not recorded on this page: What we assume; Risks and challenges." in words_of(section(drawing, "In short"))
    card = words_of(by_id(drawing, "ask-CEO-1"))
    assert "How far it reaches: not said" in card and "Whether it can be taken back: not said" in card


def test_a_page_with_no_record_at_all_still_draws_its_eight_sections(tmp_path):
    empty = {"notRecorded": True}
    plan = {"title": "Bare Page", "asOf": "2026-04-14", "shape": "status", "status": dict(
        {k: empty for k in ("where", "happened", "assumptions", "matters", "risks", "road", "short", "asks")},
        project="paddle")}
    assert not err_of(plan)
    drawing = draw(tmp_path, filled(plan))["drawn"]
    assert [words_of(n) for n in by_tag(drawing, "h2")] == HEADINGS
    assert len(by_class(drawing, "st-none")) == 8 and not by_tag(drawing, "button")
    plan["status"]["asks"] = {"items": [], "none": True}
    assert not err_of(plan)
    asks = section(draw(tmp_path, filled(plan))["drawn"], "The decisions that wait for you")
    assert words_of(asks).endswith("No decision waits for you.")


@pytest.mark.parametrize("key", ["where", "happened", "assumptions", "matters", "risks", "road", "asks", "short"])
def test_check_refuses_an_empty_section_that_does_not_say_so(key):
    plan = status()
    plan["status"][key] = {}
    if key == "road":
        del plan["timeline"]
    assert any("status.%s is empty and does not say so" % key in e for e in err_of(plan))


@pytest.mark.parametrize("path,value,word", [
    (("status", "project"), "a (b)", "status.project"),
    (("status", "since"), "last week", "status.since"),
    (("status", "risks", "notRecorded"), True, "says it is empty"),
    (("status", "risks", "stale"), {"asOf": "soon"}, "stale needs"),
    (("status", "happened", "facts"), [{"text": "x", "source": "y"}] * 8, "at most 7"),
    (("status", "assumptions", "items"), [{"take": "x"}] * 6, "at most 5"),
    (("status", "matters", "items"), [{}], "has no text"),
    (("status", "asks", "items", 0, "reach"), "world", "reach must be one of"),
    (("status", "asks", "items", 0, "undo"), "maybe", "undo must be one of"),
    (("status", "asks", "items", 0, "type"), "poll", "type must be one of"),
    (("status", "asks", "items", 0, "rev"), "1", "rev must be"),
    (("status", "asks", "items", 0, "id"), "CEO-01", "its id is CEO-<n>"),
    (("status", "asks", "items", 0, "id"), "CEO-2", "used twice"),
    (("status", "asks", "items", 8, "private"), "yes", "private is true or false"),
    (("status", "asks", "items", 0, "recommended"), {"letter": "C"}, "is no option"),
    (("status", "asks", "items", 0, "options"), [], "a decision has options"),
    (("status", "asks", "items", 3, "options", 1, "costs"), "", "the options in full"),
    (("live",), True, "not live"),
])
def test_check_refuses_a_wrong_value(path, value, word):
    plan = status()
    at = plan
    for step in path[:-1]:
        at = at[step]
    at[path[-1]] = value
    errors = err_of(plan)
    assert any(word in e for e in errors), errors


def test_the_reach_and_undo_words_of_the_page_and_the_check_are_the_same():
    text = TEMPLATE.read_text(encoding="utf-8")
    reach = re.search(r"var REACH = \[([\s\S]*?)\];\n", text).group(1)
    assert re.findall(r"\['(\w+)',", reach) == check.REACH
    assert re.findall(r"(\w+): '", re.search(r"var UNDO = \{(.*)\};", text).group(1)) == check.UNDO
    assert "a.reach === 'project' || a.reach === 'outside' || a.undo === 'no'" in text


def test_the_page_stores_nothing_sends_nothing_and_reads_no_text_as_html():
    text = TEMPLATE.read_text(encoding="utf-8")
    assert not re.search(r"localStorage|sessionStorage|indexedDB|document\.cookie|fetch\(|XMLHttpRequest|sendBeacon|"
                         r"WebSocket|innerHTML|insertAdjacentHTML|document\.write", text)


def test_print_opens_the_folds_and_closes_them_again(tmp_path):
    def opened(*actions):
        drawing = draw(tmp_path, filled(status()), list(actions))["drawn"]
        return {bool(n.get("open")) for n in by_tag(drawing, "details")}

    before = ["print", "beforeprint", None]
    assert opened(before) == {True}
    assert opened(before, ["print", "afterprint", None]) == {False}


# ---- git_hours.py ----

H = 3600


def test_runs_group_commits_closer_than_the_gap():
    runs = git_hours.run_hours([0, H, 2 * H, 10 * H, 10 * H + 600], gap_s=2 * H, lead_s=1800)
    assert [(a, b) for a, b, _ in runs] == [(0, 2 * H), (10 * H, 10 * H + 600)]
    assert runs[0][2] == pytest.approx(2.5) and runs[1][2] == pytest.approx(600 / 3600 + 0.5)


def test_a_single_commit_counts_its_lead_and_duplicates_are_one():
    runs = git_hours.run_hours([5, 5, 5], gap_s=H, lead_s=1800)
    assert len(runs) == 1 and runs[0][2] == pytest.approx(0.5)
    assert git_hours.run_hours([]) == []


def test_the_gap_edge_is_inclusive():
    assert len(git_hours.run_hours([0, 2 * H], gap_s=2 * H)) == 1
    assert len(git_hours.run_hours([0, 2 * H + 1], gap_s=2 * H)) == 2


def test_hours_by_day_counts_a_run_on_the_day_it_ends():
    day = 86400
    runs = git_hours.run_hours([0, H, day + 100], gap_s=2 * H, lead_s=0)
    assert git_hours.by_day(runs) == {"1970-01-01": pytest.approx(1.0), "1970-01-02": pytest.approx(0.0)}


def _git(repo, *args, env=None):
    git_hours.run_git(["-C", str(repo), *args], check=True, capture_output=True, env=env)


def test_git_hours_reads_a_real_history(tmp_path, capsys):
    import os
    repo = tmp_path / "r"
    repo.mkdir()
    _git(repo, "init", "-q")
    for i, ts in enumerate(("2026-03-02T09:00:00+0000", "2026-03-02T10:00:00+0000", "2026-03-02T18:00:00+0000")):
        env = dict(os.environ, GIT_AUTHOR_DATE=ts, GIT_COMMITTER_DATE=ts, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@e.x",
                   GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@e.x")
        _git(repo, "commit", "-q", "--allow-empty", "-m", "c%d" % i, env=env)
    assert git_hours.main([str(repo)]) == 0
    out = capsys.readouterr().out
    assert "2026-03-02" in out and "2 runs" in out and "total    2.0 h" in out  # (1h + 0.5) + 0.5
    assert git_hours.main([str(tmp_path / "nope")]) == 1
    assert git_hours.main([str(repo), "extra"]) == 2
    assert git_hours.main(["--gap-minutes"]) == 2
