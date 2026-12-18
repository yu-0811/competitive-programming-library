"""Run a local solution against the paired files in in/ and out/."""

import argparse
import math
import subprocess
import sys
import tempfile
import time
from collections import Counter
from fnmatch import fnmatchcase
from itertools import zip_longest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def tokens(stream):
    for line in stream:
        yield from line.split()


def preview(token):
    if token is None:
        return "<EOF>"
    return repr(token[:100]) + ("..." if len(token) > 100 else "")


def judge(command, source, expected, timeout):
    with (
        source.open("rb") as stdin,
        tempfile.TemporaryFile() as stdout,
        tempfile.TemporaryFile() as stderr,
    ):
        start = time.perf_counter()
        try:
            proc = subprocess.run(
                command, stdin=stdin, stdout=stdout, stderr=stderr, timeout=timeout
            )
        except subprocess.TimeoutExpired:
            return "TLE", time.perf_counter() - start, ""
        elapsed = time.perf_counter() - start
        if proc.returncode:
            stderr.seek(max(0, stderr.tell() - 1024))
            error = stderr.read().decode(errors="replace").strip()
            return "RE", elapsed, f"exit {proc.returncode}\n{error}".rstrip()

        stdout.seek(0)
        with expected.open("rb") as answer:
            pairs = zip_longest(tokens(answer), tokens(stdout))
            for i, (want, got) in enumerate(pairs, 1):
                if want != got:
                    detail = f"token {i}: expected {preview(want)}, got {preview(got)}"
                    return "WA", elapsed, detail
        return "AC", elapsed, ""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "problem", nargs="?", type=Path, help="problem name or directory (default: cwd)"
    )
    parser.add_argument("solution", type=Path, help=".py, .cpp or executable")
    parser.add_argument("--case", action="append", help="case name or glob (repeatable)")
    parser.add_argument("--timeout", type=float, default=2, help="seconds per case")
    args = parser.parse_args()
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be positive")
    solution = args.solution.resolve()
    if not solution.is_file():
        parser.error(f"missing solution: {solution}")

    problem = args.problem or Path.cwd()
    if not problem.is_dir() and len(problem.parts) == 1:
        problem = ROOT / problem
    if not problem.is_dir():
        parser.error(f"missing problem directory: {problem}")

    inputs = {p.stem: p for p in (problem / "in").glob("*.in")}
    outputs = {p.stem: p for p in (problem / "out").glob("*.out")}
    if not inputs or inputs.keys() != outputs.keys():
        parser.error(f"expected matching in/*.in and out/*.out files in {problem}")
    selected = set()
    for pattern in args.case or ["*"]:
        matches = {name for name in inputs if fnmatchcase(name, pattern)}
        if not matches:
            parser.error(f"no case matches {pattern!r}")
        selected.update(matches)

    with tempfile.TemporaryDirectory() as tmp:
        if solution.suffix == ".py":
            command = ["pypy3", str(solution)]
        elif solution.suffix in (".cpp", ".cc", ".cxx"):
            command = [str(Path(tmp) / "solution")]
            build = subprocess.run(
                ["g++", "-std=c++20", "-O2", str(solution), "-o", command[0]]
            )
            if build.returncode:
                return 2
        else:
            command = [str(solution)]

        counts = Counter()
        for name in sorted(selected, key=lambda k: (inputs[k].stat().st_size, k)):
            verdict, elapsed, detail = judge(
                command, inputs[name], outputs[name], args.timeout
            )
            counts[verdict] += 1
            print(f"{verdict:3} {elapsed:7.3f}s  {name}", flush=True)
            if detail:
                print(detail, flush=True)
        print("  ".join(f"{v}: {counts[v]}" for v in ("AC", "WA", "RE", "TLE")))
        return int(counts["AC"] != len(selected))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except OSError as error:
        sys.exit(f"judge: {error}")
