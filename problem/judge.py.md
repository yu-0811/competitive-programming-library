---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: py
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "\"\"\"Run a local solution against the paired files in in/ and out/.\"\"\"\
    \n\nimport argparse\nimport math\nimport subprocess\nimport sys\nimport tempfile\n\
    import time\nfrom collections import Counter\nfrom fnmatch import fnmatchcase\n\
    from itertools import zip_longest\nfrom pathlib import Path\n\nROOT = Path(__file__).resolve().parent\n\
    \n\ndef tokens(stream):\n    for line in stream:\n        yield from line.split()\n\
    \n\ndef preview(token):\n    if token is None:\n        return \"<EOF>\"\n   \
    \ return repr(token[:100]) + (\"...\" if len(token) > 100 else \"\")\n\n\ndef\
    \ judge(command, source, expected, timeout):\n    with (\n        source.open(\"\
    rb\") as stdin,\n        tempfile.TemporaryFile() as stdout,\n        tempfile.TemporaryFile()\
    \ as stderr,\n    ):\n        start = time.perf_counter()\n        try:\n    \
    \        proc = subprocess.run(\n                command, stdin=stdin, stdout=stdout,\
    \ stderr=stderr, timeout=timeout\n            )\n        except subprocess.TimeoutExpired:\n\
    \            return \"TLE\", time.perf_counter() - start, \"\"\n        elapsed\
    \ = time.perf_counter() - start\n        if proc.returncode:\n            stderr.seek(max(0,\
    \ stderr.tell() - 1024))\n            error = stderr.read().decode(errors=\"replace\"\
    ).strip()\n            return \"RE\", elapsed, f\"exit {proc.returncode}\\n{error}\"\
    .rstrip()\n\n        stdout.seek(0)\n        with expected.open(\"rb\") as answer:\n\
    \            pairs = zip_longest(tokens(answer), tokens(stdout))\n           \
    \ for i, (want, got) in enumerate(pairs, 1):\n                if want != got:\n\
    \                    detail = f\"token {i}: expected {preview(want)}, got {preview(got)}\"\
    \n                    return \"WA\", elapsed, detail\n        return \"AC\", elapsed,\
    \ \"\"\n\n\ndef main():\n    parser = argparse.ArgumentParser(description=__doc__)\n\
    \    parser.add_argument(\n        \"problem\", nargs=\"?\", type=Path, help=\"\
    problem name or directory (default: cwd)\"\n    )\n    parser.add_argument(\"\
    solution\", type=Path, help=\".py, .cpp or executable\")\n    parser.add_argument(\"\
    --case\", action=\"append\", help=\"case name or glob (repeatable)\")\n    parser.add_argument(\"\
    --timeout\", type=float, default=2, help=\"seconds per case\")\n    args = parser.parse_args()\n\
    \    if not math.isfinite(args.timeout) or args.timeout <= 0:\n        parser.error(\"\
    --timeout must be positive\")\n    solution = args.solution.resolve()\n    if\
    \ not solution.is_file():\n        parser.error(f\"missing solution: {solution}\"\
    )\n\n    problem = args.problem or Path.cwd()\n    if not problem.is_dir() and\
    \ len(problem.parts) == 1:\n        problem = ROOT / problem\n    if not problem.is_dir():\n\
    \        parser.error(f\"missing problem directory: {problem}\")\n\n    inputs\
    \ = {p.stem: p for p in (problem / \"in\").glob(\"*.in\")}\n    outputs = {p.stem:\
    \ p for p in (problem / \"out\").glob(\"*.out\")}\n    if not inputs or inputs.keys()\
    \ != outputs.keys():\n        parser.error(f\"expected matching in/*.in and out/*.out\
    \ files in {problem}\")\n    selected = set()\n    for pattern in args.case or\
    \ [\"*\"]:\n        matches = {name for name in inputs if fnmatchcase(name, pattern)}\n\
    \        if not matches:\n            parser.error(f\"no case matches {pattern!r}\"\
    )\n        selected.update(matches)\n\n    with tempfile.TemporaryDirectory()\
    \ as tmp:\n        if solution.suffix == \".py\":\n            command = [\"pypy3\"\
    , str(solution)]\n        elif solution.suffix in (\".cpp\", \".cc\", \".cxx\"\
    ):\n            command = [str(Path(tmp) / \"solution\")]\n            build =\
    \ subprocess.run(\n                [\"g++\", \"-std=c++20\", \"-O2\", str(solution),\
    \ \"-o\", command[0]]\n            )\n            if build.returncode:\n     \
    \           return 2\n        else:\n            command = [str(solution)]\n\n\
    \        counts = Counter()\n        for name in sorted(selected, key=lambda k:\
    \ (inputs[k].stat().st_size, k)):\n            verdict, elapsed, detail = judge(\n\
    \                command, inputs[name], outputs[name], args.timeout\n        \
    \    )\n            counts[verdict] += 1\n            print(f\"{verdict:3} {elapsed:7.3f}s\
    \  {name}\", flush=True)\n            if detail:\n                print(detail,\
    \ flush=True)\n        print(\"  \".join(f\"{v}: {counts[v]}\" for v in (\"AC\"\
    , \"WA\", \"RE\", \"TLE\")))\n        return int(counts[\"AC\"] != len(selected))\n\
    \n\nif __name__ == \"__main__\":\n    try:\n        sys.exit(main())\n    except\
    \ OSError as error:\n        sys.exit(f\"judge: {error}\")\n"
  dependsOn: []
  isVerificationFile: false
  path: problem/judge.py
  requiredBy: []
  timestamp: '2026-12-19 00:30:08+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: problem/judge.py
layout: document
redirect_from:
- /library/problem/judge.py
- /library/problem/judge.py.html
title: problem/judge.py
---
