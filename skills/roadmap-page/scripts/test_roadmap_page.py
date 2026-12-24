"""Tests of the roadmap-page scripts: fill.py, check.py, git_hours.py, the template and the three examples."""
import json
import re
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


def test_there_are_three_examples_one_per_shape():
    assert [p.name for p in EXAMPLES] == ["timeline-dates.json", "timeline-hours.json", "train.json"]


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
    '<body background="https://img.example.org/a.png">',
    "<body background=//img.example.org/a.png>",
    '<link rel="preload" as="image" imagesrcset="a.png 1x, //img.example.org/b.png 2x">',
    '<style>a{background:image-set("https://img.example.org/a.png" 1x)}</style>',
    """<style>a{background:-webkit-image-set(url(a.png) 1x, '//img.example.org/b.png' 2x)}</style>""",
    """<p style='background:image-set("a(1).png" type("image/png") 1x, "//img.example.org/b.png" 2x)'></p>""",
], ids=["script-unquoted", "srcset-list", "srcset-bare", "data-quoted", "data-unquoted", "poster", "action",
        "meta-refresh", "meta-refresh-reordered", "background", "background-unquoted", "imagesrcset", "image-set",
        "image-set-prefixed", "image-set-style-attribute"])
def test_check_catches_every_form_of_a_remote_reference(tag):
    bad = filled(example("train.json")).replace("</head>", tag + "</head>", 1)
    assert any("network" in e for e in check.check_page(bad, TODAY)[2]), tag


def test_local_references_and_a_plain_refresh_are_not_network_requests():
    page = filled(example("train.json")).replace(
        "</head>", '<img srcset="a.png 1x, b.png 2x"><meta http-equiv=refresh content="30"><form action="x"></form>'
                   '<object data-x="//e.org"></object>'
                   '<link imagesrcset="a.png 1x"><style>a{background:image-set("a.png" 1x, "b.png" 2x)} '
                   'b{content:"//not fetched"}</style></head>', 1)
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


# ---- a plan of the wrong shape gets a sentence that names the place ----

@pytest.mark.parametrize("name,path,value,sentence", [
    ("timeline-hours.json", ("title",), 5, "title must be text"),
    ("timeline-hours.json", ("today",), 5, "today must be a list"),
    ("timeline-hours.json", ("today", 1), "x", "today[1] must be an object"),
    ("timeline-hours.json", ("timeline",), "x", "timeline must be an object"),
    ("timeline-hours.json", ("timeline", "axis"), [1], "timeline.axis must be an object"),
    ("timeline-hours.json", ("timeline", "lanes"), 3, "timeline.lanes must be a list"),
    ("timeline-hours.json", ("timeline", "lanes", 1), "x", "timeline.lanes[1] must be an object"),
    ("timeline-hours.json", ("timeline", "lanes", 0, "rows"), {"a": 1}, "timeline.lanes[0].rows must be a list"),
    ("timeline-hours.json", ("timeline", "lanes", 0, "rows", 2), None, "timeline.lanes[0].rows[2] must be an object"),
    ("timeline-hours.json", ("timeline", "lanes", 0, "rows", 0, "id"), ["a"], "may use only letters"),
    ("timeline-hours.json", ("stops",), True, "stops must be a list"),
    ("timeline-hours.json", ("stops", 0), "x", "stops[0] must be an object"),
    ("timeline-hours.json", ("spend", "rows"), 7, "spend.rows must be a list"),
    ("timeline-hours.json", ("spend", "rows", 1), [], "spend.rows[1] must be an object"),
    ("train.json", ("train",), [1], "train must be an object"),
    ("train.json", ("train", "stations"), "x", "train.stations must be a list"),
    ("train.json", ("train", "stations", 0), 1, "train.stations[0] must be an object"),
    ("train.json", ("train", "stations", 1, "id"), {"a": 1}, "may use only letters"),
])
def test_a_plan_of_the_wrong_shape_gets_a_sentence_not_a_traceback(name, path, value, sentence):
    plan = example(name)
    at = plan
    for key in path[:-1]:
        at = at[key]
    at[path[-1]] = value
    assert any(sentence in e for e in err_of(plan)), err_of(plan)


# ---- the template ----

def test_the_spend_ceiling_is_not_drawn_as_a_step_of_the_owner():
    text = TEMPLATE.read_text(encoding="utf-8")
    spend_code = text[text.index("function renderSpend"):text.index("function renderStops")]
    assert "window" not in spend_code and "owner" not in spend_code and "'bar ceil'" in spend_code
    for rule in re.findall(r"\.(?:bar|sw)\.ceil\{[^}]*\}", text):
        assert "owner" not in rule and "dashed" not in rule
    assert ".bar.ceil{" in text and ".sw.ceil{" in text


def test_the_template_has_no_editing_mode():
    text = TEMPLATE.read_text(encoding="utf-8")
    for left in ("claude.use", "onSnapshot", "editbtn", "editor", "overrides", "D.live", "livebar"):
        assert left not in text, left


# ---- every field the page's script reads is held: a shape that breaks or empties the page gets a sentence ----

def changed(name, path, value):
    plan = example(name)
    at = plan
    for key in path[:-1]:
        at = at.setdefault(key, {}) if isinstance(at, dict) else at[key]
    at[path[-1]] = value
    return plan


HOURS, DATES, TRAIN = "timeline-hours.json", "timeline-dates.json", "train.json"
ROW = ("timeline", "lanes", 0, "rows", 0)


@pytest.mark.parametrize("name,path,value,sentence", [
    # titles are text
    (HOURS, ("today", 0, "title"), 5, "today[0].title must be text"),
    (HOURS, ("stops", 0, "title"), 5, "stops[0].title must be text"),
    (TRAIN, ("train", "stations", 0, "title"), 5, "train.stations[0].title must be text"),
    (HOURS, ("todayTitle",), 5, "todayTitle must be text"),
    (HOURS, ("stopsTitle",), ["x"], "stopsTitle must be text"),
    (HOURS, ("timeline", "title"), 5, "timeline.title must be text"),
    (TRAIN, ("train", "title"), {"a": 1}, "train.title must be text"),
    (HOURS, ("spend", "title"), 5, "spend.title must be text"),
    (HOURS, ("spend", "grantedTitle"), 5, "spend.grantedTitle must be text"),
    (HOURS, ("spend", "forecastTitle"), 5, "spend.forecastTitle must be text"),
    (HOURS, ("checklist", "title"), 5, "checklist.title must be text"),
    # other texts: no list, object or true
    (HOURS, ("lead",), {"a": 1}, "lead must be text"),
    (HOURS, ("note",), ["x"], "note must be text"),
    (HOURS, ("built",), True, "built must be text"),
    (TRAIN, ("youWord",), {}, "youWord must be text"),
    (HOURS, ("today", 0, "chip"), {"a": 1}, "today[0].chip must be text"),
    (HOURS, ("today", 0, "text"), ["x"], "today[0].text must be text"),
    (HOURS, ("timeline", "lanes", 0, "name"), {"a": 1}, "timeline.lanes[0].name must be text"),
    (HOURS, ROW + ("label",), ["x"], "rows[0].label must be text"),
    (HOURS, ROW + ("sub",), {"a": 1}, "rows[0].sub must be text"),
    (HOURS, ("timeline", "axis", "unitLabel"), ["x"], "timeline.axis.unitLabel must be text"),
    (HOURS, ("timeline", "axis", "nowLabel"), {"a": 1}, "timeline.axis.nowLabel must be text"),
    (HOURS, ("timeline", "legend"), 5, "timeline.legend must be an object"),
    (HOURS, ("timeline", "legend", "scoped"), ["x"], "timeline.legend.scoped must be text"),
    (TRAIN, ("train", "stations", 0, "code"), {"a": 1}, "train.stations[0].code must be text"),
    (TRAIN, ("train", "stations", 0, "when"), ["x"], "train.stations[0].when must be text"),
    (TRAIN, ("train", "stations", 0, "chip"), ["x"], "train.stations[0].chip must be text"),
    (TRAIN, ("train", "stations", 0, "lead"), ["x"], "train.stations[0].lead must be text"),
    (TRAIN, ("train", "stations", 0, "text"), ["x"], "train.stations[0].text must be text"),
    (TRAIN, ("train", "stations", 0, "you"), ["x"], "train.stations[0].you must be text"),
    (HOURS, ("spend", "unit"), ["x"], "spend.unit must be text"),
    (HOURS, ("spend", "note"), ["x"], "spend.note must be text"),
    (HOURS, ("spend", "rows", 0, "label"), ["x"], "spend.rows[0].label must be text"),
    (HOURS, ("stops", 0, "sub"), ["x"], "stops[0].sub must be text"),
    (HOURS, ("stops", 0, "see"), {"a": 1}, "stops[0].see must be text"),
    (HOURS, ("stops", 0, "needs"), ["x"], "stops[0].needs must be text"),
    (HOURS, ("checklist", "note"), ["x"], "checklist.note must be text"),
    # lists and objects
    (TRAIN, ("train", "stations", 0, "items"), "x", "train.stations[0].items must be a list"),
    (TRAIN, ("train", "stations", 0, "items"), 5, "train.stations[0].items must be a list"),
    (TRAIN, ("train", "stations", 0, "items"), [None], "train.stations[0].items[0] must be text"),
    (HOURS, ("checklist",), 5, "checklist must be an object"),
    (HOURS, ("checklist", "items"), 5, "checklist.items must be a list"),
    (HOURS, ("checklist", "items"), [{"a": 1}], "checklist.items[0] must be text"),
    (HOURS, ("notes",), 5, "notes must be a list"),
    (HOURS, ("notes",), [None], "notes[0] must be an object"),
    (HOURS, ("notes",), [{"bold": ["x"]}], "notes[0].bold must be text"),
    (HOURS, ("notes",), [{"text": {"a": 1}}], "notes[0].text must be text"),
    # words from a fixed set, and flags
    (HOURS, ("asOf",), [], "asOf must be a single value"),
    (HOURS, ("dateFormat",), [], "dateFormat must be a single value"),
    (HOURS, ("today", 0, "state"), [], "today[0].state must be a single value"),
    (HOURS, ROW + ("kind",), [], "rows[0].kind must be a single value"),
    (HOURS, ROW + ("milestone",), [], "rows[0].milestone must be a single value"),
    (HOURS, ROW + ("key",), {}, "rows[0].key must be a single value"),
    (HOURS, ("stops", 0, "mark"), [], "stops[0].mark must be a single value"),
    # numbers
    (HOURS, ("timeline", "axis", "max"), 10 ** 400, "axis.max must be a positive number"),
    (HOURS, ROW + ("length",), 10 ** 400, "needs start >= 0"),
    (HOURS, ("spend", "rows", 0, "amount"), 10 ** 400, "amount must be a number"),
    (HOURS, ("timeline", "axis", "tickEvery"), "x", "axis.tickEvery must be a positive number"),
    (HOURS, ("timeline", "axis", "tickEvery"), -5, "axis.tickEvery must be a positive number"),
    (HOURS, ("timeline", "axis", "tickEvery"), 1e-9, "axis.tickEvery gives more than 1000 ticks"),
    (HOURS, ("timeline", "axis", "now"), "soon", "axis.now must be a number"),
    (HOURS, ("timeline", "axis", "now"), [1], "axis.now must be a number"),
    (HOURS, ("timeline", "axis", "max"), float("inf"), "not valid JSON"),
    (HOURS, ("spend", "rows", 0, "spent"), float("nan"), "not valid JSON"),
])
def test_every_field_the_page_reads_is_held(name, path, value, sentence):
    errs = err_of(changed(name, path, value))
    assert any(sentence in e for e in errs), errs


@pytest.mark.parametrize("name,path,value", [
    (TRAIN, ("train", "stations", 0, "code"), 1.2),
    (TRAIN, ("train", "stations", 0, "when"), 2026),
    (TRAIN, ("train", "stations", 0, "items"), []),
    (TRAIN, ("train", "stations", 0, "items"), None),
    (HOURS, ("today", 0, "chip"), None),
    (HOURS, ("today", 0, "title"), "5"),
    (HOURS, ("stops", 0, "sub"), False),
    (HOURS, ("checklist",), None),
    (HOURS, ("checklist", "items"), [1, "two"]),
    (HOURS, ("notes",), []),
    (HOURS, ("todayTitle",), None),
    (HOURS, ("timeline", "legend"), None),
    (HOURS, ("timeline", "axis", "tickEvery"), "5"),
    (HOURS, ("timeline", "axis", "tickEvery"), 0),
    (HOURS, ("timeline", "axis", "now"), "0"),
    (DATES, ("timeline", "axis", "tickEvery"), "unused on a dates axis"),
])
def test_a_value_the_page_draws_stays_valid(name, path, value):
    assert err_of(changed(name, path, value)) == []


# ---- CSS that names a remote image in a way a pattern misses ----

@pytest.mark.parametrize("tag", [
    '<style>a{background:image-set(url(var(--a, "x.png")) 1x, "//img.example.org/b.png" 2x)}</style>',
    '<style>a{background:image-set(url("a.png") calc(1x * (2 - 1)), "//img.example.org/b.png" 2x)}</style>',
    '<style>a{background:image-set(/* ) */ "//img.example.org/b.png" 1x)}</style>',
    """<style>a{background:image-set(/* it's */ "//img.example.org/b.png" 1x)}</style>""",
    """<style>a{background:url(/* it's ) */ "//img.example.org/b.png")}</style>""",
    '<p style="background:image-set(&quot;//img.example.org/b.png&quot; 1x)"></p>',
    '<p style="background:url(&quot;https://img.example.org/b.png&quot;)"></p>',
    "<p style='background:url(&#39;//img.example.org/b.png&#39;)'></p>",
], ids=["two-levels-var", "two-levels-calc", "comment-paren", "comment-apostrophe", "url-comment",
        "style-image-set-quot", "style-url-quot", "style-url-apos"])
def test_check_reads_css_as_css(tag):
    bad = filled(example("train.json")).replace("</head>", tag + "</head>", 1)
    assert any("network" in e for e in check.check_page(bad, TODAY)[2]), tag


@pytest.mark.parametrize("tag", [
    '<style>a{background:image-set(/* "//not.example.org" */ "a.png" 1x)}</style>',
    '<style>a{background:url("a.png")} b{content:"//not fetched"}</style>',
    '<p style="background:url(&quot;a.png&quot;)" title="//x"></p>',
])
def test_local_css_is_not_a_network_request(tag):
    page = filled(example("train.json")).replace("</head>", tag + "</head>", 1)
    assert not any("network" in e for e in check.check_page(page, TODAY)[2]), tag
