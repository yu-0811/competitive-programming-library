"""Render benchmark results (JSON) into Markdown table and standalone HTML dashboard."""

import argparse
import html
import json
import math
import sys
from pathlib import Path

BENCH_DIR = Path(__file__).resolve().parent
DEFAULT_JSON = BENCH_DIR / "results" / "latest.json"
DEFAULT_MD = BENCH_DIR / "results" / "benchmark.md"
DEFAULT_HTML = BENCH_DIR / "results" / "index.html"
LANG_ORDER = ["pypy", "codon", "cpp"]
LANG_LABELS = {
    "pypy": "PyPy",
    "codon": "Codon",
    "cpp": "C++",
}


def fmt_ms(value):
    if value is None:
        return "-"
    if value >= 100:
        return f"{value:.0f} ms"
    if value >= 10:
        return f"{value:.1f} ms"
    return f"{value:.2f} ms"


def fmt_ratio(base, target):
    if base is None or target is None or target <= 0:
        return "-"
    ratio = base / target
    if ratio >= 10:
        return f"{ratio:.1f}x"
    return f"{ratio:.2f}x"


def geomean(values):
    valid = [v for v in values if v is not None and v > 0]
    if not valid:
        return None
    return math.exp(sum(math.log(v) for v in valid) / len(valid))


def fmt_cell(entry):
    if not entry:
        return "-"
    status = entry.get("status", "UNKNOWN")
    if status == "CE":
        return "CE"
    max_ms = entry.get("max_ms")
    sum_ms = entry.get("sum_ms")
    passed = entry.get("passed", 0)
    total = entry.get("total", 0)
    base = f"{fmt_ms(max_ms)} / {fmt_ms(sum_ms)}"
    if status != "AC":
        return f"**{status}** ({passed}/{total}, {base})"
    return base


def fmt_libraries_md(libs):
    if not libs:
        return "-"
    return " + ".join(f"`{lib}`" for lib in libs)


def render_markdown(data):
    meta = data.get("meta", {})
    results = data.get("results", {})
    langs = meta.get("languages", {})
    commands = meta.get("commands", {})
    lines = [
        "# Library Checker ローカルベンチマーク結果",
        "",
        f"- 更新日時: `{meta.get('updated_at', '-')}`",
        f"- CPU: `{meta.get('cpu', '-')}`",
        f"- OS: `{meta.get('os', '-')}`",
    ]
    if meta.get("judge_profile"):
        lines.append(f"- 計測条件: `{meta['judge_profile']}`")
    for lang in LANG_ORDER:
        info = langs.get(lang)
        cmd = commands.get(lang)
        if info and cmd:
            lines.append(f"- {LANG_LABELS[lang]}: `{info}` (`{cmd}`)")
        elif info:
            lines.append(f"- {LANG_LABELS[lang]}: `{info}`")

    # Summary statistics
    measured_entries = [item for item in results.values() if item.get("langs")]
    multi_entries = [
        item for item in measured_entries if len(item.get("langs", {})) >= 2
    ]
    codon_ratios = []
    cpp_ratios = []
    for item in measured_entries:
        lmap = item.get("langs", {})
        py = lmap.get("pypy")
        cd = lmap.get("codon")
        cp = lmap.get("cpp")
        if py and py.get("status") == "AC":
            if cd and cd.get("status") == "AC" and cd.get("max_ms"):
                codon_ratios.append(py["max_ms"] / cd["max_ms"])
            if cp and cp.get("status") == "AC" and cp.get("max_ms"):
                cpp_ratios.append(py["max_ms"] / cp["max_ms"])

    lines.extend(
        [
            "",
            "## サマリー",
            "",
            f"- 計測済み提出コード: **{len(measured_entries)}** 件（複数言語比較: **{len(multi_entries)}** 件）",
            f"- PyPy 比 高速化倍率（Max 時間の幾何平均）: Codon **{fmt_ratio(geomean(codon_ratios), 1.0)}** / C++ **{fmt_ratio(geomean(cpp_ratios), 1.0)}**",
            "",
            "## 速度比較表（Max / Sum）",
            "",
            "| カテゴリ | 提出コード | ライブラリ | 問題 | PyPy (Max / Sum) | Codon (Max / Sum) | C++ (Max / Sum) | Codon倍率 (vs PyPy) | C++倍率 (vs PyPy) |",
            "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |",
        ]
    )

    for key in sorted(results.keys()):
        item = results[key]
        lmap = item.get("langs", {})
        if not lmap:
            continue
        category = item.get("category", "-")
        name = item.get("name", key)
        libraries = fmt_libraries_md(item.get("libraries", []))
        problem_id = item.get("problem_id", "")
        problem_title = item.get("problem_title") or problem_id
        problem_url = item.get("problem_url", "")
        problem_link = (
            f"[{problem_title}]({problem_url})" if problem_url else problem_title
        )
        py = lmap.get("pypy")
        cd = lmap.get("codon")
        cp = lmap.get("cpp")
        py_max = py.get("max_ms") if py and py.get("status") == "AC" else None
        cd_max = cd.get("max_ms") if cd and cd.get("status") == "AC" else None
        cp_max = cp.get("max_ms") if cp and cp.get("status") == "AC" else None
        lines.append(
            f"| `{category}` | `{name}` | {libraries} | {problem_link} | "
            f"{fmt_cell(py)} | {fmt_cell(cd)} | {fmt_cell(cp)} | "
            f"{fmt_ratio(py_max, cd_max)} | {fmt_ratio(py_max, cp_max)} |"
        )

    lines.append("")
    return "\n".join(lines)


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Library Checker Local Benchmark</title>
<style>
  :root {
    --bg: #f6f8fb;
    --surface: #ffffff;
    --surface-alt: #f0f4f8;
    --border: #dce3ec;
    --text: #162032;
    --muted: #5a6a82;
    --pypy: #d97706;
    --pypy-bg: #fef3c7;
    --codon: #2563eb;
    --codon-bg: #dbeafe;
    --cpp: #059669;
    --cpp-bg: #d1fae5;
    --bad: #dc2626;
    --bad-bg: #fee2e2;
    --accent: #1d4ed8;
    --shadow: 0 1px 3px rgba(15, 23, 42, 0.06), 0 1px 2px rgba(15, 23, 42, 0.04);
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Hiragino Sans", "Noto Sans JP", sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.5;
  }
  .container {
    max-width: 1360px;
    margin: 0 auto;
    padding: 24px 20px 48px;
  }
  header {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: flex-end;
    gap: 12px;
    margin-bottom: 20px;
  }
  h1 {
    margin: 0;
    font-size: 1.55rem;
    letter-spacing: -0.02em;
  }
  .subtitle {
    margin: 4px 0 0;
    color: var(--muted);
    font-size: 0.9rem;
  }
  .env-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
  }
  .pill {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 999px;
    padding: 4px 11px;
    font-size: 0.78rem;
    color: var(--muted);
    box-shadow: var(--shadow);
  }
  .pill strong { color: var(--text); font-weight: 600; }
  .cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 12px;
    margin-bottom: 18px;
  }
  .card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px 16px;
    box-shadow: var(--shadow);
  }
  .card-label {
    font-size: 0.78rem;
    color: var(--muted);
    margin-bottom: 4px;
  }
  .card-value {
    font-size: 1.45rem;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
  }
  .card-sub {
    font-size: 0.78rem;
    color: var(--muted);
    margin-top: 2px;
  }
  .controls {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px 16px;
    margin-bottom: 16px;
    box-shadow: var(--shadow);
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    align-items: center;
    justify-content: space-between;
  }
  .control-group {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    align-items: center;
  }
  input[type="search"] {
    padding: 7px 12px;
    border: 1px solid var(--border);
    border-radius: 8px;
    font-size: 0.88rem;
    min-width: 240px;
    background: var(--bg);
    color: var(--text);
  }
  input[type="search"]:focus {
    outline: 2px solid rgba(37, 99, 235, 0.25);
    border-color: var(--accent);
  }
  .btn-group {
    display: inline-flex;
    background: var(--surface-alt);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 2px;
    gap: 2px;
  }
  .btn {
    border: none;
    background: transparent;
    color: var(--muted);
    padding: 5px 10px;
    border-radius: 6px;
    font-size: 0.82rem;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.12s ease;
  }
  .btn:hover { color: var(--text); }
  .btn.active {
    background: var(--surface);
    color: var(--text);
    box-shadow: 0 1px 2px rgba(15, 23, 42, 0.08);
    font-weight: 600;
  }
  .legend {
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
    font-size: 0.8rem;
    color: var(--muted);
    align-items: center;
  }
  .legend-note {
    font-size: 0.76rem;
    color: var(--muted);
  }
  .dot {
    display: inline-block;
    width: 9px;
    height: 9px;
    border-radius: 50%;
    margin-right: 5px;
  }
  .table-wrap {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
    box-shadow: var(--shadow);
  }
  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.88rem;
  }
  thead th {
    background: var(--surface-alt);
    color: var(--muted);
    font-weight: 600;
    text-align: left;
    padding: 10px 12px;
    border-bottom: 1px solid var(--border);
    cursor: pointer;
    user-select: none;
    white-space: nowrap;
  }
  thead th.num { text-align: right; }
  thead th:hover { color: var(--text); }
  thead th .sort-arrow { margin-left: 4px; opacity: 0.5; font-size: 0.72rem; }
  thead th.sorted .sort-arrow { opacity: 1; color: var(--accent); }
  tbody tr.main-row {
    border-bottom: 1px solid var(--border);
    cursor: pointer;
    transition: background 0.1s ease;
  }
  tbody tr.main-row:hover { background: #f8fafc; }
  tbody tr.main-row.expanded { background: #e8eef5; }
  td.fastest-cell-pypy {
    background: rgba(254, 243, 199, 0.75);
    box-shadow: inset 0 0 0 1px rgba(217, 119, 6, 0.25);
  }
  td.fastest-cell-codon {
    background: rgba(219, 234, 254, 0.75);
    box-shadow: inset 0 0 0 1px rgba(37, 99, 235, 0.25);
  }
  td.fastest-cell-cpp {
    background: rgba(209, 250, 229, 0.72);
    box-shadow: inset 0 0 0 1px rgba(5, 150, 105, 0.25);
  }
  td {
    padding: 10px 12px;
    vertical-align: middle;
  }
  td.num {
    text-align: right;
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
  }
  .cat-tag {
    display: inline-block;
    font-size: 0.72rem;
    padding: 2px 7px;
    border-radius: 6px;
    background: var(--surface-alt);
    color: var(--muted);
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  }
  .code-name {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-weight: 600;
    font-size: 0.84rem;
  }
  .prob-link {
    color: var(--accent);
    text-decoration: none;
  }
  .prob-link:hover { text-decoration: underline; }
  .metric-cell {
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 4px;
    min-width: 112px;
  }
  .metric-top {
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .fastest {
    font-weight: 700;
  }
  .fastest-pypy { color: #92400e; }
  .fastest-codon { color: #1e40af; }
  .fastest-cpp { color: #065f46; }
  .fastest-pill {
    font-size: 0.68rem;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 999px;
  }
  .fastest-pill-pypy { background: var(--pypy-bg); color: #92400e; }
  .fastest-pill-codon { background: var(--codon-bg); color: #1e40af; }
  .fastest-pill-cpp { background: var(--cpp-bg); color: #065f46; }
  .bar-track {
    width: 100%;
    height: 6px;
    background: #e9eef5;
    border-radius: 999px;
    overflow: hidden;
  }
  .bar-fill {
    height: 100%;
    border-radius: 999px;
  }
  .bar-pypy { background: var(--pypy); }
  .bar-codon { background: var(--codon); }
  .bar-cpp { background: var(--cpp); }
  .badge {
    font-size: 0.7rem;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 5px;
    letter-spacing: 0.02em;
  }
  .badge-ac { background: var(--cpp-bg); color: #065f46; }
  .badge-bad { background: var(--bad-bg); color: var(--bad); }
  .ratio-pill {
    display: inline-block;
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    font-variant-numeric: tabular-nums;
  }
  .ratio-codon { background: var(--codon-bg); color: #1e40af; }
  .ratio-cpp { background: var(--cpp-bg); color: #065f46; }
  .ratio-na { color: var(--muted); }
  tr.detail-row td {
    padding: 0;
    background: #fbfcfe;
    border-bottom: 1px solid var(--border);
  }
  .detail-box {
    padding: 16px 20px 20px;
  }
  .detail-header {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 14px;
  }
  .detail-lang-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 10px;
    margin-bottom: 16px;
  }
  .lang-card {
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 12px;
    background: var(--surface);
  }
  .lang-card h4 {
    margin: 0 0 6px;
    font-size: 0.88rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .lang-kv {
    display: grid;
    grid-template-columns: auto 1fr;
    gap: 2px 12px;
    font-size: 0.8rem;
  }
  .lang-kv span:nth-child(odd) { color: var(--muted); }
  .lang-kv span:nth-child(even) {
    text-align: right;
    font-variant-numeric: tabular-nums;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  }
  .case-table-wrap {
    max-height: 360px;
    overflow: auto;
    border: 1px solid var(--border);
    border-radius: 8px;
    background: var(--surface);
  }
  .case-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.8rem;
  }
  .case-table th {
    position: sticky;
    top: 0;
    background: var(--surface-alt);
    padding: 7px 10px;
    border-bottom: 1px solid var(--border);
    font-weight: 600;
    color: var(--muted);
  }
  .case-table td {
    padding: 6px 10px;
    border-bottom: 1px solid #eef2f6;
    font-variant-numeric: tabular-nums;
  }
  .case-table tr.worst-case { background: #fffbeb; }
  .empty {
    text-align: center;
    padding: 36px;
    color: var(--muted);
  }
  .error-pre {
    margin: 8px 0 0;
    padding: 8px;
    background: #fef2f2;
    border: 1px solid #fecaca;
    border-radius: 6px;
    font-size: 0.75rem;
    color: #991b1b;
    white-space: pre-wrap;
    max-height: 140px;
    overflow: auto;
  }
</style>
</head>
<body>
<div class="container">
  <header>
    <div>
      <h1>Library Checker Local Benchmark</h1>
      <p class="subtitle">PyPy / Codon / C++ の実行速度・メモリ比較ダッシュボード（行クリックでケース別詳細を表示）</p>
    </div>
    <div class="env-pills" id="env-pills"></div>
  </header>

  <section class="cards" id="summary-cards"></section>

  <section class="controls">
    <div class="control-group">
      <input type="search" id="search" placeholder="問題名・提出コード・ライブラリで検索...">
      <div class="btn-group" id="cat-buttons"></div>
    </div>
    <div class="control-group">
      <div class="btn-group" id="scope-buttons">
        <button class="btn active" data-scope="measured">計測済み</button>
        <button class="btn" data-scope="multi">複数言語のみ</button>
        <button class="btn" data-scope="all">全提出</button>
      </div>
      <div class="btn-group" id="metric-buttons">
        <button class="btn active" data-metric="max_ms">Max (ms)</button>
        <button class="btn" data-metric="sum_ms">Sum (ms)</button>
        <button class="btn" data-metric="avg_ms">Avg (ms)</button>
        <button class="btn" data-metric="max_rss_mb">Peak RSS (MB)</button>
      </div>
    </div>
  </section>

  <div class="legend" style="margin: 0 4px 10px;">
    <span><span class="dot" style="background:var(--pypy)"></span>PyPy</span>
    <span><span class="dot" style="background:var(--codon)"></span>Codon</span>
    <span><span class="dot" style="background:var(--cpp)"></span>C++</span>
    <span class="legend-note">セルの背景色 = 最速の AC 言語</span>
    <span style="margin-left:auto" id="row-count"></span>
  </div>

  <div class="table-wrap">
    <table>
      <thead>
        <tr>
          <th data-sort="category">カテゴリ<span class="sort-arrow"></span></th>
          <th data-sort="name">提出コード<span class="sort-arrow"></span></th>
          <th data-sort="libraries">ライブラリ<span class="sort-arrow"></span></th>
          <th data-sort="problem">問題<span class="sort-arrow"></span></th>
          <th class="num" data-sort="pypy">PyPy<span class="sort-arrow"></span></th>
          <th class="num" data-sort="codon">Codon<span class="sort-arrow"></span></th>
          <th class="num" data-sort="cpp">C++<span class="sort-arrow"></span></th>
          <th class="num" data-sort="ratio_codon">Codon倍率<span class="sort-arrow"></span></th>
          <th class="num" data-sort="ratio_cpp">C++倍率<span class="sort-arrow"></span></th>
        </tr>
      </thead>
      <tbody id="tbody"></tbody>
    </table>
  </div>
</div>

<script id="benchmark-data" type="application/json">__BENCHMARK_JSON__</script>
<script>
const DATA = JSON.parse(document.getElementById("benchmark-data").textContent);
const LANGS = ["pypy", "codon", "cpp"];
const LANG_NAMES = { pypy: "PyPy", codon: "Codon", cpp: "C++" };

const state = {
  search: "",
  category: "all",
  scope: "measured",
  metric: "max_ms",
  sortKey: "name",
  sortDir: 1,
  expanded: new Set(),
};

function fmtVal(val, metric) {
  if (val == null || Number.isNaN(val)) return "-";
  if (metric === "max_rss_mb") return `${val.toFixed(1)} MB`;
  if (val >= 100) return `${val.toFixed(0)} ms`;
  if (val >= 10) return `${val.toFixed(1)} ms`;
  return `${val.toFixed(2)} ms`;
}

function fmtRatio(base, target) {
  if (base == null || target == null || target <= 0) return null;
  return base / target;
}

function fmtRatioText(r) {
  if (r == null) return "-";
  return r >= 10 ? `${r.toFixed(1)}x` : `${r.toFixed(2)}x`;
}

function geomean(nums) {
  const valid = nums.filter(x => x != null && x > 0);
  if (!valid.length) return null;
  return Math.exp(valid.reduce((a, b) => a + Math.log(b), 0) / valid.length);
}

function getMetric(entry, metric) {
  if (!entry || entry.status === "CE") return null;
  return entry[metric] ?? null;
}

function escapeHtml(s) {
  return String(s ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function renderEnvAndSummary() {
  const meta = DATA.meta || {};
  const pills = [];
  if (meta.updated_at) pills.push(`<span class="pill">更新 <strong>${escapeHtml(meta.updated_at)}</strong></span>`);
  if (meta.cpu) pills.push(`<span class="pill">CPU <strong>${escapeHtml(meta.cpu)}</strong></span>`);
  for (const lang of LANGS) {
    if (meta.languages && meta.languages[lang]) {
      pills.push(`<span class="pill">${LANG_NAMES[lang]} <strong>${escapeHtml(meta.languages[lang])}</strong></span>`);
    }
  }
  document.getElementById("env-pills").innerHTML = pills.join("");

  const items = Object.values(DATA.results || {});
  const measured = items.filter(x => x.langs && Object.keys(x.langs).length > 0);
  const multi = measured.filter(x => Object.keys(x.langs).length >= 2);
  const codonRatios = [];
  const cppRatios = [];
  let acTotal = 0, runTotal = 0;

  for (const item of measured) {
    const l = item.langs || {};
    for (const lang of LANGS) {
      if (l[lang]) {
        runTotal++;
        if (l[lang].status === "AC") acTotal++;
      }
    }
    if (l.pypy?.status === "AC" && l.pypy.max_ms > 0) {
      if (l.codon?.status === "AC" && l.codon.max_ms > 0) codonRatios.push(l.pypy.max_ms / l.codon.max_ms);
      if (l.cpp?.status === "AC" && l.cpp.max_ms > 0) cppRatios.push(l.pypy.max_ms / l.cpp.max_ms);
    }
  }

  const cGeo = geomean(codonRatios);
  const cppGeo = geomean(cppRatios);
  document.getElementById("summary-cards").innerHTML = `
    <div class="card">
      <div class="card-label">計測済み提出コード</div>
      <div class="card-value">${measured.length} <span style="font-size:0.95rem;color:var(--muted);font-weight:500">/ ${items.length}</span></div>
      <div class="card-sub">複数言語比較: ${multi.length} 件</div>
    </div>
    <div class="card">
      <div class="card-label">AC 率（全言語実行）</div>
      <div class="card-value">${acTotal} / ${runTotal}</div>
      <div class="card-sub">${runTotal ? ((acTotal / runTotal) * 100).toFixed(1) + "%" : "-"}</div>
    </div>
    <div class="card">
      <div class="card-label">Codon 高速化（vs PyPy）</div>
      <div class="card-value" style="color:var(--codon)">${fmtRatioText(cGeo)}</div>
      <div class="card-sub">Max 時間の幾何平均（${codonRatios.length} 件）</div>
    </div>
    <div class="card">
      <div class="card-label">C++ 高速化（vs PyPy）</div>
      <div class="card-value" style="color:var(--cpp)">${fmtRatioText(cppGeo)}</div>
      <div class="card-sub">Max 時間の幾何平均（${cppRatios.length} 件）</div>
    </div>
  `;
}

function renderCategories() {
  const cats = ["all", ...new Set(Object.values(DATA.results || {}).map(x => x.category).filter(Boolean).sort())];
  const el = document.getElementById("cat-buttons");
  el.innerHTML = cats.map(c =>
    `<button class="btn ${state.category === c ? "active" : ""}" data-cat="${escapeHtml(c)}">${c === "all" ? "All" : escapeHtml(c)}</button>`
  ).join("");
  el.querySelectorAll("button").forEach(btn => {
    btn.addEventListener("click", () => {
      state.category = btn.dataset.cat;
      renderCategories();
      renderTable();
    });
  });
}

function renderDetail(item) {
  const lmap = item.langs || {};
  const acCardEntries = LANGS
    .map(lang => ({ lang, val: lmap[lang]?.status === "AC" ? lmap[lang]?.max_ms : null }))
    .filter(x => x.val != null && x.val > 0);
  const fastestCardMin = acCardEntries.length >= 2 ? Math.min(...acCardEntries.map(x => x.val)) : null;
  const fastestCardLangs = fastestCardMin != null
    ? acCardEntries.filter(x => x.val === fastestCardMin).map(x => x.lang)
    : [];

  const cards = LANGS.map(lang => {
    const e = lmap[lang];
    if (!e) {
      return `<div class="lang-card"><h4>${LANG_NAMES[lang]} <span class="ratio-na">未計測</span></h4><div style="font-size:0.8rem;color:var(--muted)">提出コード未登録または未実行</div></div>`;
    }
    const badgeClass = e.status === "AC" ? "badge-ac" : "badge-bad";
    const isFastestCard = fastestCardLangs.includes(lang);
    const fastestBadge = isFastestCard ? ` <span class="fastest-pill fastest-pill-${lang}">最速</span>` : "";
    const cardStyle = isFastestCard ? ` style="border-color:var(--${lang})"` : "";
    const compileLine = e.compile_ms != null ? `<span>コンパイル</span><span>${fmtVal(e.compile_ms, "max_ms")}</span>` : "";
    const errHtml = e.error ? `<pre class="error-pre">${escapeHtml(e.error)}</pre>` : "";
    return `
      <div class="lang-card"${cardStyle}>
        <h4>
          <span><span class="dot" style="background:var(--${lang})"></span>${LANG_NAMES[lang]}${fastestBadge}</span>
          <span class="badge ${badgeClass}">${escapeHtml(e.status)} (${e.passed ?? 0}/${e.total ?? 0})</span>
        </h4>
        <div class="lang-kv">
          <span>Max</span><span>${fmtVal(e.max_ms, "max_ms")}</span>
          <span>Sum</span><span>${fmtVal(e.sum_ms, "sum_ms")}</span>
          <span>Avg</span><span>${fmtVal(e.avg_ms, "avg_ms")}</span>
          <span>Peak RSS</span><span>${fmtVal(e.max_rss_mb, "max_rss_mb")}</span>
          ${compileLine}
          <span>Source</span><span title="${escapeHtml(e.source || "")}">${escapeHtml((e.source || "").split("/").slice(-2).join("/"))}</span>
        </div>
        ${errHtml}
      </div>
    `;
  }).join("");

  // Build per-case matrix
  const caseNames = [];
  const seen = new Set();
  for (const lang of LANGS) {
    const cases = lmap[lang]?.cases || [];
    for (const c of cases) {
      if (!seen.has(c.name)) {
        seen.add(c.name);
        caseNames.push(c.name);
      }
    }
  }
  const caseMaps = {};
  for (const lang of LANGS) {
    caseMaps[lang] = new Map((lmap[lang]?.cases || []).map(c => [c.name, c]));
  }
  const maxPerLang = {};
  for (const lang of LANGS) {
    maxPerLang[lang] = Math.max(0, ...(lmap[lang]?.cases || []).map(c => c.time_ms || 0));
  }

  let casesHtml = `<div style="font-size:0.82rem;color:var(--muted)">ケース別データはありません。</div>`;
  if (caseNames.length) {
    const rows = caseNames.map(cname => {
      const acCaseEntries = LANGS
        .map(lang => ({ lang, c: caseMaps[lang].get(cname) }))
        .filter(x => x.c && x.c.status === "AC" && x.c.time_ms != null && x.c.time_ms >= 0);
      const caseMin = acCaseEntries.length >= 2 ? Math.min(...acCaseEntries.map(x => x.c.time_ms)) : null;
      const fastestCaseLangs = caseMin != null
        ? acCaseEntries.filter(x => x.c.time_ms === caseMin).map(x => x.lang)
        : [];
      const cells = LANGS.map(lang => {
        const c = caseMaps[lang].get(cname);
        if (!c) return `<td class="num" style="color:var(--muted)">-</td>`;
        const isBad = c.status !== "AC";
        const isWorst = !isBad && maxPerLang[lang] > 0 && c.time_ms === maxPerLang[lang];
        const isFastestCase = !isBad && fastestCaseLangs.includes(lang);
        const cls = isFastestCase ? ` class="num fastest fastest-${lang} fastest-cell-${lang}"` : ` class="num"`;
        const statusTxt = isBad ? ` <span class="badge badge-bad">${escapeHtml(c.status)}</span>` : "";
        return `<td${cls} style="${isWorst ? "text-decoration:underline" : ""}">${fmtVal(c.time_ms, "max_ms")}${statusTxt}</td>`;
      }).join("");
      const pyT = caseMaps.pypy.get(cname)?.time_ms;
      const cdT = caseMaps.codon.get(cname)?.time_ms;
      const cpT = caseMaps.cpp.get(cname)?.time_ms;
      const isAnyWorst =
        (pyT != null && pyT === maxPerLang.pypy && maxPerLang.pypy > 0) ||
        (cdT != null && cdT === maxPerLang.codon && maxPerLang.codon > 0) ||
        (cpT != null && cpT === maxPerLang.cpp && maxPerLang.cpp > 0);
      return `<tr class="${isAnyWorst ? "worst-case" : ""}">
        <td style="font-family:ui-monospace,SFMono-Regular,Menlo,monospace">${escapeHtml(cname)}</td>
        ${cells}
        <td class="num">${fmtRatioText(fmtRatio(pyT, cdT))}</td>
        <td class="num">${fmtRatioText(fmtRatio(pyT, cpT))}</td>
      </tr>`;
    }).join("");
    casesHtml = `
      <div class="case-table-wrap">
        <table class="case-table">
          <thead>
            <tr>
              <th>テストケース</th>
              <th class="num">PyPy</th>
              <th class="num">Codon</th>
              <th class="num">C++</th>
              <th class="num">Codon倍率</th>
              <th class="num">C++倍率</th>
            </tr>
          </thead>
          <tbody>${rows}</tbody>
        </table>
      </div>
    `;
  }

  const tl = item.timelimit != null ? `制限時間: ${item.timelimit}s` : "";
  return `
    <div class="detail-box">
      <div class="detail-header">
        <div>
          <strong>${escapeHtml(item.problem_title || item.problem_id)}</strong>
          <span style="color:var(--muted);margin-left:8px;font-size:0.84rem">${escapeHtml(tl)}</span>
        </div>
        ${item.problem_url ? `<a class="prob-link" href="${escapeHtml(item.problem_url)}" target="_blank" rel="noopener">Library Checker で問題を開く ↗</a>` : ""}
      </div>
      <div class="detail-lang-grid">${cards}</div>
      ${casesHtml}
    </div>
  `;
}

function renderTable() {
  const q = state.search.trim().toLowerCase();
  let rows = Object.entries(DATA.results || {}).map(([key, item]) => ({ key, ...item }));

  rows = rows.filter(r => {
    const langCount = Object.keys(r.langs || {}).length;
    if (state.scope === "measured" && langCount === 0) return false;
    if (state.scope === "multi" && langCount < 2) return false;
    if (state.category !== "all" && r.category !== state.category) return false;
    if (q) {
      const libs = (r.libraries || []).join(" ");
      const hay = `${r.key} ${r.category} ${r.name} ${libs} ${r.problem_id} ${r.problem_title || ""}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  const m = state.metric;
  const sortVal = (r) => {
    const l = r.langs || {};
    switch (state.sortKey) {
      case "category": return r.category || "";
      case "name": return r.name || "";
      case "libraries": return (r.libraries || []).join(" + ");
      case "problem": return r.problem_title || r.problem_id || "";
      case "pypy": return getMetric(l.pypy, m) ?? Infinity;
      case "codon": return getMetric(l.codon, m) ?? Infinity;
      case "cpp": return getMetric(l.cpp, m) ?? Infinity;
      case "ratio_codon": return fmtRatio(getMetric(l.pypy, m), getMetric(l.codon, m)) ?? -1;
      case "ratio_cpp": return fmtRatio(getMetric(l.pypy, m), getMetric(l.cpp, m)) ?? -1;
      default: return r.name || "";
    }
  };

  rows.sort((a, b) => {
    const va = sortVal(a), vb = sortVal(b);
    if (typeof va === "string" && typeof vb === "string") return va.localeCompare(vb) * state.sortDir;
    return (va - vb) * state.sortDir;
  });

  document.getElementById("row-count").textContent = `${rows.length} 件表示`;
  document.querySelectorAll("thead th").forEach(th => {
    const active = th.dataset.sort === state.sortKey;
    th.classList.toggle("sorted", active);
    th.querySelector(".sort-arrow").textContent = active ? (state.sortDir > 0 ? "▲" : "▼") : "";
  });

  const tbody = document.getElementById("tbody");
  if (!rows.length) {
    tbody.innerHTML = `<tr><td colspan="9" class="empty">該当するベンチマーク結果がありません。</td></tr>`;
    return;
  }

  const htmlParts = [];
  for (const r of rows) {
    const l = r.langs || {};
    const vals = LANGS.map(lang => getMetric(l[lang], m));
    const validVals = vals.filter(v => v != null && v > 0);
    const rowMax = validVals.length ? Math.max(...validVals) : 0;

    const acEntries = LANGS
      .map((lang, idx) => ({ lang, val: vals[idx], status: l[lang]?.status }))
      .filter(x => x.status === "AC" && x.val != null && x.val > 0);
    const rowMin = acEntries.length >= 2 ? Math.min(...acEntries.map(x => x.val)) : null;
    const fastestLangs = rowMin != null ? acEntries.filter(x => x.val === rowMin).map(x => x.lang) : [];

    const langCells = LANGS.map((lang, idx) => {
      const e = l[lang];
      if (!e) return `<td class="num"><span class="ratio-na">-</span></td>`;
      const v = vals[idx];
      const isBad = e.status !== "AC";
      const isFastest = !isBad && fastestLangs.includes(lang);
      const pct = rowMax > 0 && v != null ? Math.max(4, (v / rowMax) * 100) : 0;
      const badge = isBad ? `<span class="badge badge-bad">${escapeHtml(e.status)}</span>` : "";
      const valTxt = e.status === "CE" ? "CE" : fmtVal(v, m);
      return `<td class="num${isFastest ? ` fastest-cell-${lang}` : ""}">
        <div class="metric-cell">
          <div class="metric-top">${badge}<span class="${isFastest ? `fastest fastest-${lang}` : ""}">${valTxt}</span></div>
          <div class="bar-track"><div class="bar-fill bar-${lang}" style="width:${pct.toFixed(1)}%"></div></div>
        </div>
      </td>`;
    }).join("");

    const pyVal = l.pypy?.status === "AC" ? getMetric(l.pypy, m) : null;
    const cdVal = l.codon?.status === "AC" ? getMetric(l.codon, m) : null;
    const cpVal = l.cpp?.status === "AC" ? getMetric(l.cpp, m) : null;
    const rCodon = fmtRatio(pyVal, cdVal);
    const rCpp = fmtRatio(pyVal, cpVal);
    const isExp = state.expanded.has(r.key);

    const libHtml = (r.libraries && r.libraries.length)
      ? r.libraries.map(lib => `<span class="cat-tag">${escapeHtml(lib)}</span>`).join(" + ")
      : `<span class="ratio-na">-</span>`;

    htmlParts.push(`
      <tr class="main-row ${isExp ? "expanded" : ""}" data-key="${escapeHtml(r.key)}">
        <td><span class="cat-tag">${escapeHtml(r.category)}</span></td>
        <td><span class="code-name">${escapeHtml(r.name)}</span></td>
        <td>${libHtml}</td>
        <td>${r.problem_url ? `<a class="prob-link" href="${escapeHtml(r.problem_url)}" target="_blank" rel="noopener" onclick="event.stopPropagation()">${escapeHtml(r.problem_title || r.problem_id)}</a>` : escapeHtml(r.problem_title || r.problem_id)}</td>
        ${langCells}
        <td class="num">${rCodon != null ? `<span class="ratio-pill ratio-codon">${fmtRatioText(rCodon)}</span>` : `<span class="ratio-na">-</span>`}</td>
        <td class="num">${rCpp != null ? `<span class="ratio-pill ratio-cpp">${fmtRatioText(rCpp)}</span>` : `<span class="ratio-na">-</span>`}</td>
      </tr>
    `);
    if (isExp) {
      htmlParts.push(`<tr class="detail-row"><td colspan="9">${renderDetail(r)}</td></tr>`);
    }
  }
  tbody.innerHTML = htmlParts.join("");
  tbody.querySelectorAll("tr.main-row").forEach(tr => {
    tr.addEventListener("click", () => {
      const k = tr.dataset.key;
      if (state.expanded.has(k)) state.expanded.delete(k);
      else state.expanded.add(k);
      renderTable();
    });
  });
}

document.getElementById("search").addEventListener("input", e => {
  state.search = e.target.value;
  renderTable();
});
document.querySelectorAll("#scope-buttons button").forEach(btn => {
  btn.addEventListener("click", () => {
    state.scope = btn.dataset.scope;
    document.querySelectorAll("#scope-buttons button").forEach(b => b.classList.toggle("active", b === btn));
    renderTable();
  });
});
document.querySelectorAll("#metric-buttons button").forEach(btn => {
  btn.addEventListener("click", () => {
    state.metric = btn.dataset.metric;
    document.querySelectorAll("#metric-buttons button").forEach(b => b.classList.toggle("active", b === btn));
    renderTable();
  });
});
document.querySelectorAll("thead th[data-sort]").forEach(th => {
  th.addEventListener("click", () => {
    const key = th.dataset.sort;
    if (state.sortKey === key) state.sortDir *= -1;
    else {
      state.sortKey = key;
      state.sortDir = key.startsWith("ratio_") ? -1 : 1;
    }
    renderTable();
  });
});

renderEnvAndSummary();
renderCategories();
renderTable();
</script>
</body>
</html>
"""


def render_html(data):
    raw_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return HTML_TEMPLATE.replace("__BENCHMARK_JSON__", raw_json)


def render_all(
    json_path=DEFAULT_JSON,
    md_path=DEFAULT_MD,
    html_path=DEFAULT_HTML,
):
    data = json.loads(Path(json_path).read_text(encoding="utf-8"))
    md_path = Path(md_path)
    html_path = Path(html_path)
    md_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text(render_markdown(data), encoding="utf-8")
    html_path.write_text(render_html(data), encoding="utf-8")
    return md_path, html_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--md", type=Path, default=DEFAULT_MD)
    parser.add_argument("--html", type=Path, default=DEFAULT_HTML)
    args = parser.parse_args()
    if not args.input.exists():
        print(f"Input JSON not found: {args.input}", file=sys.stderr)
        return 1
    md_path, html_path = render_all(args.input, args.md, args.html)
    print(f"wrote: {md_path}")
    print(f"wrote: {html_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
