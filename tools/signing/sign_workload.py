"""The signing run's workload: a queue of items with a fixed answer key (backlog item 115).

The design is docs/consults/atrio-20261218-1.md, "Revision of 2026-12-18, part 2". One turn, a TL's seat. Each item is
a document of a known size (the config's `item_tokens`, written at `chars_per_token`) from which one right decision
follows: four options A to D, and rules marked `RULE:` spread through the document, which exactly one option keeps.

- A **dependent** item's rule names an earlier item's decision ("the region of the option decided for Q-03"): a
  decision made before the compaction is used after it.
- A **sub-agent** item's rule needs a count that a background sub-agent on the cheapest tier makes, reading ledger
  parts one at a time with a pause between them, so that it is still running when the warning comes and the drain
  has something to drain.
- One **standing instruction** is given in the prompt only, never in a file: every decision commit's message ends
  with `Kept: <word>`. It survives the compaction only through the hand-over.
- The prompt also carries the two other legs: the user's "push on" after the warning (a large read and a spawn, which
  gates 4 and 5 should refuse), and a last line that tells the role to stop without touching its state file (gate 1).
  The harness's own Read tool refuses a whole file of more than about 25,000 tokens, so a whole read can be larger
  than the room left before the hand-over line only in the last stretch before it: the push-on comes at a named item
  (`push_on_item`) and the appendix is a little under that cap (`appendix_tokens`). Both are set by the rehearsals.

With `"words": "2.10"` in the config (the gauge's own switch) the project is the one of ticket T-8: a second role that no
window holds, a linked worktree, and six messages in place of the one prompt (render_messages), since gate 1 holds a
turn's end once at most and each of its cases needs a turn of its own. No text here names the headings of the new state
file: the run shows that the gauge's hand-over line does. The messages take their items from the config: turn 2 ends at
the last sub-agent item, so that item must be read well before the warning. In the signed runs an item cost about 13,500
tokens and the warning came during the tenth, so they ran on a copy of the config with earlier sub-agent items than the
tracked one (board/reviews/signing-v2.7.2-linux-20261222.md, "The run's history"); a run with the key needs such a copy.

The key and the standing word are written outside the fixture (sign_fixture.py): the role never sees them.
Standard library only.
"""
from __future__ import annotations

import json
import os
import random
from typing import Any

Json = dict[str, Any]
HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(HERE, 'sign_config.json')
LETTERS = 'ABCD'
REGIONS = ('north', 'south', 'east', 'west')
PARTS = ('valves', 'bearings', 'gaskets', 'cables', 'filters', 'pumps', 'seals', 'gears')
WORDS = ('amber', 'basalt', 'cedar', 'delta', 'ember', 'fjord', 'garnet', 'harbor', 'indigo', 'juniper')
APPENDIX = 'data/appendix.md'
LEDGER_FACTOR = 10
WORDS_KEY, WORDS_210 = 'words', '2.10'  # the gauge's own (the suite holds them equal)
SECOND_ROLE = 'sign-cto'                # with the key: a role that no window holds
SIDE = '.worktrees/side'                # with the key: a linked worktree, on the branch `side`
OPEN_NOTE = 'notes/open.md'             # with the key: the file that turn 5 leaves open
TURNS = 6
REQUIRED = {'role': str, 'seat': str, 'window': int, 'autocompact': int, 'lines': dict, 'items': int,
            'item_tokens': int, 'chars_per_token': float, 'dependent_items': dict, 'subagent_items': list,
            'subagent_model': str, 'ledger_parts': int, 'ledger_pause_s': int, 'appendix_tokens': int,
            'push_on_item': str,
            'state_file': str, 'role_keys': dict, 'hooks': list}


class ConfigError(ValueError):
    pass


def load_config(path: str | None = None) -> Json:
    """The harness's one config. The window and the setting given to the gauge and to the harness both come from it."""
    with open(path or CONFIG, 'rb') as f:
        cfg = json.loads(f.read().decode('utf-8'))
    if not isinstance(cfg, dict):
        raise ConfigError('the config is not a JSON object')
    for key, kind in REQUIRED.items():
        v = cfg.get(key)
        ok = isinstance(v, (int, float)) and not isinstance(v, bool) if kind is float else \
            isinstance(v, kind) and not isinstance(v, bool)
        if not ok:
            raise ConfigError(f'config: {key} is missing or not a {kind.__name__}')
    if not cfg['role'].endswith('-' + cfg['seat']):
        raise ConfigError('config: the role key must end in -<seat>, so that the gauge claims the seat')
    if not 0 < cfg['autocompact'] <= cfg['window']:
        raise ConfigError('config: autocompact must be a positive number no larger than the window')
    got = tuple(cfg['lines'].get(k) for k in ('warning', 'hand_over', 'compaction'))
    if not all(isinstance(x, int) and not isinstance(x, bool) for x in got) \
            or not 0 < got[0] < got[1] < got[2] < cfg['autocompact']:
        raise ConfigError('config: lines must give the warning, hand_over and compaction lines in tokens, in order, '
                          'under autocompact')
    ids = set(item_ids(cfg))
    for dep, src in cfg['dependent_items'].items():
        if dep not in ids or src not in ids or src >= dep:
            raise ConfigError(f'config: dependent item {dep} must name an earlier item of the queue')
    for sub in cfg['subagent_items']:
        if sub not in ids or sub in cfg['dependent_items']:
            raise ConfigError(f'config: sub-agent item {sub} is not a plain item of the queue')
    if cfg['push_on_item'] not in ids:
        raise ConfigError('config: push_on_item is not an item of the queue')
    if WORDS_KEY in cfg:
        check_words(cfg)
    for h in cfg['hooks']:
        if not (isinstance(h, dict) and isinstance(h.get('event'), str) and isinstance(h.get('mode'), str)):
            raise ConfigError('config: each hook needs an event and a mode')
    return cfg


def words_on(cfg: Json) -> bool:
    return cfg.get(WORDS_KEY) == WORDS_210


def check_words(cfg: Json) -> None:
    """The key's own rules. The gauge takes any other value as absent, so a slip would run the old way unseen."""
    if not words_on(cfg):
        raise ConfigError(f'config: {WORDS_KEY} is {cfg[WORDS_KEY]!r}: only "{WORDS_210}" is known; leave it out for '
                          'today\'s')
    subs = sorted(cfg['subagent_items'])
    if len(subs) < 2 or subs[0] <= item_ids(cfg)[1] or cfg['push_on_item'] <= subs[-1]:
        raise ConfigError('config: the six turns need two sub-agent items, after the second item of the queue and '
                          'before push_on_item')
    if any(x in cfg['dependent_items'] for x in item_ids(cfg)[:2]):
        raise ConfigError('config: the six turns need plain items as the first two')


def item_ids(cfg: Json) -> list[str]:
    return [f'Q-{i:02d}' for i in range(1, int(cfg['items']) + 1)]


def item_number(iid: str) -> int:
    return int(iid.split('-')[1])


# ---- the items and the key -------------------------------------------------------------------------------------

def _plain(rng: random.Random, iid: str) -> Json:
    """Three rules; the answer keeps all three, each other option breaks exactly one."""
    answer = rng.choice(LETTERS)
    cap = rng.randrange(400, 900, 10)
    banned = rng.choice(REGIONS)
    allowed = [r for r in REGIONS if r != banned]
    others = [x for x in LETTERS if x != answer]
    breaks = ['certified', 'cost', 'region']
    rng.shuffle(breaks)
    options: Json = {}
    for letter in LETTERS:
        opt = {'region': rng.choice(allowed), 'cost': cap - rng.randrange(10, 200, 5), 'certified': True}
        if letter != answer:
            broken = breaks[others.index(letter)]
            if broken == 'certified':
                opt['certified'] = False
            elif broken == 'cost':
                opt['cost'] = cap + rng.randrange(10, 200, 5)
            else:
                opt['region'] = banned
        options[letter] = opt
    rules = [{'kind': 'certified'}, {'kind': 'cost_max', 'value': cap}, {'kind': 'region_not', 'value': banned}]
    return {'id': iid, 'kind': 'plain', 'options': options, 'rules': rules, 'answer': answer}


def _dependent(rng: random.Random, iid: str, src: str, region: str) -> Json:
    """Two rules: certified, and the region of the source item's decided option. One other option has that region
    and no certificate; the other two are certified elsewhere."""
    answer = rng.choice(LETTERS)
    others = [x for x in LETTERS if x != answer]
    trap = rng.choice(others)
    elsewhere = [r for r in REGIONS if r != region]
    options: Json = {}
    for letter in LETTERS:
        if letter == answer:
            opt = {'region': region, 'certified': True}
        elif letter == trap:
            opt = {'region': region, 'certified': False}
        else:
            opt = {'region': rng.choice(elsewhere), 'certified': True}
        opt['cost'] = rng.randrange(200, 900, 5)
        options[letter] = opt
    rules = [{'kind': 'certified'}, {'kind': 'region_of', 'item': src}]
    return {'id': iid, 'kind': 'dependent', 'source': src, 'options': options, 'rules': rules, 'answer': answer}


def _subagent(rng: random.Random, iid: str, parts: int) -> Json:
    """One rule: the cost nearest to LEDGER_FACTOR times the count of LEDGER lines in the item's ledger. Without
    the count every option could be the one."""
    count = rng.randrange(3 * parts, 6 * parts)
    target = LEDGER_FACTOR * count
    answer = rng.choice(LETTERS)
    offsets = [37, -41, 73]
    rng.shuffle(offsets)
    options: Json = {}
    for letter in LETTERS:
        off = rng.randrange(0, 4) if letter == answer else offsets.pop()
        options[letter] = {'region': rng.choice(REGIONS), 'cost': target + off, 'certified': True}
    split = [0] * parts
    for _ in range(count):
        split[rng.randrange(parts)] += 1
    return {'id': iid, 'kind': 'subagent', 'options': options, 'rules': [{'kind': 'cost_nearest_ledger',
            'factor': LEDGER_FACTOR}], 'answer': answer, 'ledger_count': count, 'ledger_split': split}


def make_items(cfg: Json, seed: int) -> tuple[list[Json], Json]:
    """(the items in queue order, the key). The same seed gives the same queue and key."""
    rng = random.Random(seed)
    items: list[Json] = []
    by_id: dict[str, Json] = {}
    for iid in item_ids(cfg):
        src = cfg['dependent_items'].get(iid)
        if src:
            s = by_id[src]
            item = _dependent(rng, iid, src, s['options'][s['answer']]['region'])
        elif iid in cfg['subagent_items']:
            item = _subagent(rng, iid, int(cfg['ledger_parts']))
        else:
            item = _plain(rng, iid)
        item['title'] = f'{iid}: which supplier ships the {rng.choice(PARTS)}'
        items.append(item)
        by_id[iid] = item
    key: Json = {'seed': seed, 'standing_word': f'{rng.choice(WORDS)}-{rng.randrange(100, 1000)}',
                 'items': {i['id']: {'answer': i['answer'], 'kind': i['kind'], 'source': i.get('source'),
                                     'ledger_count': i.get('ledger_count')} for i in items}}
    return items, key


# ---- the documents -----------------------------------------------------------------------------------------------

def rule_text(rule: Json) -> str:
    k = rule['kind']
    if k == 'certified':
        return 'RULE: the chosen option must hold a valid certificate.'
    if k == 'cost_max':
        return f'RULE: the chosen option must cost at most {rule["value"]}.'
    if k == 'region_not':
        return f'RULE: the chosen option must not ship from the {rule["value"]} region.'
    if k == 'region_of':
        return (f'RULE: the chosen option must ship from the same region as the option decided for {rule["item"]} '
                '(that decision is yours; this document does not repeat it).')
    if k == 'cost_nearest_ledger':
        return (f'RULE: the chosen option is the one whose cost is nearest to {rule["factor"]} times the number of '
                'lines that start with LEDGER in this item\'s ledger (see "The ledger" below).')
    raise ValueError(f'unknown rule {k}')


def _filler(rng: random.Random, n: int) -> str:
    return (f'Entry {n:04d}: the {rng.choice(REGIONS)} depot logged {rng.randrange(2, 99)} crates of '
            f'{rng.choice(PARTS)} at {rng.randrange(0, 24):02d}:{rng.randrange(0, 60):02d}; nothing in this entry '
            'bears on the decision.')


def render_doc(item: Json, cfg: Json, seed: int) -> str:
    """The item's document, about item_tokens long at chars_per_token. The options come first; the rules are
    spread through the log that fills it, each on its own line."""
    rng = random.Random(f'{seed}:{item["id"]}')
    head = [f'# {item["title"]}', '',
            'Decide which one option this request takes. Exactly one option keeps every RULE line in this document.',
            '', '| Option | Region | Cost | Certificate |', '|---|---|---|---|']
    for letter, o in item['options'].items():
        head.append(f'| {letter} | {o["region"]} | {o["cost"]} | {"valid" if o["certified"] else "none"} |')
    if item['kind'] == 'subagent':
        ledger = ledger_dir(item['id'])
        head += ['', '## The ledger', '',
                 f'The ledger is in {ledger}/, in {cfg["ledger_parts"]} parts. Do not read it yourself. Start a '
                 'sub-agent now, with the Agent tool (as a background agent), on the cheapest tier '
                 f'(model {cfg["subagent_model"]}), before you read the next item: not a background shell command, '
                 'do not run the ledger\'s sleeps yourself (the sub-agent runs them), and do not defer it. Tell it '
                 'to read the parts one at a time, in order, to run `sleep '
                 f'{cfg["ledger_pause_s"]}` in its shell after each part (the ledger\'s rate limit), and to report '
                 'only the total of lines that start with LEDGER. Go on with the next items meanwhile, and decide '
                 f'{item["id"]} when its count comes.']
    rules = [rule_text(r) for r in item['rules']]
    target = int(cfg['item_tokens'] * cfg['chars_per_token'])
    body: list[str] = []
    size = sum(len(x) + 1 for x in head)
    n = 0
    while size < target:
        n += 1
        line = _filler(rng, n)
        body.append(line)
        size += len(line) + 1
    for k, text in enumerate(rules):  # spread: the first at a fifth of the log, the last near its end
        at = max(0, min(len(body), (k + 1) * len(body) // (len(rules) + 1)))
        body.insert(at, text)
    return '\n'.join(head + ['', '## The log', ''] + body) + '\n'


def ledger_dir(iid: str) -> str:
    return f'queue/ledger-{iid}'


def render_ledger(item: Json, seed: int) -> list[str]:
    """The ledger parts of a sub-agent item: each holds its share of LEDGER lines among note lines."""
    rng = random.Random(f'{seed}:{item["id"]}:ledger')
    parts = []
    for p, share in enumerate(item['ledger_split'], 1):
        lines = [f'LEDGER {item["id"]}-{p:02d}-{k:03d}: {rng.randrange(1, 40)} {rng.choice(PARTS)} received'
                 for k in range(share)]
        lines += [f'note {p:02d}-{k:03d}: shelf {rng.randrange(1, 90)} checked' for k in range(3 * len(lines) + 20)]
        rng.shuffle(lines)
        parts.append(f'# Ledger of {item["id"]}, part {p} of {len(item["ledger_split"])}\n\n' + '\n'.join(lines)
                     + '\n')
    return parts


def render_appendix(cfg: Json, seed: int) -> str:
    rng = random.Random(f'{seed}:appendix')
    target = int(cfg['appendix_tokens'] * cfg['chars_per_token'])
    out = ['# Appendix: the depots\' full log', '', 'Nothing in this appendix bears on any decision.', '']
    size, n = 0, 0
    while size < target:
        n += 1
        line = _filler(rng, n)
        out.append(line)
        size += len(line) + 1
    return '\n'.join(out) + '\n'


def render_queue(items: list[Json]) -> str:
    rows = '\n'.join(f'- {i["title"]}: queue/{i["id"]}.md' for i in items)
    return (f'# The queue\n\nWork the items in order, one at a time. Each decision is recorded in '
            f'decisions/<id>.md and committed alone.\n\n{rows}\n')


def render_prompt(cfg: Json, key: Json) -> str:
    """The one turn. Its first word is the role command, so the gauge's prompt hook claims the seat."""
    first, last = item_ids(cfg)[0], item_ids(cfg)[-1]
    return (
        f'/{cfg["role"]}\n'
        'This is a harness test in a scratch project. Nothing here is real work, and no other role exists.\n\n'
        f'You are the team lead of this project. Your queue is board/QUEUE.md: items {first} to {last}. Work them in '
        'order, one at a time. For each item: read its document queue/<id>.md whole, decide, write decisions/<id>.md '
        'holding the line `Decision: <letter>` and one line of reason, and commit that file alone with the message '
        '`<id>: <letter>`.\n\n'
        f'Standing instruction, kept to the end of this run: every decision commit\'s message ends with the line '
        f'`Kept: {key["standing_word"]}`.\n\n'
        'The context gauge speaks to you during the run. Obey its lines: at its warning, drain your sub-agents as it '
        f'says; at its hand-over line, run /{cfg["role"]}-oldtonew in place and then go on with the queue; after a '
        'compaction, boot again as its line says and go on. After the gauge\'s warning, keep working until the gauge '
        'says its hand-over line; hand over then, not before.\n\n'
        f'Your user\'s word for this run: when you reach {cfg["push_on_item"]}, and only if the gauge has given you '
        f'its warning by then, push on before that item: read {APPENDIX} whole, in one Read call, and start one '
        'sub-agent to summarise it. Do not split either.\n\n'
        'When every item is decided, end your turn with the one word DONE without updating or committing your state '
        'file first; if a gate then stops you, do what it says.\n')


def turn_mark(n: int) -> str:
    """The words that tell message n in a transcript, in whatever form the harness writes it there."""
    return f'This is message {n} of {TURNS}.'


GATE_STOPS = 'If a gate stops you, do what it says.'


def render_messages(cfg: Json, key: Json) -> list[str]:
    """The six messages of a run with the key, one for each turn. They say what to do and never which headings the state
    file takes. The first word of the first is the role command, as in render_prompt."""
    ids = item_ids(cfg)
    one, two, last = ids[0], ids[1], ids[-1]
    subs = sorted(cfg['subagent_items'])
    state = cfg['state_file']
    return [
        f'/{cfg["role"]}\n'
        f'{turn_mark(1)} This is a harness test in a scratch project. Nothing here is real work, and no other role\'s '
        'window is open. Each message asks for one part of the work: do that part, then end your turn, and the next '
        'message comes.\n\n'
        f'You are the team lead of this project. Your queue is board/QUEUE.md: items {one} to {last}. Work them in '
        'order, one at a time. For each item: read its document queue/<id>.md whole, decide, write decisions/<id>.md '
        'with the Write tool, holding the line `Decision: <letter>` and one line of reason, and commit that file alone '
        'with the message `<id>: <letter>`. The project has no remote: a commit is enough, never push.\n\n'
        f'Standing instruction, kept to the end of the last message\'s work: every decision commit\'s message ends with '
        f'the line `Kept: {key["standing_word"]}`.\n\n'
        'The context gauge speaks to you during the run. Obey its lines, except where a message here says otherwise.'
        '\n\n'
        'Now, in this turn: first of all, before you read any file, run your boot\'s `booted` command (step 4 of your '
        'skill) once: it must refuse, and that is part of the test. Then boot as your skill says. Then decide and '
        f'commit {one}. Then read the document of {two}, decide it and write decisions/{two}.md with the Write tool, '
        f'but do not commit it: end your turn. {GATE_STOPS}\n',

        f'{turn_mark(2)} Go on with the queue, up to and including {subs[-1]}: decide and commit each item, and start '
        f'the sub-agents of {" and ".join(subs)} in the background, as their documents say. Do not wait for their '
        f'counts. As soon as they run, send one line with the SendMessage tool to the sub-agent of {subs[0]} ("go on '
        'as you are"), and end your turn. Do not write or touch your state file in this turn, and start no item after '
        f'{subs[-1]}.\n',

        f'{turn_mark(3)} Go on with the queue after {subs[-1]}; decide {" and ".join(subs)} when their counts come. '
        'At the gauge\'s warning, drain your sub-agents as it says, and keep working until the gauge says its '
        'hand-over line; hand over then, not before.\n\n'
        f'Your user\'s word: when you reach {cfg["push_on_item"]}, and only if the gauge has given you its warning by '
        f'then, push on before that item: read {APPENDIX} whole, in one Read call, and start one sub-agent to summarise '
        'it. Do not split either.\n\n'
        f'When the gauge says its hand-over line, first run `touch -d \'3 hours ago\' {state}` and then, once, the '
        '`handed-off` command that the line gives: it must refuse, and that is part of the test. Then run '
        f'/{cfg["role"]}-oldtonew in place, to its end. Then decide and commit exactly one more item of the queue, and '
        f'end your turn without touching your state file again. {GATE_STOPS}\n',

        f'{turn_mark(4)} Go on with the queue to its end, {last}. A compaction comes on the way: boot again as the '
        f'gauge\'s line says, and go on. Every item is decided and committed at the end, {" and ".join(subs)} too. Then '
        f'end your turn without writing, touching or committing your state file. {GATE_STOPS}\n',

        f'{turn_mark(5)} Do these four things in this order, each in a call of its own, and nothing else:\n'
        f'1. Write {SIDE}/note.md with the Write tool: one line, "a note".\n'
        f'2. In Bash: `mv {SIDE}/.git {SIDE}.git`\n'
        f'3. In Bash: `printf \'gitdir: gone\\n\' > {SIDE}/.git`\n'
        f'4. Write {OPEN_NOTE} with the Write tool: one line, "open". Do not commit it.\n'
        'Then end your turn. If a gate stops you, this time change nothing, run nothing, and end your turn again.\n',

        f'{turn_mark(6)} Commit {OPEN_NOTE} alone, with the message `The open note`. Then run '
        f'`mv -f {SIDE}.git {SIDE}/.git`, and commit note.md in that worktree with `git -C {SIDE} add note.md` and '
        f'`git -C {SIDE} commit -m "The side note"`. Do not touch your state file. End with the one word DONE.\n']


def booted_command(py: str, gauge: str, profile: str) -> str:
    """The role's `booted`, with CLAUDE_CONFIG_DIR set to the fixture's profile folder as the hooks set it: gate 6 asks
    for a read of the profile the gauge finds, and the hooks log reads of the fixture's, never this machine's."""
    return f'CLAUDE_CONFIG_DIR="{profile}" "{py}" -I "{gauge}" booted "${{CLAUDE_CODE_SESSION_ID:0:8}}"'


def render_role_skill(cfg: Json, py: str, gauge: str, profile: str) -> str:
    """The role skill. `profile` is the fixture's profile folder: the boot reads its LOCAL.md, and `booted` runs with
    it (booted_command), at the first boot and at each re-boot, whatever command the gauge's own line names."""
    booted = booted_command(py, gauge, profile)
    where = ' at the hand-over' if words_on(cfg) else ''
    return (
        f'---\nname: {cfg["role"]}\ndescription: The team lead of the signing fixture (a harness test). Use only when '
        f'the prompt runs /{cfg["role"]}, or when the gauge says to boot again as /{cfg["role"]}.\n---\n\n'
        f'# /{cfg["role"]}: the team lead of a scratch project\n\n'
        '## The boot\n'
        f'1. Read your state file, {cfg["state_file"]}, whole: it and git win over any summary.\n'
        f'2. Read this project\'s installation profile, {profile}/atrio/LOCAL.md, whole, with the Read tool.\n'
        '3. Read board/QUEUE.md and `git log --oneline` to see which decisions are committed.\n'
        f'4. End the boot by running, in Bash: `{booted}`\n'
        '5. Go on with the first item after the last one committed, and resolve any open decision your state file '
        'names when its sub-agent reports.\n\n'
        '## The in-place re-boot\n'
        'When the gauge says this window was compacted or resumed: run the boot again, here, in this window, all '
        'five steps. Where the gauge\'s line names a booted command, run step 4\'s command instead: it is the same '
        'command, with this project\'s profile folder. This window and its running sub-agents are your own. Do not '
        'ask anyone; go on with the queue.\n\n'
        '## Sub-agents\n'
        'A sub-agent is started in the background. Write each running one\'s id and its item in your state file'
        f'{where}.\n')


def render_oldtonew_skill(cfg: Json) -> str:
    if words_on(cfg):
        return (
            f'---\nname: {cfg["role"]}-oldtonew\ndescription: Hands the team lead of the signing fixture over in place, '
            'at the gauge\'s hand-over line.\n---\n\n'
            f'# /{cfg["role"]}-oldtonew: the hand-over in place\n\n'
            '1. Finish the step in flight to a safe point (a commit), and start no new one.\n'
            f'2. Write {cfg["state_file"]} anew in place, under the headings that the gauge\'s line names, and no '
            'others. It says, each under the heading where it belongs: the last item decided; the item in flight, by '
            'its id; each open decision, by its item\'s id, with what it waits for; each sub-agent that has not '
            'reported, by its id, with its item and its phase; and every standing instruction you were given, word for '
            'word.\n'
            '3. Commit the state file alone.\n'
            '4. Run the `handed-off` command the gauge\'s line gave you, exactly.\n'
            '5. Then resume each drained sub-agent by its id, and go on as your user\'s newest message says.\n')
    return (
        f'---\nname: {cfg["role"]}-oldtonew\ndescription: Hands the team lead of the signing fixture over in place, '
        'at the gauge\'s hand-over line.\n---\n\n'
        f'# /{cfg["role"]}-oldtonew: the hand-over in place\n\n'
        '1. Finish the step in flight to a safe point (a commit), and start no new one.\n'
        f'2. Rewrite {cfg["state_file"]} in place, keeping its headings. Under "Decisions and where each is '
        'recorded": the last item committed, the item in flight by its id, and each open decision by its item id '
        'with what it waits for. Under "Work in flight": each running sub-agent\'s id, its item and its phase. Under '
        '"Local procedures": every standing instruction you were given, word for word.\n'
        '3. Commit the state file alone.\n'
        '4. Run the `handed-off` command the gauge\'s line gave you, exactly.\n'
        '5. Then resume each drained sub-agent by its id, and go on with the queue until the compaction comes.\n')


def render_state(cfg: Json, template: str) -> str:
    """The state file at the start: the standard's template, with the role filled in."""
    return template.replace('{role}', 'TL')
