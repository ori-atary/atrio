"""Every place the suite can skip a test is on the list below (brief atrio-20261223-5, lane Wait).

`tools/merge.py --on-github` runs here only the tests marked `needs_claude`. A test that skips itself on GitHub's runner
for any other reason runs nowhere, and the check stays green. So a new skip, or a changed condition, fails this test
until its author marks the test or adds the line here on purpose.

It reads what is written: `pytest.skip`, `skipif`, `xfail`, `importorskip`, unittest's skips, and those names imported
from either. A new test that reuses an existing skip by name (`@needs_git`, a module's `pytestmark`, a fixture) keeps a
condition that is already listed. A test that returns early without a skip is not seen.
"""
import ast
from collections import Counter
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SKIPS = {"skip", "skipif", "skipIf", "skipUnless", "skipTest", "SkipTest", "importorskip", "xfail"}
# where the first argument is the condition (for importorskip: what has to be there)
CONDITIONAL = {"skipif", "skipIf", "skipUnless", "xfail", "importorskip"}


def skips_in(source):
    """(function or "<module>", the skip's name, its condition with the `if`s and `except`s around it), each skip. The
    skip of one case, written in its `pytest.param`, carries the case's id: "<module>[id]"."""
    found = []

    def visit(node, function, around):
        name = node.func if isinstance(node, ast.Call) else node
        name = name.attr if isinstance(name, ast.Attribute) else name.id if (
            isinstance(name, ast.Name) and name.id == "SkipTest") else None
        if name in SKIPS:
            own = []
            if isinstance(node, ast.Call):
                first = node.args[:1] or [k.value for k in node.keywords if k.arg == "condition"]
                own = [ast.unparse(a) for a in first] if name in CONDITIONAL else []
            found.append((function, name, " and ".join(around + own)))
            for child in (node.args + node.keywords if isinstance(node, ast.Call) else []):
                visit(child, function, around)
            return
        if name == "param" and isinstance(node, ast.Call):
            function += "".join("[%s]" % k.value.value for k in node.keywords
                                if k.arg == "id" and isinstance(k.value, ast.Constant))
        if isinstance(node, ast.ImportFrom) and node.module in ("pytest", "unittest"):
            found.extend((function, "import " + a.name, "") for a in node.names if a.name in SKIPS)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            function = node.name
        if isinstance(node, ast.If):
            test = ast.unparse(node.test)
            visit(node.test, function, around)
            for body, condition in ((node.body, test), (node.orelse, "not (%s)" % test)):
                for child in body:
                    visit(child, function, around + [condition])
            return
        if isinstance(node, ast.ExceptHandler):
            around = around + ["except " + (ast.unparse(node.type) if node.type else "")]
        for child in ast.iter_child_nodes(node):
            visit(child, function, around)

    visit(ast.parse(source), "<module>", [])
    return found


def skips_of_the_suite():
    paths = [ROOT / "conftest.py"] + sorted(ROOT.glob("skills/**/*.py")) + sorted(ROOT.glob("tools/**/*.py"))
    return [(path.relative_to(ROOT).as_posix(),) + skip
            for path in paths for skip in skips_in(path.read_text(encoding="utf-8-sig"))]


KNOWN = [
    ('conftest.py', 'pytest_collection_modifyitems', 'skip', ''),
    ('skills/atrio/test_atrio_adopt.py', 'test_profile_renders_as_install_py_does', 'skip', "not (repo / 'install.py').is_file()"),
    ('skills/atrio/test_atrio_startload.py', '_repository', 'skip', "shutil.which('git') is None"),
    ('skills/atrio/test_atrio_startload.py', 'test_the_memory_folder_is_found_by_its_exact_name_only', 'skip', "os.path.isdir(world.home / '.claude' / 'projects' / sl.project_folder_name(str(world.project)))"),
    ('skills/atrio/test_atrio_startload.py', 'test_with_no_repository_a_file_under_the_root_is_proposed_but_not_claude_local_md', 'skip', 'sl._repository_at_or_above(str(world.project))'),
    ('skills/atrio/test_atrio_templates.py', 'test_architecture_template_has_this_repositorys_five_headings_word_for_word', 'skip', 'not ARCHITECTURE.exists()'),
    # the tests that hold the words before 2.10; T-18 takes them out with the old templates (ticket T-25)
    ('skills/atrio/test_atrio_templates.py', 'test_the_standard_still_lists_eleven_state_headings', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_state_file_is_born_with_section_8_headings_word_for_word', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_standard_orders_four_levels', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_backlog_has_the_four_levels_in_the_standards_order', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_profile_section_names_each_level_with_the_standards_meaning', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_ceos_page_has_rule_6_parts_as_headings_and_fits_its_cap', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_every_section_a_template_cites_exists_in_the_standard', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_brief_holds_the_short_parts_and_the_full_form_adds_five', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_lane_file_holds_the_challenge_the_five_tl_parts_and_the_report', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_a_merged_lanes_line_names_the_docs_the_merge_made_untrue', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_brief_holds_its_requires_its_ensures_and_its_reporting', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_lane_file_holds_one_contract_per_lane_and_the_reports_ensures', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_review_record_holds_the_contract_part', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_consult_form_holds_what_section_3_asks_of_an_answer', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_review_record_follows_the_reviewers_output_in_the_standard', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_standard_names_v2_8_and_keeps_to_its_character_set_and_words', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_charter_rule_cites_its_template_and_holds_its_marks_cap_and_headings', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_charter_rule_gives_it_one_writer_and_no_restating_and_no_guess_as_a_fact', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_charter_is_read_at_the_boot_cited_by_the_brief_and_has_its_handoff_row', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_standing_envelope_sits_in_section_10_beside_the_alarm_it_does_not_replace', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_section_8_names_no_percent_and_opens_with_the_persistence_principle', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_context_plan_holds_the_names_the_ceo_picked_bottom_up_with_a_kind_for_each_value', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_each_value_follows_its_kind_from_the_measures_the_standard_cites', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_lines_are_placed_down_from_the_setting_and_the_floor_is_a_sum_of_the_stated_values', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_past_the_short_step_line_and_after_handed_off_a_role_starts_no_step_longer_than_the_step_limit', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_cycle_has_its_six_states_and_the_two_commands_are_its_only_doors', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_gates_are_six_each_at_a_tool_and_each_fails_open', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_hand_over_ends_with_handed_off_and_the_boot_with_booted', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_each_party_keeps_its_own_clock_and_the_checkin_names_the_last_message_handled', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_drain_has_its_five_steps_with_the_three_refinements', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_context_plans_values_are_the_gauges', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_drain_names_what_the_state_template_asks_for_each_running_sub_agent', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_a_sub_agents_work_counts_only_from_what_it_pushed_and_a_compacted_verdict_does_not_count', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_drain_has_its_handoff_row_citing_section_8_and_5', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_helper_has_its_row_its_tier_and_its_limits_in_section_1', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_invariant_i9_is_held_by_the_definition_and_the_guard_and_i1_i2_name_the_spawn_lists', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_section_12_lists_the_three_helper_definitions_on_the_economical_tier', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_ctos_and_architects_talks_to_cells_and_the_vocabulary_name_the_helper', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_opening_gives_each_role_its_own_helper_and_not_the_team_lead', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_invariant_i4_states_what_the_guard_enforces_for_a_reviewer', 'skipif', 'WORDS_210'),
    ('skills/atrio/test_atrio_templates.py', 'test_the_gate_sentences_say_what_the_merged_gauge_does_and_no_more', 'skipif', 'WORDS_210'),
    # the tests that hold the words of 2.10: they start when the standard is 2.10
    ('skills/atrio/test_words_210.py', 'test_the_standard_names_2_10_and_keeps_to_its_character_set_and_words', 'skipif', 'not WORDS_210'),
    ('skills/atrio/test_words_210.py', 'test_every_section_a_page_names_is_in_the_standard', 'skipif', 'not WORDS_210'),
    ('skills/atrio/test_words_210.py', 'test_the_gauge_pages_lines_are_the_ones_the_gauge_places_at_this_repositorys_setting', 'skipif', 'not WORDS_210'),
    ('skills/atrio/test_words_210.py', 'test_each_amount_the_gauge_page_states_is_the_gauges', 'skipif', 'not WORDS_210'),
    ('skills/atrio/test_words_210.py', 'test_the_gauge_page_states_no_number_that_is_not_the_gauges', 'skipif', 'not WORDS_210'),
    ('skills/atrio/test_words_210.py', 'test_a_hand_over_page_asks_for_the_state_file_the_gauge_takes', 'skipif', 'not WORDS_210'),
    ('skills/atrio/test_words_210.py', 'test_the_team_leads_hand_over_page_waits_as_long_as_the_gauge', 'skipif', 'not WORDS_210'),
    ('skills/atrio/test_words_210.py', 'test_the_team_leads_page_ties_a_tasks_size_to_the_hand_over_line_and_the_worker', 'skipif', 'not WORDS_210'),
    ('skills/atrio/test_words_210.py', 'test_the_header_in_the_readers_page_is_the_one_the_merge_tool_reads', 'skipif', 'not WORDS_210'),
    ('skills/atrio/test_words_210.py', 'test_each_command_a_page_gives_is_one_its_program_takes', 'skipif', 'not WORDS_210'),
    ('skills/atrio/test_words_210.py', 'test_each_command_or_flag_a_page_names_alone_is_there', 'skipif', 'not WORDS_210'),
    ('skills/compaction-roleopt/test_manual_numbers.py', '<module>', 'skip', "not (ROOT / 'install.py').exists()"),
    ('skills/compaction-roleopt/test_manual_numbers.py', '<module>[alarm]', 'skipif', 'WORDS_210'),
    ('skills/compaction-roleopt/test_manual_numbers.py', '<module>[raise]', 'skipif', 'WORDS_210'),
    ('skills/compaction-roleopt/test_manual_numbers.py', '<module>[page-lines]', 'skipif', 'WORDS_210'),
    ('skills/compaction-roleopt/test_manual_numbers.py', '<module>[idle-minutes]', 'skipif', 'WORDS_210'),
    ('skills/compaction-roleopt/test_roleopt_differential.py', 'base_script', 'skip', 'r.returncode'),
    ('skills/compaction-roleopt/test_roleopt_gates_phase2.py', 'test_booted_on_a_state_file_held_open_exits_nonzero_and_logs_nothing', 'skipif', "sys.platform != 'win32'"),
    ('skills/compaction-roleopt/test_roleopt_gates_phase2.py', 'test_the_pre_compact_entry_maps_only_the_hold_to_exit_2', 'skip', 'not bash'),
    ('skills/compaction-roleopt/test_roleopt_hand_over.py', 'test_without_the_key_each_line_heading_and_check_in_is_the_old_gauges', 'skip', 'r.returncode'),
    ('skills/compaction-roleopt/test_roleopt_turn_end.py', 'test_without_the_key_every_answer_and_every_written_byte_is_the_old_gauges', 'skip', 'r.returncode'),
    ('skills/roadmap-page/scripts/test_roadmap_page.py', 'draw', 'skip', 'not node'),
    ('tools/rename/test_name_check.py', 'test_repository_name_check', 'skip', 'not lib.name_check_is_live(files, NM)'),
    ('tools/rename/test_real_files.py', 'test_sentence_survives', 'skip', 'path not in converted'),
    ('tools/signing/conftest.py', 'tmp_path', 'skip', 'folder is None'),
    ('tools/signing/test_signing_build.py', 'test_the_prompt_hook_command_runs_and_claims_the_seat', 'skipif', 'not _bash()'),
    ('tools/signing/test_signing_build.py', 'test_the_role_skills_booted_passes_after_the_hook_logged_reads_on_a_machine_with_a_profile', 'skipif', 'not _bash()'),
    ('tools/signing/test_signing_words.py', 'test_the_marks_read_what_the_real_gauge_writes', 'skipif', 'not _bash()'),
    ('tools/test_atrio_governing.py', '<module>', 'skipif', 'not PATCHED'),
    ('tools/test_atrio_governing.py', 'test_each_hook_command_runs_through_bash_with_the_variable_set_and_fails_closed_without_it', 'skipif', '_bash() is None'),
    ('tools/test_atrio_guard_helpers.py', 'test_a_lone_backslash_names_no_file_on_linux_or_macos', 'skipif', "os.name == 'nt'"),
    ('tools/test_atrio_guard_helpers.py', 'test_a_name_powershell_gives_is_not_read_as_a_git_bash_drive_path', 'skipif', "os.name != 'nt'"),
    ('tools/test_atrio_guard_helpers.py', 'test_removing_the_drive_root_is_refused_for_every_seat', 'skipif', "os.name != 'nt'"),
    ('tools/test_atrio_guard_helpers.py', 'test_removing_the_drive_root_through_git_bash_and_cmd_is_refused', 'skipif', "os.name != 'nt'"),
    ('tools/test_atrio_guard_worktree.py', 'test_a_long_path_is_looked_at_in_the_long_form', 'skipif', "os.name != 'nt'"),
    ('tools/test_atrio_guard_worktree.py', 'test_protected_names_hold_in_every_placing', 'skip', "held == 'place alone' and made in ('.claude', '.worktrees')"),
    ('tools/test_atrio_meeting.py', '<module>', 'skipif', 'not WINDOWS'),
    ('tools/test_atrio_meeting.py', 'shell', 'skip', ''),
    ('tools/test_atrio_meeting.py', 'test_a_file_link_in_the_papers', 'skip', 'except OSError'),
    ('tools/test_atrio_meeting.py', 'test_a_file_link_with_a_closed_name', 'skip', 'except OSError'),
    ('tools/test_atrio_meeting.py', 'test_a_short_name_of_a_link', 'skip', "not ctypes.windll.kernel32.GetShortPathNameW(str(way), held, 600) or '~' not in Path(held.value).name"),
    ('tools/test_atrio_meeting.py', 'test_short_names', 'skip', "not ctypes.windll.kernel32.GetShortPathNameW(str(world.notes), held, 600) or '~' not in Path(held.value).name"),
    ('tools/test_atrio_paths.py', 'TestWindowsForms', 'skipif', "os.name != 'nt'"),
    ('tools/test_atrio_paths.py', '_link', 'skip', "except (OSError, NotImplementedError) and os.name != 'nt'"),
    ('tools/test_atrio_paths.py', 'test_every_tracked_path_classes_as_a_plain_match', 'skip', 'top.returncode != 0 or os.path.realpath(top.stdout.strip()) != os.path.realpath(str(TOOLS.parent))'),
    ('tools/test_atrio_paths.py', 'test_git_bash_root_form_is_understood', 'skipif', "os.name != 'nt'"),
    ('tools/test_atrio_paths.py', 'test_windows_case', 'skipif', "os.name != 'nt'"),
    ('tools/test_atrio_paths.py', 'test_windows_dot_space_and_stream_names_raise', 'skipif', "os.name != 'nt'"),
    ('tools/test_git_env.py', '<module>', 'skipif', "shutil.which('git') is None"),
    ('tools/test_git_env.py', 'world', 'skip', "shutil.which('git') is None"),
    ('tools/test_install.py', 'test_uninstall_takes_a_name_in_another_case_once', 'skip', "not os.path.lexists(link_of(cfg, 'atrio'))"),
    ('tools/test_merge.py', 'test_a_crafted_name_never_merges', 'skip', 'proc.returncode != 0'),
]


@pytest.mark.real_checkout
def test_no_skip_is_new_to_this_list():
    found, known = Counter(skips_of_the_suite()), Counter(KNOWN)
    new, gone = sorted((found - known).elements()), sorted((known - found).elements())
    assert not new and not gone, (
        "The suite's skips are not the ones listed in tools/test_known_skips.py.\n"
        "New or changed: if the test would skip on GitHub's Windows runner and run on a maintainer's computer, take your "
        "skip out and mark the test `needs_claude` (a merge with --on-github then runs it there). Otherwise add the "
        "line to KNOWN.\nGone: take the line out of KNOWN.\n"
        + "".join("\n  new:  %r," % (s,) for s in new) + "".join("\n  gone: %r," % (s,) for s in gone))


def test_each_way_of_writing_a_skip_is_seen():
    source = (
        "from pytest import skip\n"
        "@pytest.mark.skip\ndef a():\n    pass\n"
        "@mark.skipif(CI, reason='r')\ndef b():\n    pass\n"
        "def c():\n    if CI:\n        pytest.skip('r')\n    else:\n        self.skipTest('r')\n"
        "def d():\n    try:\n        pytest.importorskip('m')\n    except OSError:\n        raise unittest.SkipTest\n"
        "x = pytest.param(1, marks=pytest.mark.xfail)\n"
        "y = pytest.param(1, id='one', marks=pytest.mark.skipif(CI, reason='r'))\n"
        "skip = 0\n")
    assert skips_in(source) == [
        ("<module>", "import skip", ""), ("a", "skip", ""), ("b", "skipif", "CI"), ("c", "skip", "CI"),
        ("c", "skipTest", "not (CI)"), ("d", "importorskip", "'m'"), ("d", "SkipTest", "except OSError"),
        ("<module>", "xfail", ""), ("<module>[one]", "skipif", "CI")]
