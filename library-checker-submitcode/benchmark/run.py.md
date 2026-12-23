---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: py
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://github.com/yosupo06/library-checker-problems.git
    - https://judge\.yosupo\.jp/problem/(\w+)
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "\"\"\"Run local benchmarks across PyPy, Codon, and C++ on Library Checker\
    \ official cases.\"\"\"\n\nimport argparse\nfrom concurrent.futures import ThreadPoolExecutor,\
    \ as_completed\nimport json\nimport os\nimport platform\nfrom queue import Queue\n\
    import re\nimport shutil\nimport subprocess\nimport sys\nimport tempfile\nimport\
    \ time\nimport tomllib\nfrom datetime import datetime\nfrom pathlib import Path\n\
    \nBENCH_DIR = Path(__file__).resolve().parent\nSUBMIT_DIR = BENCH_DIR.parent\n\
    REPO_ROOT = SUBMIT_DIR.parent\nRESULTS_DIR = BENCH_DIR / \"results\"\nRESULTS_JSON\
    \ = RESULTS_DIR / \"latest.json\"\nRESULTS_MD = RESULTS_DIR / \"benchmark.md\"\
    \nRESULTS_HTML = RESULTS_DIR / \"index.html\"\nDEFAULT_CACHE_DIR = Path.home()\
    \ / \".cache\" / \"library-checker-benchmark\" / \"library-checker-problems\"\n\
    PROBLEMS_REPO_URL = \"https://github.com/yosupo06/library-checker-problems.git\"\
    \n\nPY_PROBLEM_RE = re.compile(\n    r\"^# (?:verification-helper: PROBLEM|problem:)\
    \ (https://judge\\.yosupo\\.jp/problem/(\\w+))$\",\n    re.MULTILINE,\n)\nCPP_PROBLEM_RE\
    \ = re.compile(\n    r\"^//\\s*problem:\\s*(https://judge\\.yosupo\\.jp/problem/(\\\
    w+))$\",\n    re.MULTILINE,\n)\nINCLUDE_RE = re.compile(r\"^# include: (.+)$\"\
    , re.MULTILINE)\nCPP_INCLUDE_RE = re.compile(\n    r'^#include\\s+\"algorithm_library/cpp-from-py/([^\"\
    ]+)\"', re.MULTILINE\n)\nVALID_LANGS = (\"pypy\", \"codon\", \"cpp\")\n\nsys.path.insert(0,\
    \ str(BENCH_DIR))\nimport render as bench_render  # noqa: E402\n\n\ndef get_cpu_name():\n\
    \    cpuinfo = Path(\"/proc/cpuinfo\")\n    if cpuinfo.exists():\n        for\
    \ line in cpuinfo.read_text(encoding=\"utf-8\", errors=\"ignore\").splitlines():\n\
    \            if line.startswith(\"model name\"):\n                return line.split(\"\
    :\", 1)[1].strip()\n    return platform.processor() or platform.machine()\n\n\n\
    def get_tool_version(cmd):\n    if not shutil.which(cmd[0]):\n        return None\n\
    \    try:\n        proc = subprocess.run(cmd, capture_output=True, text=True,\
    \ timeout=5)\n        out = (proc.stdout or proc.stderr).strip().splitlines()\n\
    \        return out[0] if out else None\n    except Exception:\n        return\
    \ None\n\n\ndef detect_physical_cpus():\n    \"\"\"Return one logical CPU ID per\
    \ physical core (ascending order).\"\"\"\n    try:\n        allowed = sorted(os.sched_getaffinity(0))\n\
    \    except AttributeError:\n        allowed = list(range(os.cpu_count() or 1))\n\
    \    seen = set()\n    phys = []\n    for cpu in allowed:\n        topo = Path(f\"\
    /sys/devices/system/cpu/cpu{cpu}/topology\")\n        core_file = topo / \"core_id\"\
    \n        pkg_file = topo / \"physical_package_id\"\n        if core_file.exists():\n\
    \            key = (\n                pkg_file.read_text(encoding=\"utf-8\").strip()\n\
    \                if pkg_file.exists()\n                else \"0\",\n         \
    \       core_file.read_text(encoding=\"utf-8\").strip(),\n            )\n    \
    \        if key in seen:\n                continue\n            seen.add(key)\n\
    \        phys.append(cpu)\n    return phys or allowed\n\n\ndef collect_meta(pin_cpu=True):\n\
    \    return {\n        \"updated_at\": datetime.now().strftime(\"%Y-%m-%d %H:%M:%S\"\
    ),\n        \"cpu\": get_cpu_name(),\n        \"os\": f\"{platform.system()} {platform.release()}\
    \ ({platform.machine()})\",\n        \"judge_profile\": \"AtCoder 2025/10 (1-CPU\
    \ pinned via taskset)\"\n        if pin_cpu and shutil.which(\"taskset\")\n  \
    \      else \"AtCoder 2025/10\",\n        \"commands\": {\n            \"pypy\"\
    : \"pypy3 -X int_max_str_digits=0 Main.py\",\n            \"codon\": \"codon build\
    \ --release -o a.out Main.py && ./a.out\",\n            \"cpp\": \"g++ -std=gnu++23\
    \ -O2 -DONLINE_JUDGE -DATCODER -o a.out Main.cpp && ./a.out\",\n        },\n \
    \       \"languages\": {\n            \"pypy\": get_tool_version([\"pypy3\", \"\
    --version\"]),\n            \"codon\": get_tool_version([\"codon\", \"--version\"\
    ]),\n            \"cpp\": get_tool_version([\"g++\", \"--version\"]),\n      \
    \  },\n    }\n\n\ndef expand_codon_source(source_path):\n    \"\"\"Expand template.py\
    \ and # include: directives for Codon.\"\"\"\n    included = set()\n\n    def\
    \ expand(path):\n        path = path.resolve()\n        if path in included:\n\
    \            return \"\"\n        included.add(path)\n        content = path.read_text(encoding=\"\
    utf-8\").rstrip()\n        return \"\\n\".join(\n            [\n             \
    \   f\"# BEGIN LIBRARY: {path.relative_to(REPO_ROOT).as_posix()}\",\n        \
    \        content,\n                \"# END LIBRARY\",\n            ]\n       \
    \ )\n\n    def include(match):\n        rel = match.group(1).strip()\n       \
    \ return expand(REPO_ROOT / rel)\n\n    template = (REPO_ROOT / \"algorithm_library\"\
    \ / \"codon\" / \"template.py\").read_text(\n        encoding=\"utf-8\"\n    ).rstrip()\n\
    \    body = INCLUDE_RE.sub(include, source_path.read_text(encoding=\"utf-8\")).rstrip()\n\
    \    return f\"{template}\\n\\n{body}\\n\"\n\n\ndef extract_libraries(category,\
    \ name):\n    \"\"\"Extract deduplicated library names used by <category>/<name>.\"\
    \"\"\n    libs = []\n    pypy_src = SUBMIT_DIR / \"pypy\" / \"src\" / category\
    \ / f\"{name}.py\"\n    if pypy_src.exists():\n        for raw in INCLUDE_RE.findall(pypy_src.read_text(encoding=\"\
    utf-8\")):\n            stem = Path(raw.strip().partition(\":\")[0]).stem\n  \
    \          if stem not in libs:\n                libs.append(stem)\n        if\
    \ libs:\n            return libs\n\n    codon_src = SUBMIT_DIR / \"codon\" / category\
    \ / f\"{name}.py\"\n    if codon_src.exists():\n        for raw in INCLUDE_RE.findall(codon_src.read_text(encoding=\"\
    utf-8\")):\n            stem = Path(raw.strip().partition(\":\")[0]).stem\n  \
    \          if stem not in libs:\n                libs.append(stem)\n        if\
    \ libs:\n            return libs\n\n    cpp_src = SUBMIT_DIR / \"cpp-from-py\"\
    \ / category / f\"{name}.cpp\"\n    if cpp_src.exists():\n        for raw in CPP_INCLUDE_RE.findall(cpp_src.read_text(encoding=\"\
    utf-8\")):\n            stem = Path(raw.strip()).stem\n            if stem not\
    \ in libs:\n                libs.append(stem)\n    return libs\n\n\ndef discover_targets():\n\
    \    \"\"\"Discover all benchmarkable submissions grouped by <category>/<name>.\"\
    \"\"\n    targets = {}\n\n    def ensure_entry(key, category, name, problem_url,\
    \ problem_id):\n        if key not in targets:\n            targets[key] = {\n\
    \                \"category\": category,\n                \"name\": name,\n  \
    \              \"libraries\": extract_libraries(category, name),\n           \
    \     \"problem_url\": problem_url,\n                \"problem_id\": problem_id,\n\
    \                \"sources\": {},\n            }\n        return targets[key]\n\
    \n    # 1. Existing PyPy submissions (pypy/<category>/<name>.test.py)\n    pypy_root\
    \ = SUBMIT_DIR / \"pypy\"\n    if pypy_root.exists():\n        for test_py in\
    \ sorted(pypy_root.rglob(\"*.test.py\")):\n            rel = test_py.relative_to(pypy_root)\n\
    \            if len(rel.parts) < 2:\n                continue\n            category\
    \ = rel.parts[0]\n            name = test_py.name[: -len(\".test.py\")]\n    \
    \        key = f\"{category}/{name}\"\n            m = PY_PROBLEM_RE.search(test_py.read_text(encoding=\"\
    utf-8\"))\n            if not m:\n                continue\n            entry\
    \ = ensure_entry(key, category, name, m.group(1), m.group(2))\n            entry[\"\
    sources\"][\"pypy\"] = test_py\n\n    # 2. Codon submissions (codon/<category>/<name>.py)\n\
    \    codon_root = SUBMIT_DIR / \"codon\"\n    if codon_root.exists():\n      \
    \  for src in sorted(codon_root.rglob(\"*.py\")):\n            rel = src.relative_to(codon_root)\n\
    \            if len(rel.parts) < 2:\n                continue\n            category\
    \ = rel.parts[0]\n            name = src.stem\n            key = f\"{category}/{name}\"\
    \n            m = PY_PROBLEM_RE.search(src.read_text(encoding=\"utf-8\"))\n  \
    \          if not m:\n                continue\n            entry = ensure_entry(key,\
    \ category, name, m.group(1), m.group(2))\n            entry[\"sources\"][\"codon\"\
    ] = src\n\n    # 3. C++ submissions (cpp-from-py/<category>/<name>.cpp)\n    cpp_root\
    \ = SUBMIT_DIR / \"cpp-from-py\"\n    if cpp_root.exists():\n        for src in\
    \ sorted(cpp_root.rglob(\"*.cpp\")):\n            rel = src.relative_to(cpp_root)\n\
    \            if len(rel.parts) < 2:\n                continue\n            category\
    \ = rel.parts[0]\n            name = src.stem\n            key = f\"{category}/{name}\"\
    \n            m = CPP_PROBLEM_RE.search(src.read_text(encoding=\"utf-8\"))\n \
    \           if not m:\n                continue\n            entry = ensure_entry(key,\
    \ category, name, m.group(1), m.group(2))\n            entry[\"sources\"][\"cpp\"\
    ] = src\n\n    return targets\n\n\ndef resolve_problems_dir(cli_path):\n    if\
    \ cli_path:\n        path = Path(cli_path).expanduser().resolve()\n        if\
    \ not (path / \"generate.py\").exists():\n            raise FileNotFoundError(f\"\
    generate.py not found in {path}\")\n        return path\n\n    env_path = os.environ.get(\"\
    LIBRARY_CHECKER_PROBLEMS_DIR\")\n    if env_path:\n        path = Path(env_path).expanduser().resolve()\n\
    \        if (path / \"generate.py\").exists():\n            return path\n\n  \
    \  if (DEFAULT_CACHE_DIR / \"generate.py\").exists():\n        return DEFAULT_CACHE_DIR\n\
    \n    # Clone into user cache directory\n    print(f\"Cloning library-checker-problems\
    \ into {DEFAULT_CACHE_DIR} ...\")\n    DEFAULT_CACHE_DIR.parent.mkdir(parents=True,\
    \ exist_ok=True)\n    subprocess.run(\n        [\"git\", \"clone\", \"--depth\"\
    , \"1\", PROBLEMS_REPO_URL, str(DEFAULT_CACHE_DIR)],\n        check=True,\n  \
    \  )\n    return DEFAULT_CACHE_DIR\n\n\ndef index_problem_dirs(problems_dir):\n\
    \    mapping = {}\n    for info_toml in problems_dir.glob(\"*/*/info.toml\"):\n\
    \        mapping[info_toml.parent.name] = info_toml.parent\n    return mapping\n\
    \n\ndef ensure_testcases(problems_dir, problem_dir, problem_id):\n    in_dir =\
    \ problem_dir / \"in\"\n    out_dir = problem_dir / \"out\"\n    checker = problem_dir\
    \ / \"checker\"\n    has_cases = (\n        in_dir.exists()\n        and out_dir.exists()\n\
    \        and checker.exists()\n        and any(in_dir.glob(\"*.in\"))\n      \
    \  and any(out_dir.glob(\"*.out\"))\n    )\n    if not has_cases:\n        print(f\"\
    \  Generating official testcases for {problem_id} ...\")\n        subprocess.run(\n\
    \            [sys.executable, str(problems_dir / \"generate.py\"), \"-p\", problem_id],\n\
    \            cwd=str(problems_dir),\n            check=True,\n        )\n\n  \
    \  info = tomllib.loads((problem_dir / \"info.toml\").read_text(encoding=\"utf-8\"\
    ))\n    cases = []\n    for in_file in sorted(in_dir.glob(\"*.in\")):\n      \
    \  out_file = out_dir / f\"{in_file.stem}.out\"\n        if out_file.exists():\n\
    \            cases.append((in_file.stem, in_file, out_file))\n    return info,\
    \ checker, cases\n\n\ndef build_submission(lang, source_path, build_dir):\n  \
    \  \"\"\"Prepare command list (AtCoder 2025/10 spec) and return (cmd, compile_ms,\
    \ error).\"\"\"\n    if lang == \"pypy\":\n        if not shutil.which(\"pypy3\"\
    ):\n            return None, None, \"pypy3 not found in PATH\"\n        return\
    \ [\"pypy3\", \"-X\", \"int_max_str_digits=0\", str(source_path)], None, None\n\
    \n    if lang == \"codon\":\n        if not shutil.which(\"codon\"):\n       \
    \     return None, None, \"codon not found in PATH\"\n        expanded = build_dir\
    \ / f\"{source_path.stem}_codon.py\"\n        binary = build_dir / f\"{source_path.stem}_codon.out\"\
    \n        expanded.write_text(expand_codon_source(source_path), encoding=\"utf-8\"\
    )\n        t0 = time.perf_counter()\n        proc = subprocess.run(\n        \
    \    [\"codon\", \"build\", \"--release\", \"-o\", str(binary), str(expanded)],\n\
    \            capture_output=True,\n            text=True,\n        )\n       \
    \ compile_ms = (time.perf_counter() - t0) * 1000.0\n        if proc.returncode\
    \ != 0:\n            err = (proc.stderr or proc.stdout).strip()[-2000:]\n    \
    \        return None, round(compile_ms, 2), err\n        return [str(binary)],\
    \ round(compile_ms, 2), None\n\n    if lang == \"cpp\":\n        if not shutil.which(\"\
    g++\"):\n            return None, None, \"g++ not found in PATH\"\n        binary\
    \ = build_dir / f\"{source_path.stem}_cpp.out\"\n        t0 = time.perf_counter()\n\
    \        proc = subprocess.run(\n            [\n                \"g++\",\n   \
    \             \"-std=gnu++23\",\n                \"-O2\",\n                \"\
    -DONLINE_JUDGE\",\n                \"-DATCODER\",\n                \"-I\",\n \
    \               str(REPO_ROOT),\n                \"-o\",\n                str(binary),\n\
    \                str(source_path),\n            ],\n            capture_output=True,\n\
    \            text=True,\n        )\n        compile_ms = (time.perf_counter()\
    \ - t0) * 1000.0\n        if proc.returncode != 0:\n            err = (proc.stderr\
    \ or proc.stdout).strip()[-2000:]\n            return None, round(compile_ms,\
    \ 2), err\n        return [str(binary)], round(compile_ms, 2), None\n\n    raise\
    \ ValueError(f\"Unsupported language: {lang}\")\n\n\ndef run_single_case(cmd,\
    \ in_file, expected_file, checker, timeout_sec, tmp_dir, cpu_id=None):\n    out_file\
    \ = tmp_dir / \"actual.out\"\n    rss_file = tmp_dir / \"rss.txt\"\n    has_gnu_time\
    \ = Path(\"/usr/bin/time\").exists()\n    exec_cmd = (\n        [\"/usr/bin/time\"\
    , \"-f\", \"%M\", \"-o\", str(rss_file), *cmd]\n        if has_gnu_time\n    \
    \    else list(cmd)\n    )\n    if cpu_id is not None and shutil.which(\"taskset\"\
    ):\n        exec_cmd = [\"taskset\", \"-c\", str(cpu_id), *exec_cmd]\n\n    rss_kb\
    \ = None\n    t0 = time.perf_counter()\n    try:\n        with in_file.open(\"\
    rb\") as fin, out_file.open(\"wb\") as fout:\n            proc = subprocess.run(\n\
    \                exec_cmd,\n                stdin=fin,\n                stdout=fout,\n\
    \                stderr=subprocess.PIPE,\n                timeout=timeout_sec,\n\
    \            )\n        elapsed_ms = (time.perf_counter() - t0) * 1000.0\n   \
    \ except subprocess.TimeoutExpired:\n        elapsed_ms = (time.perf_counter()\
    \ - t0) * 1000.0\n        return {\n            \"status\": \"TLE\",\n       \
    \     \"time_ms\": round(elapsed_ms, 2),\n            \"rss_kb\": None,\n    \
    \        \"error\": f\"Timed out after {timeout_sec:.1f}s\",\n        }\n\n  \
    \  if has_gnu_time and rss_file.exists():\n        raw = rss_file.read_text(encoding=\"\
    utf-8\", errors=\"ignore\").strip().splitlines()\n        for line in reversed(raw):\n\
    \            if line.strip().isdigit():\n                rss_kb = int(line.strip())\n\
    \                break\n\n    if proc.returncode != 0:\n        err = proc.stderr.decode(\"\
    utf-8\", errors=\"ignore\").strip()[-1000:]\n        return {\n            \"\
    status\": \"RE\",\n            \"time_ms\": round(elapsed_ms, 2),\n          \
    \  \"rss_kb\": rss_kb,\n            \"error\": f\"Exit code {proc.returncode}\"\
    \ + (f\": {err}\" if err else \"\"),\n        }\n\n    chk = subprocess.run(\n\
    \        [str(checker), str(in_file), str(out_file), str(expected_file)],\n  \
    \      capture_output=True,\n        text=True,\n    )\n    if chk.returncode\
    \ != 0:\n        msg = (chk.stderr or chk.stdout).strip()[-500:]\n        return\
    \ {\n            \"status\": \"WA\",\n            \"time_ms\": round(elapsed_ms,\
    \ 2),\n            \"rss_kb\": rss_kb,\n            \"error\": msg or \"Wrong\
    \ Answer\",\n        }\n\n    return {\n        \"status\": \"AC\",\n        \"\
    time_ms\": round(elapsed_ms, 2),\n        \"rss_kb\": rss_kb,\n    }\n\n\ndef\
    \ run_built_language(source_path, build_result, cases, checker, timeout_sec, tmp_dir,\
    \ cpu_id=None):\n    rel_src = source_path.relative_to(REPO_ROOT).as_posix()\n\
    \    cmd, compile_ms, build_err = build_result\n    if build_err is not None:\n\
    \        return {\n            \"status\": \"CE\",\n            \"source\": rel_src,\n\
    \            \"compile_ms\": compile_ms,\n            \"passed\": 0,\n       \
    \     \"total\": len(cases),\n            \"max_ms\": None,\n            \"sum_ms\"\
    : None,\n            \"avg_ms\": None,\n            \"max_rss_mb\": None,\n  \
    \          \"error\": build_err,\n            \"cases\": [],\n        }\n\n  \
    \  case_results = []\n    overall_status = \"AC\"\n    first_error = None\n  \
    \  passed = 0\n    for cname, in_file, out_file in cases:\n        res = run_single_case(\n\
    \            cmd, in_file, out_file, checker, timeout_sec, tmp_dir, cpu_id=cpu_id\n\
    \        )\n        entry = {\n            \"name\": cname,\n            \"status\"\
    : res[\"status\"],\n            \"time_ms\": res[\"time_ms\"],\n            \"\
    rss_mb\": round(res[\"rss_kb\"] / 1024.0, 2)\n            if res[\"rss_kb\"] is\
    \ not None\n            else None,\n        }\n        case_results.append(entry)\n\
    \        if res[\"status\"] == \"AC\":\n            passed += 1\n        else:\n\
    \            if overall_status == \"AC\":\n                overall_status = res[\"\
    status\"]\n                first_error = f\"[{cname}] {res.get('error', res['status'])}\"\
    \n\n    times = [c[\"time_ms\"] for c in case_results if c[\"time_ms\"] is not\
    \ None]\n    rss_vals = [c[\"rss_mb\"] for c in case_results if c[\"rss_mb\"]\
    \ is not None]\n    return {\n        \"status\": overall_status,\n        \"\
    source\": rel_src,\n        \"compile_ms\": compile_ms,\n        \"passed\": passed,\n\
    \        \"total\": len(cases),\n        \"max_ms\": round(max(times), 2) if times\
    \ else None,\n        \"sum_ms\": round(sum(times), 2) if times else None,\n \
    \       \"avg_ms\": round(sum(times) / len(times), 2) if times else None,\n  \
    \      \"max_rss_mb\": round(max(rss_vals), 2) if rss_vals else None,\n      \
    \  \"error\": first_error,\n        \"cases\": case_results,\n    }\n\n\ndef benchmark_language(lang,\
    \ source_path, cases, checker, timeout_sec, cpu_id=None):\n    with tempfile.TemporaryDirectory(prefix=f\"\
    lc-bench-{lang}-\") as tmp:\n        tmp_dir = Path(tmp)\n        build_result\
    \ = build_submission(lang, source_path, tmp_dir)\n        return run_built_language(\n\
    \            source_path, build_result, cases, checker, timeout_sec, tmp_dir,\
    \ cpu_id=cpu_id\n        )\n\n\ndef main():\n    parser = argparse.ArgumentParser(description=__doc__)\n\
    \    parser.add_argument(\n        \"--filter\",\n        action=\"append\",\n\
    \        default=[],\n        help=\"substring filter on <category>/<name> or\
    \ problem_id (repeatable)\",\n    )\n    parser.add_argument(\n        \"--only-multi\"\
    ,\n        action=\"store_true\",\n        help=\"run only submissions that have\
    \ 2 or more languages\",\n    )\n    parser.add_argument(\n        \"--langs\"\
    ,\n        default=\"pypy,codon,cpp\",\n        help=\"comma-separated list of\
    \ languages to run (default: pypy,codon,cpp)\",\n    )\n    parser.add_argument(\n\
    \        \"--problems-dir\",\n        type=Path,\n        default=None,\n    \
    \    help=\"path to local library-checker-problems checkout\",\n    )\n    parser.add_argument(\n\
    \        \"--max-cases\",\n        type=int,\n        default=None,\n        help=\"\
    limit number of testcases per problem (for quick checks)\",\n    )\n    parser.add_argument(\n\
    \        \"--timeout\",\n        type=float,\n        default=None,\n        help=\"\
    per-case timeout in seconds (default: max(15, timelimit * 2))\",\n    )\n    parser.add_argument(\n\
    \        \"--replace\",\n        action=\"store_true\",\n        help=\"replace\
    \ existing latest.json instead of merging\",\n    )\n    parser.add_argument(\n\
    \        \"-j\",\n        \"--jobs\",\n        type=int,\n        default=4,\n\
    \        help=\"number of parallel workers across submissions (default: 4)\",\n\
    \    )\n    parser.add_argument(\n        \"--no-pin\",\n        action=\"store_true\"\
    ,\n        help=\"disable 1-CPU pinning via taskset (default: pin each worker\
    \ to 1 physical core)\",\n    )\n    args = parser.parse_args()\n\n    selected_langs\
    \ = [x.strip() for x in args.langs.split(\",\") if x.strip()]\n    for lang in\
    \ selected_langs:\n        if lang not in VALID_LANGS:\n            print(f\"\
    Unknown language: {lang} (choose from {VALID_LANGS})\", file=sys.stderr)\n   \
    \         return 1\n\n    targets = discover_targets()\n    problems_dir = resolve_problems_dir(args.problems_dir)\n\
    \    problem_index = index_problem_dirs(problems_dir)\n\n    # Load existing results\
    \ for merge\n    existing = {}\n    if RESULTS_JSON.exists() and not args.replace:\n\
    \        try:\n            existing = json.loads(RESULTS_JSON.read_text(encoding=\"\
    utf-8\")).get(\n                \"results\", {}\n            )\n        except\
    \ Exception:\n            existing = {}\n\n    # Seed metadata for all known targets\
    \ so dashboard shows full catalog\n    merged_results = {}\n    for key, t in\
    \ sorted(targets.items()):\n        prev = existing.get(key, {})\n        merged_results[key]\
    \ = {\n            \"category\": t[\"category\"],\n            \"name\": t[\"\
    name\"],\n            \"libraries\": t[\"libraries\"],\n            \"problem_id\"\
    : t[\"problem_id\"],\n            \"problem_url\": t[\"problem_url\"],\n     \
    \       \"problem_title\": prev.get(\"problem_title\") or t[\"problem_id\"],\n\
    \            \"timelimit\": prev.get(\"timelimit\"),\n            \"langs\": dict(prev.get(\"\
    langs\", {})),\n        }\n\n    # Filter which targets to run now\n    run_keys\
    \ = []\n    for key, t in sorted(targets.items()):\n        if args.only_multi\
    \ and len(t[\"sources\"]) < 2:\n            continue\n        if args.filter:\n\
    \            hay = f\"{key} {t['problem_id']}\".lower()\n            if not any(f.lower()\
    \ in hay for f in args.filter):\n                continue\n        if not any(lang\
    \ in t[\"sources\"] for lang in selected_langs):\n            continue\n     \
    \   run_keys.append(key)\n\n    if not run_keys:\n        print(\"No matching\
    \ submissions to benchmark.\", file=sys.stderr)\n        return 1\n\n    jobs\
    \ = max(1, args.jobs)\n    pin_cpu = (not args.no_pin) and bool(shutil.which(\"\
    taskset\"))\n    phys_cpus = detect_physical_cpus() if pin_cpu else []\n    pin_desc\
    \ = (\n        f\", pinned cores={phys_cpus[:jobs]}\" if pin_cpu and phys_cpus\
    \ else \"\"\n    )\n    print(\n        f\"Benchmarking {len(run_keys)} submission(s)\
    \ with languages: \"\n        f\"{', '.join(selected_langs)} (jobs={jobs}{pin_desc})\"\
    \n    )\n\n    prepared = []\n    for key in run_keys:\n        t = targets[key]\n\
    \        pid = t[\"problem_id\"]\n        pdir = problem_index.get(pid)\n    \
    \    if not pdir:\n            print(f\"SKIP {key}: problem '{pid}' not found\
    \ in {problems_dir}\")\n            continue\n        info, checker, cases = ensure_testcases(problems_dir,\
    \ pdir, pid)\n        if args.max_cases is not None:\n            cases = cases[:\
    \ args.max_cases]\n        timelimit = float(info.get(\"timelimit\", 5.0))\n \
    \       timeout_sec = (\n            args.timeout if args.timeout is not None\
    \ else max(15.0, timelimit * 2.0)\n        )\n        rec = merged_results[key]\n\
    \        rec[\"problem_title\"] = info.get(\"title\", pid)\n        rec[\"timelimit\"\
    ] = timelimit\n        prepared.append((key, t, checker, cases, timeout_sec))\n\
    \n    def report_target(idx, total, key, pid, lang_results):\n        print(f\"\
    [{idx}/{total}] {key} ({pid})\", flush=True)\n        for lang in selected_langs:\n\
    \            res = lang_results.get(lang)\n            if not res:\n         \
    \       continue\n            max_str = f\"{res['max_ms']:.2f}ms\" if res[\"max_ms\"\
    ] is not None else \"-\"\n            sum_str = f\"{res['sum_ms']:.2f}ms\" if\
    \ res[\"sum_ms\"] is not None else \"-\"\n            rss_str = f\"{res['max_rss_mb']:.1f}MB\"\
    \ if res[\"max_rss_mb\"] is not None else \"-\"\n            print(\n        \
    \        f\"    {lang:<5} {res['status']:<3} ({res['passed']}/{res['total']})\
    \ \"\n                f\"max={max_str:<10} sum={sum_str:<11} rss={rss_str}\",\n\
    \                flush=True,\n            )\n            if res.get(\"error\"\
    ):\n                print(f\"      -> {res['error'].splitlines()[0]}\", flush=True)\n\
    \n    total_prepared = len(prepared)\n    with tempfile.TemporaryDirectory(prefix=\"\
    lc-bench-build-\") as build_root_str:\n        build_root = Path(build_root_str)\n\
    \n        # Phase 1: Compile all binaries before timed execution to avoid compiler\
    \ CPU contention.\n        build_tasks = []\n        for idx, (key, t, _, _, _)\
    \ in enumerate(prepared):\n            for lang in selected_langs:\n         \
    \       src = t[\"sources\"].get(lang)\n                if not src:\n        \
    \            continue\n                bdir = build_root / f\"{idx:03d}_{lang}\"\
    \n                bdir.mkdir(parents=True, exist_ok=True)\n                build_tasks.append((key,\
    \ lang, src, bdir))\n\n        compiled = {}\n        if any(lang in (\"codon\"\
    , \"cpp\") for lang in selected_langs):\n            print(f\"Phase 1: Building\
    \ {len(build_tasks)} submission(s) ...\", flush=True)\n        if jobs == 1:\n\
    \            for key, lang, src, bdir in build_tasks:\n                compiled[(key,\
    \ lang)] = (bdir, build_submission(lang, src, bdir))\n        else:\n        \
    \    with ThreadPoolExecutor(max_workers=jobs) as executor:\n                futs\
    \ = {\n                    executor.submit(build_submission, lang, src, bdir):\
    \ (key, lang, bdir)\n                    for key, lang, src, bdir in build_tasks\n\
    \                }\n                for fut in as_completed(futs):\n         \
    \           key, lang, bdir = futs[fut]\n                    compiled[(key, lang)]\
    \ = (bdir, fut.result())\n\n        # Phase 2: Execute testcases with each worker\
    \ pinned to 1 dedicated physical CPU core.\n        print(\"Phase 2: Running benchmarks\
    \ ...\", flush=True)\n        cpu_pool = Queue()\n        if pin_cpu and phys_cpus:\n\
    \            for i in range(jobs):\n                cpu_pool.put(phys_cpus[i %\
    \ len(phys_cpus)])\n        else:\n            for _ in range(jobs):\n       \
    \         cpu_pool.put(None)\n\n        def run_target(item):\n            key,\
    \ t, checker, cases, timeout_sec = item\n            cpu_id = cpu_pool.get()\n\
    \            try:\n                lang_results = {}\n                for lang\
    \ in selected_langs:\n                    src = t[\"sources\"].get(lang)\n   \
    \                 if not src:\n                        continue\n            \
    \        bdir, build_res = compiled[(key, lang)]\n                    lang_results[lang]\
    \ = run_built_language(\n                        src, build_res, cases, checker,\
    \ timeout_sec, bdir, cpu_id=cpu_id\n                    )\n                return\
    \ key, t[\"problem_id\"], lang_results\n            finally:\n               \
    \ cpu_pool.put(cpu_id)\n\n        if jobs == 1:\n            for idx, item in\
    \ enumerate(prepared, 1):\n                key, pid, lang_results = run_target(item)\n\
    \                merged_results[key][\"langs\"].update(lang_results)\n       \
    \         report_target(idx, total_prepared, key, pid, lang_results)\n       \
    \ else:\n            with ThreadPoolExecutor(max_workers=jobs) as executor:\n\
    \                futures = [executor.submit(run_target, item) for item in prepared]\n\
    \                for idx, fut in enumerate(as_completed(futures), 1):\n      \
    \              key, pid, lang_results = fut.result()\n                    merged_results[key][\"\
    langs\"].update(lang_results)\n                    report_target(idx, total_prepared,\
    \ key, pid, lang_results)\n\n    payload = {\n        \"meta\": collect_meta(pin_cpu=pin_cpu),\n\
    \        \"results\": merged_results,\n    }\n    RESULTS_DIR.mkdir(parents=True,\
    \ exist_ok=True)\n    RESULTS_JSON.write_text(\n        json.dumps(payload, ensure_ascii=False,\
    \ indent=2) + \"\\n\", encoding=\"utf-8\"\n    )\n    md_path, html_path = bench_render.render_all(RESULTS_JSON,\
    \ RESULTS_MD, RESULTS_HTML)\n    print(f\"\\nSaved results:\")\n    print(f\"\
    \  JSON: {RESULTS_JSON.relative_to(REPO_ROOT)}\")\n    print(f\"  MD  : {md_path.relative_to(REPO_ROOT)}\"\
    )\n    print(f\"  HTML: {html_path.relative_to(REPO_ROOT)}\")\n\n    return 0\n\
    \n\nif __name__ == \"__main__\":\n    sys.exit(main())\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/benchmark/run.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/benchmark/run.py
layout: document
redirect_from:
- /library/library-checker-submitcode/benchmark/run.py
- /library/library-checker-submitcode/benchmark/run.py.html
title: library-checker-submitcode/benchmark/run.py
---
