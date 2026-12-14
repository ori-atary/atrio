#!/usr/bin/env python3
"""roadmap-page: hours of running work, read from git.

    python git_hours.py [<repo>] [--since YYYY-MM-DD] [--gap-minutes 120] [--lead-minutes 30]

The roadmap's duration axis is hours of running work, not days: work here is done by agents that run for some hours
and then stop, so the calendar says little. This script reads the commit times of every branch and groups them into
runs: commits closer together than the gap belong to one run, and a run lasts from its first commit, less the lead
(the time spent before the first commit), to its last. It prints the total and each day's hours. It is an estimate
from timestamps: say so on the page and give the gap and the lead beside the number.
Standard library only.
"""
import subprocess
import sys
from datetime import datetime, timezone


def run_hours(timestamps, gap_s=7200, lead_s=1800):
    """[(first, last, hours)] for the runs found in `timestamps` (seconds since the epoch, any order)."""
    runs = []
    for t in sorted(set(timestamps)):
        if runs and t - runs[-1][1] <= gap_s:
            runs[-1][1] = t
        else:
            runs.append([t, t])
    return [(a, b, (b - a + lead_s) / 3600.0) for a, b in runs]


def by_day(runs):
    """{YYYY-MM-DD (UTC): hours}: a run is counted on the day it ends."""
    out = {}
    for _, b, h in runs:
        day = datetime.fromtimestamp(b, timezone.utc).strftime("%Y-%m-%d")
        out[day] = out.get(day, 0.0) + h
    return out


def commit_times(repo, since=None):
    cmd = ["git", "-C", repo, "log", "--all", "--format=%ct"]
    if since:
        cmd.append("--since=%s" % since)
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    return [int(x) for x in out.split()]


def main(argv):
    args = list(argv)
    opts = {"--since": None, "--gap-minutes": "120", "--lead-minutes": "30"}
    for k in opts:
        if k in args:
            i = args.index(k)
            if i + 1 >= len(args):
                print("usage: git_hours.py [<repo>] [--since YYYY-MM-DD] [--gap-minutes N] [--lead-minutes N]",
                      file=sys.stderr)
                return 2
            opts[k] = args[i + 1]
            del args[i:i + 2]
    if len(args) > 1:
        print("usage: git_hours.py [<repo>] [--since YYYY-MM-DD] [--gap-minutes N] [--lead-minutes N]", file=sys.stderr)
        return 2
    try:
        gap, lead = float(opts["--gap-minutes"]) * 60, float(opts["--lead-minutes"]) * 60
        times = commit_times(args[0] if args else ".", opts["--since"])
    except (ValueError, subprocess.CalledProcessError, OSError) as e:
        print("cannot read the history: %s" % e, file=sys.stderr)
        return 1
    runs = run_hours(times, gap, lead)
    days = by_day(runs)
    for day in sorted(days):
        print("%s  %5.1f h" % (day, days[day]))
    print("total  %5.1f h in %d runs (a run: commits no more than %g min apart; lead %g min)"
          % (sum(h for _, _, h in runs), len(runs), gap / 60, lead / 60))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
