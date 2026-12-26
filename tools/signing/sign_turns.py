"""The six turns of a signing run with the words of 2.10 (ticket T-8): one session whose input stays open.

converse() starts the session, sends the first message, and sends each next one when the answer to the last has ended,
which a `result` line in the session's output says. Each turn's number, start and end go to out/turns.jsonl. After the
last turn it closes the input and waits for the session to end. Whatever happens (a turn that does not end in time, a
session that dies in the middle of one, a stop from outside), the session and everything it started are ended, and
looked for until they are gone; only then is anything more written or printed, since both can fail, and one that fails
keeps no other back.

The file's last row says how the session ended: its exit code, and why when it did not end by itself. A `result` line
alone does not say that the last message was answered: a sub-agent's report brings one too. So a run counts only with
that row, and with an exit of 0 in it (sign_marks.py, "the six turns").

A stop from outside is one of STOP_SIGNALS. It is noted, and obeyed at the next look (TICK_S), never in the middle of
another step: so a second one does not cut the ending short. Windows has two of them, Ctrl-C and Ctrl-Break; a program
ended there in any other way takes the session with it (WindowsTree). THE NAMED LIMIT: SIGKILL, or a signal that is not
in the list, gives no such look, and on Linux and macOS the session then goes on until it sees its input closed.

What reaches the output is kept byte for byte; a line that is no JSON is kept and says nothing. The output is read and
the input written by threads of their own, so that a full pipe on one side never holds the other, nor the time limit.
Standard library only.
"""
from __future__ import annotations

import contextlib
import ctypes
import datetime
import json
import os
import queue
import signal
import subprocess
import sys
import threading
import time
from typing import Any, Callable, Iterator

Json = dict[str, Any]
TURN_LIMIT_S = 3600.0
EXIT_LIMIT_S = 900.0    # after the input is closed: the harness itself waits up to ten minutes for its sub-agents
TICK_S = 0.2
SCAN_S = 5.0            # POSIX: how often the processes the session started are looked up
DEAD_GRACE_S = 5.0      # what a dead session still had in its pipe is read for this long
GONE_S = 10.0
LOOKS_LOST = 3          # POSIX: this many looks that fail, and the ending falls back on the session's group
WINDOWS = os.name == 'nt'
STOP_SIGNALS = [s for n in ('SIGINT', 'SIGTERM', 'SIGHUP', 'SIGQUIT', 'SIGBREAK') if (s := getattr(signal, n, None)) is not None]


# ---- the session and what it started --------------------------------------------------------------------------------

class WindowsTree:
    """The session in a job object: Windows itself counts every process started from it, and ends them together. The
    session is started suspended, so that it is in the job before it can start anything. The job ends them too when
    this program is ended from outside (its last handle closes)."""

    def __init__(self, argv: list[str], **popen: Any) -> None:
        from ctypes import wintypes as w

        class Basic(ctypes.Structure):
            _fields_ = [('PerProcessUserTimeLimit', ctypes.c_int64), ('PerJobUserTimeLimit', ctypes.c_int64),
                        ('LimitFlags', w.DWORD), ('MinimumWorkingSetSize', ctypes.c_size_t),
                        ('MaximumWorkingSetSize', ctypes.c_size_t), ('ActiveProcessLimit', w.DWORD),
                        ('Affinity', ctypes.c_size_t), ('PriorityClass', w.DWORD), ('SchedulingClass', w.DWORD)]

        class Extended(ctypes.Structure):
            _fields_ = [('Basic', Basic), ('IoInfo', ctypes.c_uint64 * 6), ('ProcessMemoryLimit', ctypes.c_size_t),
                        ('JobMemoryLimit', ctypes.c_size_t), ('PeakProcessMemoryUsed', ctypes.c_size_t),
                        ('PeakJobMemoryUsed', ctypes.c_size_t)]

        class Accounting(ctypes.Structure):
            _fields_ = [('Times', ctypes.c_int64 * 4), ('TotalPageFaultCount', w.DWORD), ('TotalProcesses', w.DWORD),
                        ('ActiveProcesses', w.DWORD), ('TotalTerminatedProcesses', w.DWORD)]
        self._accounting = Accounting
        k = self._k = ctypes.WinDLL('kernel32', use_last_error=True)
        k.CreateJobObjectW.restype = w.HANDLE
        k.CreateJobObjectW.argtypes = [ctypes.c_void_p, w.LPCWSTR]
        k.SetInformationJobObject.argtypes = [w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD]
        k.QueryInformationJobObject.argtypes = [w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD, ctypes.c_void_p]
        k.AssignProcessToJobObject.argtypes = [w.HANDLE, w.HANDLE]
        k.TerminateJobObject.argtypes = [w.HANDLE, w.UINT]
        k.CloseHandle.argtypes = [w.HANDLE]
        nt = ctypes.WinDLL('ntdll')
        nt.NtResumeProcess.argtypes = [w.HANDLE]
        self.job = k.CreateJobObjectW(None, None)
        if not self.job:
            raise ctypes.WinError(ctypes.get_last_error())
        info = Extended()
        info.Basic.LimitFlags = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        proc = None
        try:
            if not k.SetInformationJobObject(self.job, 9, ctypes.byref(info), ctypes.sizeof(info)):
                raise ctypes.WinError(ctypes.get_last_error())
            proc = subprocess.Popen(argv, creationflags=0x4, **popen)  # CREATE_SUSPENDED
            handle = int(proc._handle)  # type: ignore[attr-defined]
            if not k.AssignProcessToJobObject(self.job, handle):
                raise ctypes.WinError(ctypes.get_last_error())
            if nt.NtResumeProcess(handle):
                raise OSError('the session could not be started (NtResumeProcess)')
        except BaseException:
            if proc is not None:
                proc.kill()
                proc.wait()
            k.CloseHandle(self.job)
            raise
        self.proc = proc

    def look(self) -> None:
        """Nothing to do: the job sees every process."""

    def alive(self) -> int:
        info = self._accounting()
        if not self._k.QueryInformationJobObject(self.job, 1, ctypes.byref(info), ctypes.sizeof(info), None):
            raise ctypes.WinError(ctypes.get_last_error())
        return int(info.ActiveProcesses)

    def end(self) -> int:
        """End them all; how many are left after GONE_S (0: they were seen gone)."""
        self._k.TerminateJobObject(self.job, 1)
        until = time.monotonic() + GONE_S
        while (left := self.alive()) and time.monotonic() < until:
            time.sleep(0.05)
        with contextlib.suppress(subprocess.TimeoutExpired):
            self.proc.wait(GONE_S)
        self._k.CloseHandle(self.job)
        return left


class PosixTree:
    """The session in a process group of its own. A program it starts can leave the group (the harness's shells do), so
    the table of processes is read every SCAN_S and at each turn's end, and each descendant kept, by its number and its
    start: one whose parent has ended since is still known. THE NAMED LIMIT: a process that left the group and lost its parent between two looks
    is not seen."""

    def __init__(self, argv: list[str], **popen: Any) -> None:
        self.proc = subprocess.Popen(argv, start_new_session=True, **popen)
        self.known: dict[int, float] = {}
        try:
            self.look()
        except BaseException:  # no table of processes (no `ps`): what the session starts could not be seen gone
            self.group_kill()
            self.proc.wait()
            raise

    def group_kill(self) -> None:
        with contextlib.suppress(ProcessLookupError, PermissionError):
            os.killpg(self.proc.pid, signal.SIGKILL)  # type: ignore[attr-defined]

    @staticmethod
    def table() -> dict[int, tuple[int, int, str, float]]:
        """Each process: (its parent, its group, its state, its start). Linux and macOS print the same columns. `ps` has
        a session of its own: a Ctrl-C at the keyboard goes to the runner's whole group, and would end it too."""
        r = subprocess.run(['ps', '-A', '-o', 'pid=', '-o', 'ppid=', '-o', 'pgid=', '-o', 'stat=', '-o', 'lstart='],
                           capture_output=True, text=True, env={**os.environ, 'LC_ALL': 'C'}, timeout=30, check=True,
                           start_new_session=True)
        out = {}
        for line in r.stdout.splitlines():
            f = line.split()
            with contextlib.suppress(ValueError, IndexError):
                start = datetime.datetime.strptime(' '.join(f[4:9]), '%a %b %d %H:%M:%S %Y').timestamp()
                out[int(f[0])] = (int(f[1]), int(f[2]), f[3], start)
        return out

    def look(self) -> dict[int, tuple[int, int, str, float]]:
        """The processes of the session that run now, and every new one kept."""
        table = self.table()
        me = os.getpid()
        # the start as ps gives it can move by a second between two looks; a number given anew starts later than that
        mine = {p for p, start in self.known.items() if p in table and abs(table[p][3] - start) <= 2}
        mine |= {p for p, row in table.items() if p == self.proc.pid or row[1] == self.proc.pid}
        while more := {p for p, row in table.items() if row[0] in mine and p not in mine and p != me}:
            mine |= more
        self.known = {p: table[p][3] for p in mine}
        return {p: table[p] for p in mine if not table[p][2].startswith('Z')}  # an ended one waits to be collected

    def end(self) -> int:
        until = time.monotonic() + GONE_S
        hard = time.monotonic() + GONE_S / 2
        told: set[int] = set()
        lost = 0
        while True:
            self.proc.poll()
            try:
                left = self.look()
            except (OSError, subprocess.SubprocessError):
                lost += 1
                if lost < LOOKS_LOST:
                    time.sleep(0.1)
                    continue
                self.group_kill()  # not seen: ended as far as the group goes, never called gone
                return 1
            if not left or time.monotonic() >= until:
                return len(left)
            for p in left:
                late = time.monotonic() >= hard
                if late or p not in told:  # asked once, so that it can write its records out; then ended
                    told.add(p)
                    with contextlib.suppress(ProcessLookupError, PermissionError):
                        os.kill(p, signal.SIGKILL if late else signal.SIGTERM)  # type: ignore[attr-defined]
            time.sleep(0.1)


Tree = WindowsTree if WINDOWS else PosixTree


# ---- the conversation -------------------------------------------------------------------------------------------------

def message_line(text: str) -> bytes:
    """A message as `--input-format stream-json` takes it: one line."""
    return json.dumps({'type': 'user', 'message': {'role': 'user', 'content': text}}).encode('ascii') + b'\n'


def result_of(raw: bytes) -> Json | None:
    """The `result` line that ends an answer; None for every other line, whatever it is."""
    try:
        o = json.loads(raw)
    except (ValueError, RecursionError):
        return None
    return o if isinstance(o, dict) and o.get('type') == 'result' else None


def utc_now() -> str:
    d = datetime.datetime.now(datetime.timezone.utc)
    return d.strftime('%Y-%m-%dT%H:%M:%S') + f'.{d.microsecond // 1000:03d}Z'


@contextlib.contextmanager
def stops_noted() -> Iterator[list[str]]:
    """The names of the stop signals that came, in place of what each does by itself. One that is ignored stays ignored:
    `nohup` asks for that. A handler not set from Python (None) could not be put back, so it is left too."""
    came: list[str] = []
    before = {s: h for s in STOP_SIGNALS if (h := signal.getsignal(s)) not in (signal.SIG_IGN, None)}
    try:
        for s in before:
            signal.signal(s, lambda number, _: came.append(signal.Signals(number).name))
        yield came
    finally:
        for s, h in before.items():
            signal.signal(s, h)


def converse(p: Json, argv: list[str], limit: float = TURN_LIMIT_S, exit_limit: float = EXIT_LIMIT_S,
             clock: Callable[[], float] = time.monotonic) -> int:
    """Run p['messages'] as one turn each in the session `argv`. Returns the session's exit code when every turn ended
    and it then ended by itself, with nothing left running; else a code that is not 0."""
    got: queue.Queue[Any] = queue.Queue()  # a `result` line, None at the output's end, or what stopped a thread
    messages = p['messages']

    def say(text: str) -> None:
        print(f'sign: {utc_now()} {text}', flush=True)

    with stops_noted() as came, open(p['stdout'], 'wb') as fout, open(p['stderr'], 'wb') as ferr, \
            open(p['turns'], 'w', encoding='utf-8', newline='\n') as rows:
        tree = Tree(argv, cwd=p['cwd'], env={**os.environ, **p['env']}, stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE, stderr=ferr)
        proc = tree.proc
        stdin, stdout = proc.stdin, proc.stdout
        assert stdin is not None and stdout is not None

        def read() -> None:
            try:
                for raw in iter(stdout.readline, b''):  # whole lines, however the session cuts what it writes
                    fout.write(raw)
                    fout.flush()
                    if (o := result_of(raw)) is not None:
                        got.put(o)
                got.put(None)
            except (OSError, ValueError) as e:
                got.put(e)

        def write(text: str) -> None:
            try:
                stdin.write(message_line(text))
                stdin.flush()
            except (OSError, ValueError) as e:
                got.put(e)

        reader = threading.Thread(target=read, daemon=True)
        looked = clock()

        def look(now: bool = False) -> None:
            nonlocal looked
            if now or clock() - looked >= SCAN_S:
                looked = clock()
                with contextlib.suppress(OSError, subprocess.SubprocessError):  # one look missed ends no paid run
                    tree.look()

        def stopped() -> str | None:
            return f'the runner was stopped ({came[0]})' if came else None

        def answer(until: float) -> str | None:
            """None when the turn's answer ended, else why it did not."""
            dead = None
            while True:
                if came:
                    return stopped()
                try:
                    o = got.get(timeout=TICK_S)
                except queue.Empty:
                    look()
                    if dead is None and proc.poll() is not None:
                        dead = clock()
                    if dead is not None and clock() - dead >= DEAD_GRACE_S:  # something it started holds its output
                        return f'the session ended with exit {proc.returncode}'
                    if clock() >= until:
                        return f'the turn did not end within {limit / 60:g} minutes'
                    continue
                if isinstance(o, dict):
                    if o.get('is_error') or o.get('subtype', 'success') != 'success':
                        return f'the answer ended as {o.get("subtype")}: {str(o.get("result"))[:200]}'
                    return None
                with contextlib.suppress(subprocess.TimeoutExpired):
                    proc.wait(DEAD_GRACE_S)
                if proc.returncode is not None:
                    return f'the session ended with exit {proc.returncode}'
                return 'the session closed its output' if o is None else f'the session cannot be reached: {o}'

        why: str | None = 'the runner was stopped'
        row: Json | None = None
        code, done = 1, False
        try:
            reader.start()
            for n, text in enumerate(messages, 1):
                while not got.empty() and isinstance(got.queue[0], dict):
                    got.get()  # a sub-agent's report started a turn of its own since the last answer, and it has ended
                why = 'the runner was stopped'  # what stands when anything below raises
                row = {'turn': n, 'start': utc_now(), 'end': None}
                say(f'turn {n} of {len(messages)} sent')
                threading.Thread(target=write, args=(text,), daemon=True).start()
                why = answer(clock() + limit)
                look(now=True)
                if why:
                    break
                row['end'] = utc_now()
                rows.write(json.dumps(row) + '\n')
                rows.flush()
                row = None
                say(f'turn {n} of {len(messages)} ended')
            if not why:
                with contextlib.suppress(OSError):
                    stdin.close()
                until = clock() + exit_limit
                while proc.poll() is None and clock() < until and not came:
                    time.sleep(TICK_S)
                    look()
                if proc.returncode is None and came:
                    why = stopped()
                elif proc.returncode is None:
                    why = f'the session did not end within {exit_limit / 60:g} minutes after its input was closed'
                else:
                    code = proc.returncode
            done = True
        finally:
            if not done and not why:  # something above raised after a turn's answer had ended
                why = 'the runner was stopped'
            if why and proc.poll():
                code = proc.returncode  # it died by itself: its own code, not the one of being ended
            left = tree.end()
            reader.join(GONE_S)
            if not reader.is_alive():
                for pipe in (stdin, stdout):
                    with contextlib.suppress(OSError, ValueError):
                        pipe.close()
            if left or why:
                code = code or 1
            lost = None
            for o in (*([{**row, 'why': why}] if row else []),
                      {'session': 'ended', 'exit': code, 'why': why, 'still_run': left}):
                try:
                    rows.write(json.dumps(o) + '\n')
                    rows.flush()
                except (OSError, ValueError) as e:
                    lost = e
            if left:
                with contextlib.suppress(OSError, ValueError):
                    print(f'sign: {left} process(es) of the session still run: end them by hand', file=sys.stderr)
            with contextlib.suppress(OSError, ValueError):
                if why:
                    say(f'turn {row["turn"]} did not end: {why}' if row else f'no turn was under way: {why}')
                if lost:
                    say(f'the end could not be written to {p["turns"]}: {lost}')
        return code
