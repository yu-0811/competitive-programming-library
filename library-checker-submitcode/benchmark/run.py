"""Run local benchmarks across PyPy, Codon, and C++ on Library Checker official cases."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import platform
from queue import Queue
import re
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
from datetime import datetime
from pathlib import Path

BENCH_DIR = Path(__file__).resolve().parent
SUBMIT_DIR = BENCH_DIR.parent
REPO_ROOT = SUBMIT_DIR.parent
RESULTS_DIR = BENCH_DIR / "results"
RESULTS_JSON = RESULTS_DIR / "latest.json"
RESULTS_MD = RESULTS_DIR / "benchmark.md"
RESULTS_HTML = RESULTS_DIR / "index.html"
DEFAULT_CACHE_DIR = Path.home() / ".cache" / "library-checker-benchmark" / "library-checker-problems"
PROBLEMS_REPO_URL = "https://github.com/yosupo06/library-checker-problems.git"

PY_PROBLEM_RE = re.compile(
    r"^# (?:verification-helper: PROBLEM|problem:) (https://judge\.yosupo\.jp/problem/(\w+))$",
    re.MULTILINE,
)
CPP_PROBLEM_RE = re.compile(
    r"^//\s*problem:\s*(https://judge\.yosupo\.jp/problem/(\w+))$",
    re.MULTILINE,
)
INCLUDE_RE = re.compile(r"^# include: (.+)$", re.MULTILINE)
CPP_INCLUDE_RE = re.compile(
    r'^#include\s+"algorithm_library/cpp-from-py/([^"]+)"', re.MULTILINE
)
VALID_LANGS = ("pypy", "codon", "cpp")

sys.path.insert(0, str(BENCH_DIR))
import render as bench_render  # noqa: E402


def get_cpu_name():
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.exists():
        for line in cpuinfo.read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    return platform.processor() or platform.machine()


def get_tool_version(cmd):
    if not shutil.which(cmd[0]):
        return None
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        out = (proc.stdout or proc.stderr).strip().splitlines()
        return out[0] if out else None
    except Exception:
        return None


def detect_physical_cpus():
    """Return one logical CPU ID per physical core (ascending order)."""
    try:
        allowed = sorted(os.sched_getaffinity(0))
    except AttributeError:
        allowed = list(range(os.cpu_count() or 1))
    seen = set()
    phys = []
    for cpu in allowed:
        topo = Path(f"/sys/devices/system/cpu/cpu{cpu}/topology")
        core_file = topo / "core_id"
        pkg_file = topo / "physical_package_id"
        if core_file.exists():
            key = (
                pkg_file.read_text(encoding="utf-8").strip()
                if pkg_file.exists()
                else "0",
                core_file.read_text(encoding="utf-8").strip(),
            )
            if key in seen:
                continue
            seen.add(key)
        phys.append(cpu)
    return phys or allowed


def collect_meta(pin_cpu=True):
    return {
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu": get_cpu_name(),
        "os": f"{platform.system()} {platform.release()} ({platform.machine()})",
        "judge_profile": "AtCoder 2025/10 (1-CPU pinned via taskset)"
        if pin_cpu and shutil.which("taskset")
        else "AtCoder 2025/10",
        "commands": {
            "pypy": "pypy3 -X int_max_str_digits=0 Main.py",
            "codon": "codon build --release -o a.out Main.py && ./a.out",
            "cpp": "g++ -std=gnu++23 -O2 -DONLINE_JUDGE -DATCODER -o a.out Main.cpp && ./a.out",
        },
        "languages": {
            "pypy": get_tool_version(["pypy3", "--version"]),
            "codon": get_tool_version(["codon", "--version"]),
            "cpp": get_tool_version(["g++", "--version"]),
        },
    }


def expand_codon_source(source_path):
    """Expand template.py and # include: directives for Codon."""
    included = set()

    def expand(path):
        path = path.resolve()
        if path in included:
            return ""
        included.add(path)
        content = path.read_text(encoding="utf-8").rstrip()
        return "\n".join(
            [
                f"# BEGIN LIBRARY: {path.relative_to(REPO_ROOT).as_posix()}",
                content,
                "# END LIBRARY",
            ]
        )

    def include(match):
        rel = match.group(1).strip()
        return expand(REPO_ROOT / rel)

    template = (REPO_ROOT / "algorithm_library" / "codon" / "template.py").read_text(
        encoding="utf-8"
    ).rstrip()
    body = INCLUDE_RE.sub(include, source_path.read_text(encoding="utf-8")).rstrip()
    return f"{template}\n\n{body}\n"


def extract_libraries(category, name):
    """Extract deduplicated library names used by <category>/<name>."""
    libs = []
    pypy_src = SUBMIT_DIR / "pypy" / "src" / category / f"{name}.py"
    if pypy_src.exists():
        for raw in INCLUDE_RE.findall(pypy_src.read_text(encoding="utf-8")):
            stem = Path(raw.strip().partition(":")[0]).stem
            if stem not in libs:
                libs.append(stem)
        if libs:
            return libs

    codon_src = SUBMIT_DIR / "codon" / category / f"{name}.py"
    if codon_src.exists():
        for raw in INCLUDE_RE.findall(codon_src.read_text(encoding="utf-8")):
            stem = Path(raw.strip().partition(":")[0]).stem
            if stem not in libs:
                libs.append(stem)
        if libs:
            return libs

    cpp_src = SUBMIT_DIR / "cpp-from-py" / category / f"{name}.cpp"
    if cpp_src.exists():
        for raw in CPP_INCLUDE_RE.findall(cpp_src.read_text(encoding="utf-8")):
            stem = Path(raw.strip()).stem
            if stem not in libs:
                libs.append(stem)
    return libs


def discover_targets():
    """Discover all benchmarkable submissions grouped by <category>/<name>."""
    targets = {}

    def ensure_entry(key, category, name, problem_url, problem_id):
        if key not in targets:
            targets[key] = {
                "category": category,
                "name": name,
                "libraries": extract_libraries(category, name),
                "problem_url": problem_url,
                "problem_id": problem_id,
                "sources": {},
            }
        return targets[key]

    # 1. Existing PyPy submissions (pypy/<category>/<name>.test.py)
    pypy_root = SUBMIT_DIR / "pypy"
    if pypy_root.exists():
        for test_py in sorted(pypy_root.rglob("*.test.py")):
            rel = test_py.relative_to(pypy_root)
            if len(rel.parts) < 2:
                continue
            category = rel.parts[0]
            name = test_py.name[: -len(".test.py")]
            key = f"{category}/{name}"
            m = PY_PROBLEM_RE.search(test_py.read_text(encoding="utf-8"))
            if not m:
                continue
            entry = ensure_entry(key, category, name, m.group(1), m.group(2))
            entry["sources"]["pypy"] = test_py

    # 2. Codon submissions (codon/<category>/<name>.py)
    codon_root = SUBMIT_DIR / "codon"
    if codon_root.exists():
        for src in sorted(codon_root.rglob("*.py")):
            rel = src.relative_to(codon_root)
            if len(rel.parts) < 2:
                continue
            category = rel.parts[0]
            name = src.stem
            key = f"{category}/{name}"
            m = PY_PROBLEM_RE.search(src.read_text(encoding="utf-8"))
            if not m:
                continue
            entry = ensure_entry(key, category, name, m.group(1), m.group(2))
            entry["sources"]["codon"] = src

    # 3. C++ submissions (cpp-from-py/<category>/<name>.cpp)
    cpp_root = SUBMIT_DIR / "cpp-from-py"
    if cpp_root.exists():
        for src in sorted(cpp_root.rglob("*.cpp")):
            rel = src.relative_to(cpp_root)
            if len(rel.parts) < 2:
                continue
            category = rel.parts[0]
            name = src.stem
            key = f"{category}/{name}"
            m = CPP_PROBLEM_RE.search(src.read_text(encoding="utf-8"))
            if not m:
                continue
            entry = ensure_entry(key, category, name, m.group(1), m.group(2))
            entry["sources"]["cpp"] = src

    return targets


def resolve_problems_dir(cli_path):
    if cli_path:
        path = Path(cli_path).expanduser().resolve()
        if not (path / "generate.py").exists():
            raise FileNotFoundError(f"generate.py not found in {path}")
        return path

    env_path = os.environ.get("LIBRARY_CHECKER_PROBLEMS_DIR")
    if env_path:
        path = Path(env_path).expanduser().resolve()
        if (path / "generate.py").exists():
            return path

    if (DEFAULT_CACHE_DIR / "generate.py").exists():
        return DEFAULT_CACHE_DIR

    # Clone into user cache directory
    print(f"Cloning library-checker-problems into {DEFAULT_CACHE_DIR} ...")
    DEFAULT_CACHE_DIR.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["git", "clone", "--depth", "1", PROBLEMS_REPO_URL, str(DEFAULT_CACHE_DIR)],
        check=True,
    )
    return DEFAULT_CACHE_DIR


def index_problem_dirs(problems_dir):
    mapping = {}
    for info_toml in problems_dir.glob("*/*/info.toml"):
        mapping[info_toml.parent.name] = info_toml.parent
    return mapping


def ensure_testcases(problems_dir, problem_dir, problem_id):
    in_dir = problem_dir / "in"
    out_dir = problem_dir / "out"
    checker = problem_dir / "checker"
    has_cases = (
        in_dir.exists()
        and out_dir.exists()
        and checker.exists()
        and any(in_dir.glob("*.in"))
        and any(out_dir.glob("*.out"))
    )
    if not has_cases:
        print(f"  Generating official testcases for {problem_id} ...")
        subprocess.run(
            [sys.executable, str(problems_dir / "generate.py"), "-p", problem_id],
            cwd=str(problems_dir),
            check=True,
        )

    info = tomllib.loads((problem_dir / "info.toml").read_text(encoding="utf-8"))
    cases = []
    for in_file in sorted(in_dir.glob("*.in")):
        out_file = out_dir / f"{in_file.stem}.out"
        if out_file.exists():
            cases.append((in_file.stem, in_file, out_file))
    return info, checker, cases


def build_submission(lang, source_path, build_dir):
    """Prepare command list (AtCoder 2025/10 spec) and return (cmd, compile_ms, error)."""
    if lang == "pypy":
        if not shutil.which("pypy3"):
            return None, None, "pypy3 not found in PATH"
        return ["pypy3", "-X", "int_max_str_digits=0", str(source_path)], None, None

    if lang == "codon":
        if not shutil.which("codon"):
            return None, None, "codon not found in PATH"
        expanded = build_dir / f"{source_path.stem}_codon.py"
        binary = build_dir / f"{source_path.stem}_codon.out"
        expanded.write_text(expand_codon_source(source_path), encoding="utf-8")
        t0 = time.perf_counter()
        proc = subprocess.run(
            ["codon", "build", "--release", "-o", str(binary), str(expanded)],
            capture_output=True,
            text=True,
        )
        compile_ms = (time.perf_counter() - t0) * 1000.0
        if proc.returncode != 0:
            err = (proc.stderr or proc.stdout).strip()[-2000:]
            return None, round(compile_ms, 2), err
        return [str(binary)], round(compile_ms, 2), None

    if lang == "cpp":
        if not shutil.which("g++"):
            return None, None, "g++ not found in PATH"
        binary = build_dir / f"{source_path.stem}_cpp.out"
        t0 = time.perf_counter()
        proc = subprocess.run(
            [
                "g++",
                "-std=gnu++23",
                "-O2",
                "-DONLINE_JUDGE",
                "-DATCODER",
                "-I",
                str(REPO_ROOT),
                "-o",
                str(binary),
                str(source_path),
            ],
            capture_output=True,
            text=True,
        )
        compile_ms = (time.perf_counter() - t0) * 1000.0
        if proc.returncode != 0:
            err = (proc.stderr or proc.stdout).strip()[-2000:]
            return None, round(compile_ms, 2), err
        return [str(binary)], round(compile_ms, 2), None

    raise ValueError(f"Unsupported language: {lang}")


def run_single_case(cmd, in_file, expected_file, checker, timeout_sec, tmp_dir, cpu_id=None):
    out_file = tmp_dir / "actual.out"
    rss_file = tmp_dir / "rss.txt"
    has_gnu_time = Path("/usr/bin/time").exists()
    exec_cmd = (
        ["/usr/bin/time", "-f", "%M", "-o", str(rss_file), *cmd]
        if has_gnu_time
        else list(cmd)
    )
    if cpu_id is not None and shutil.which("taskset"):
        exec_cmd = ["taskset", "-c", str(cpu_id), *exec_cmd]

    rss_kb = None
    t0 = time.perf_counter()
    try:
        with in_file.open("rb") as fin, out_file.open("wb") as fout:
            proc = subprocess.run(
                exec_cmd,
                stdin=fin,
                stdout=fout,
                stderr=subprocess.PIPE,
                timeout=timeout_sec,
            )
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
    except subprocess.TimeoutExpired:
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return {
            "status": "TLE",
            "time_ms": round(elapsed_ms, 2),
            "rss_kb": None,
            "error": f"Timed out after {timeout_sec:.1f}s",
        }

    if has_gnu_time and rss_file.exists():
        raw = rss_file.read_text(encoding="utf-8", errors="ignore").strip().splitlines()
        for line in reversed(raw):
            if line.strip().isdigit():
                rss_kb = int(line.strip())
                break

    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="ignore").strip()[-1000:]
        return {
            "status": "RE",
            "time_ms": round(elapsed_ms, 2),
            "rss_kb": rss_kb,
            "error": f"Exit code {proc.returncode}" + (f": {err}" if err else ""),
        }

    chk = subprocess.run(
        [str(checker), str(in_file), str(out_file), str(expected_file)],
        capture_output=True,
        text=True,
    )
    if chk.returncode != 0:
        msg = (chk.stderr or chk.stdout).strip()[-500:]
        return {
            "status": "WA",
            "time_ms": round(elapsed_ms, 2),
            "rss_kb": rss_kb,
            "error": msg or "Wrong Answer",
        }

    return {
        "status": "AC",
        "time_ms": round(elapsed_ms, 2),
        "rss_kb": rss_kb,
    }


def run_built_language(source_path, build_result, cases, checker, timeout_sec, tmp_dir, cpu_id=None):
    rel_src = source_path.relative_to(REPO_ROOT).as_posix()
    cmd, compile_ms, build_err = build_result
    if build_err is not None:
        return {
            "status": "CE",
            "source": rel_src,
            "compile_ms": compile_ms,
            "passed": 0,
            "total": len(cases),
            "max_ms": None,
            "sum_ms": None,
            "avg_ms": None,
            "max_rss_mb": None,
            "error": build_err,
            "cases": [],
        }

    case_results = []
    overall_status = "AC"
    first_error = None
    passed = 0
    for cname, in_file, out_file in cases:
        res = run_single_case(
            cmd, in_file, out_file, checker, timeout_sec, tmp_dir, cpu_id=cpu_id
        )
        entry = {
            "name": cname,
            "status": res["status"],
            "time_ms": res["time_ms"],
            "rss_mb": round(res["rss_kb"] / 1024.0, 2)
            if res["rss_kb"] is not None
            else None,
        }
        case_results.append(entry)
        if res["status"] == "AC":
            passed += 1
        else:
            if overall_status == "AC":
                overall_status = res["status"]
                first_error = f"[{cname}] {res.get('error', res['status'])}"

    times = [c["time_ms"] for c in case_results if c["time_ms"] is not None]
    rss_vals = [c["rss_mb"] for c in case_results if c["rss_mb"] is not None]
    return {
        "status": overall_status,
        "source": rel_src,
        "compile_ms": compile_ms,
        "passed": passed,
        "total": len(cases),
        "max_ms": round(max(times), 2) if times else None,
        "sum_ms": round(sum(times), 2) if times else None,
        "avg_ms": round(sum(times) / len(times), 2) if times else None,
        "max_rss_mb": round(max(rss_vals), 2) if rss_vals else None,
        "error": first_error,
        "cases": case_results,
    }


def benchmark_language(lang, source_path, cases, checker, timeout_sec, cpu_id=None):
    with tempfile.TemporaryDirectory(prefix=f"lc-bench-{lang}-") as tmp:
        tmp_dir = Path(tmp)
        build_result = build_submission(lang, source_path, tmp_dir)
        return run_built_language(
            source_path, build_result, cases, checker, timeout_sec, tmp_dir, cpu_id=cpu_id
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--filter",
        action="append",
        default=[],
        help="substring filter on <category>/<name> or problem_id (repeatable)",
    )
    parser.add_argument(
        "--only-multi",
        action="store_true",
        help="run only submissions that have 2 or more languages",
    )
    parser.add_argument(
        "--langs",
        default="pypy,codon,cpp",
        help="comma-separated list of languages to run (default: pypy,codon,cpp)",
    )
    parser.add_argument(
        "--problems-dir",
        type=Path,
        default=None,
        help="path to local library-checker-problems checkout",
    )
    parser.add_argument(
        "--max-cases",
        type=int,
        default=None,
        help="limit number of testcases per problem (for quick checks)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=None,
        help="per-case timeout in seconds (default: max(15, timelimit * 2))",
    )
    parser.add_argument(
        "--replace",
        action="store_true",
        help="replace existing latest.json instead of merging",
    )
    parser.add_argument(
        "-j",
        "--jobs",
        type=int,
        default=4,
        help="number of parallel workers across submissions (default: 4)",
    )
    parser.add_argument(
        "--no-pin",
        action="store_true",
        help="disable 1-CPU pinning via taskset (default: pin each worker to 1 physical core)",
    )
    args = parser.parse_args()

    selected_langs = [x.strip() for x in args.langs.split(",") if x.strip()]
    for lang in selected_langs:
        if lang not in VALID_LANGS:
            print(f"Unknown language: {lang} (choose from {VALID_LANGS})", file=sys.stderr)
            return 1

    targets = discover_targets()
    problems_dir = resolve_problems_dir(args.problems_dir)
    problem_index = index_problem_dirs(problems_dir)

    # Load existing results for merge
    existing = {}
    if RESULTS_JSON.exists() and not args.replace:
        try:
            existing = json.loads(RESULTS_JSON.read_text(encoding="utf-8")).get(
                "results", {}
            )
        except Exception:
            existing = {}

    # Seed metadata for all known targets so dashboard shows full catalog
    merged_results = {}
    for key, t in sorted(targets.items()):
        prev = existing.get(key, {})
        merged_results[key] = {
            "category": t["category"],
            "name": t["name"],
            "libraries": t["libraries"],
            "problem_id": t["problem_id"],
            "problem_url": t["problem_url"],
            "problem_title": prev.get("problem_title") or t["problem_id"],
            "timelimit": prev.get("timelimit"),
            "langs": dict(prev.get("langs", {})),
        }

    # Filter which targets to run now
    run_keys = []
    for key, t in sorted(targets.items()):
        if args.only_multi and len(t["sources"]) < 2:
            continue
        if args.filter:
            hay = f"{key} {t['problem_id']}".lower()
            if not any(f.lower() in hay for f in args.filter):
                continue
        if not any(lang in t["sources"] for lang in selected_langs):
            continue
        run_keys.append(key)

    if not run_keys:
        print("No matching submissions to benchmark.", file=sys.stderr)
        return 1

    jobs = max(1, args.jobs)
    pin_cpu = (not args.no_pin) and bool(shutil.which("taskset"))
    phys_cpus = detect_physical_cpus() if pin_cpu else []
    pin_desc = (
        f", pinned cores={phys_cpus[:jobs]}" if pin_cpu and phys_cpus else ""
    )
    print(
        f"Benchmarking {len(run_keys)} submission(s) with languages: "
        f"{', '.join(selected_langs)} (jobs={jobs}{pin_desc})"
    )

    prepared = []
    for key in run_keys:
        t = targets[key]
        pid = t["problem_id"]
        pdir = problem_index.get(pid)
        if not pdir:
            print(f"SKIP {key}: problem '{pid}' not found in {problems_dir}")
            continue
        info, checker, cases = ensure_testcases(problems_dir, pdir, pid)
        if args.max_cases is not None:
            cases = cases[: args.max_cases]
        timelimit = float(info.get("timelimit", 5.0))
        timeout_sec = (
            args.timeout if args.timeout is not None else max(15.0, timelimit * 2.0)
        )
        rec = merged_results[key]
        rec["problem_title"] = info.get("title", pid)
        rec["timelimit"] = timelimit
        prepared.append((key, t, checker, cases, timeout_sec))

    def report_target(idx, total, key, pid, lang_results):
        print(f"[{idx}/{total}] {key} ({pid})", flush=True)
        for lang in selected_langs:
            res = lang_results.get(lang)
            if not res:
                continue
            max_str = f"{res['max_ms']:.2f}ms" if res["max_ms"] is not None else "-"
            sum_str = f"{res['sum_ms']:.2f}ms" if res["sum_ms"] is not None else "-"
            rss_str = f"{res['max_rss_mb']:.1f}MB" if res["max_rss_mb"] is not None else "-"
            print(
                f"    {lang:<5} {res['status']:<3} ({res['passed']}/{res['total']}) "
                f"max={max_str:<10} sum={sum_str:<11} rss={rss_str}",
                flush=True,
            )
            if res.get("error"):
                print(f"      -> {res['error'].splitlines()[0]}", flush=True)

    total_prepared = len(prepared)
    with tempfile.TemporaryDirectory(prefix="lc-bench-build-") as build_root_str:
        build_root = Path(build_root_str)

        # Phase 1: Compile all binaries before timed execution to avoid compiler CPU contention.
        build_tasks = []
        for idx, (key, t, _, _, _) in enumerate(prepared):
            for lang in selected_langs:
                src = t["sources"].get(lang)
                if not src:
                    continue
                bdir = build_root / f"{idx:03d}_{lang}"
                bdir.mkdir(parents=True, exist_ok=True)
                build_tasks.append((key, lang, src, bdir))

        compiled = {}
        if any(lang in ("codon", "cpp") for lang in selected_langs):
            print(f"Phase 1: Building {len(build_tasks)} submission(s) ...", flush=True)
        if jobs == 1:
            for key, lang, src, bdir in build_tasks:
                compiled[(key, lang)] = (bdir, build_submission(lang, src, bdir))
        else:
            with ThreadPoolExecutor(max_workers=jobs) as executor:
                futs = {
                    executor.submit(build_submission, lang, src, bdir): (key, lang, bdir)
                    for key, lang, src, bdir in build_tasks
                }
                for fut in as_completed(futs):
                    key, lang, bdir = futs[fut]
                    compiled[(key, lang)] = (bdir, fut.result())

        # Phase 2: Execute testcases with each worker pinned to 1 dedicated physical CPU core.
        print("Phase 2: Running benchmarks ...", flush=True)
        cpu_pool = Queue()
        if pin_cpu and phys_cpus:
            for i in range(jobs):
                cpu_pool.put(phys_cpus[i % len(phys_cpus)])
        else:
            for _ in range(jobs):
                cpu_pool.put(None)

        def run_target(item):
            key, t, checker, cases, timeout_sec = item
            cpu_id = cpu_pool.get()
            try:
                lang_results = {}
                for lang in selected_langs:
                    src = t["sources"].get(lang)
                    if not src:
                        continue
                    bdir, build_res = compiled[(key, lang)]
                    lang_results[lang] = run_built_language(
                        src, build_res, cases, checker, timeout_sec, bdir, cpu_id=cpu_id
                    )
                return key, t["problem_id"], lang_results
            finally:
                cpu_pool.put(cpu_id)

        if jobs == 1:
            for idx, item in enumerate(prepared, 1):
                key, pid, lang_results = run_target(item)
                merged_results[key]["langs"].update(lang_results)
                report_target(idx, total_prepared, key, pid, lang_results)
        else:
            with ThreadPoolExecutor(max_workers=jobs) as executor:
                futures = [executor.submit(run_target, item) for item in prepared]
                for idx, fut in enumerate(as_completed(futures), 1):
                    key, pid, lang_results = fut.result()
                    merged_results[key]["langs"].update(lang_results)
                    report_target(idx, total_prepared, key, pid, lang_results)

    payload = {
        "meta": collect_meta(pin_cpu=pin_cpu),
        "results": merged_results,
    }
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_JSON.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    md_path, html_path = bench_render.render_all(RESULTS_JSON, RESULTS_MD, RESULTS_HTML)
    print(f"\nSaved results:")
    print(f"  JSON: {RESULTS_JSON.relative_to(REPO_ROOT)}")
    print(f"  MD  : {md_path.relative_to(REPO_ROOT)}")
    print(f"  HTML: {html_path.relative_to(REPO_ROOT)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
