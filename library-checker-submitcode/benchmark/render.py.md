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
  code: "\"\"\"Render benchmark results (JSON) into Markdown table and standalone\
    \ HTML dashboard.\"\"\"\n\nimport argparse\nimport html\nimport json\nimport math\n\
    import sys\nfrom pathlib import Path\n\nBENCH_DIR = Path(__file__).resolve().parent\n\
    DEFAULT_JSON = BENCH_DIR / \"results\" / \"latest.json\"\nDEFAULT_MD = BENCH_DIR\
    \ / \"results\" / \"benchmark.md\"\nDEFAULT_HTML = BENCH_DIR / \"results\" / \"\
    index.html\"\nLANG_ORDER = [\"pypy\", \"codon\", \"cpp\"]\nLANG_LABELS = {\n \
    \   \"pypy\": \"PyPy\",\n    \"codon\": \"Codon\",\n    \"cpp\": \"C++\",\n}\n\
    \n\ndef fmt_ms(value):\n    if value is None:\n        return \"-\"\n    if value\
    \ >= 100:\n        return f\"{value:.0f} ms\"\n    if value >= 10:\n        return\
    \ f\"{value:.1f} ms\"\n    return f\"{value:.2f} ms\"\n\n\ndef fmt_ratio(base,\
    \ target):\n    if base is None or target is None or target <= 0:\n        return\
    \ \"-\"\n    ratio = base / target\n    if ratio >= 10:\n        return f\"{ratio:.1f}x\"\
    \n    return f\"{ratio:.2f}x\"\n\n\ndef geomean(values):\n    valid = [v for v\
    \ in values if v is not None and v > 0]\n    if not valid:\n        return None\n\
    \    return math.exp(sum(math.log(v) for v in valid) / len(valid))\n\n\ndef fmt_cell(entry):\n\
    \    if not entry:\n        return \"-\"\n    status = entry.get(\"status\", \"\
    UNKNOWN\")\n    if status == \"CE\":\n        return \"CE\"\n    max_ms = entry.get(\"\
    max_ms\")\n    sum_ms = entry.get(\"sum_ms\")\n    passed = entry.get(\"passed\"\
    , 0)\n    total = entry.get(\"total\", 0)\n    base = f\"{fmt_ms(max_ms)} / {fmt_ms(sum_ms)}\"\
    \n    if status != \"AC\":\n        return f\"**{status}** ({passed}/{total},\
    \ {base})\"\n    return base\n\n\ndef fmt_libraries_md(libs):\n    if not libs:\n\
    \        return \"-\"\n    return \" + \".join(f\"`{lib}`\" for lib in libs)\n\
    \n\ndef render_markdown(data):\n    meta = data.get(\"meta\", {})\n    results\
    \ = data.get(\"results\", {})\n    langs = meta.get(\"languages\", {})\n    commands\
    \ = meta.get(\"commands\", {})\n    lines = [\n        \"# Library Checker \u30ED\
    \u30FC\u30AB\u30EB\u30D9\u30F3\u30C1\u30DE\u30FC\u30AF\u7D50\u679C\",\n      \
    \  \"\",\n        f\"- \u66F4\u65B0\u65E5\u6642: `{meta.get('updated_at', '-')}`\"\
    ,\n        f\"- CPU: `{meta.get('cpu', '-')}`\",\n        f\"- OS: `{meta.get('os',\
    \ '-')}`\",\n    ]\n    if meta.get(\"judge_profile\"):\n        lines.append(f\"\
    - \u8A08\u6E2C\u6761\u4EF6: `{meta['judge_profile']}`\")\n    for lang in LANG_ORDER:\n\
    \        info = langs.get(lang)\n        cmd = commands.get(lang)\n        if\
    \ info and cmd:\n            lines.append(f\"- {LANG_LABELS[lang]}: `{info}` (`{cmd}`)\"\
    )\n        elif info:\n            lines.append(f\"- {LANG_LABELS[lang]}: `{info}`\"\
    )\n\n    # Summary statistics\n    measured_entries = [item for item in results.values()\
    \ if item.get(\"langs\")]\n    multi_entries = [\n        item for item in measured_entries\
    \ if len(item.get(\"langs\", {})) >= 2\n    ]\n    codon_ratios = []\n    cpp_ratios\
    \ = []\n    for item in measured_entries:\n        lmap = item.get(\"langs\",\
    \ {})\n        py = lmap.get(\"pypy\")\n        cd = lmap.get(\"codon\")\n   \
    \     cp = lmap.get(\"cpp\")\n        if py and py.get(\"status\") == \"AC\":\n\
    \            if cd and cd.get(\"status\") == \"AC\" and cd.get(\"max_ms\"):\n\
    \                codon_ratios.append(py[\"max_ms\"] / cd[\"max_ms\"])\n      \
    \      if cp and cp.get(\"status\") == \"AC\" and cp.get(\"max_ms\"):\n      \
    \          cpp_ratios.append(py[\"max_ms\"] / cp[\"max_ms\"])\n\n    lines.extend(\n\
    \        [\n            \"\",\n            \"## \u30B5\u30DE\u30EA\u30FC\",\n\
    \            \"\",\n            f\"- \u8A08\u6E2C\u6E08\u307F\u63D0\u51FA\u30B3\
    \u30FC\u30C9: **{len(measured_entries)}** \u4EF6\uFF08\u8907\u6570\u8A00\u8A9E\
    \u6BD4\u8F03: **{len(multi_entries)}** \u4EF6\uFF09\",\n            f\"- PyPy\
    \ \u6BD4 \u9AD8\u901F\u5316\u500D\u7387\uFF08Max \u6642\u9593\u306E\u5E7E\u4F55\
    \u5E73\u5747\uFF09: Codon **{fmt_ratio(geomean(codon_ratios), 1.0)}** / C++ **{fmt_ratio(geomean(cpp_ratios),\
    \ 1.0)}**\",\n            \"\",\n            \"## \u901F\u5EA6\u6BD4\u8F03\u8868\
    \uFF08Max / Sum\uFF09\",\n            \"\",\n            \"| \u30AB\u30C6\u30B4\
    \u30EA | \u63D0\u51FA\u30B3\u30FC\u30C9 | \u30E9\u30A4\u30D6\u30E9\u30EA | \u554F\
    \u984C | PyPy (Max / Sum) | Codon (Max / Sum) | C++ (Max / Sum) | Codon\u500D\u7387\
    \ (vs PyPy) | C++\u500D\u7387 (vs PyPy) |\",\n            \"| --- | --- | ---\
    \ | --- | ---: | ---: | ---: | ---: | ---: |\",\n        ]\n    )\n\n    for key\
    \ in sorted(results.keys()):\n        item = results[key]\n        lmap = item.get(\"\
    langs\", {})\n        if not lmap:\n            continue\n        category = item.get(\"\
    category\", \"-\")\n        name = item.get(\"name\", key)\n        libraries\
    \ = fmt_libraries_md(item.get(\"libraries\", []))\n        problem_id = item.get(\"\
    problem_id\", \"\")\n        problem_title = item.get(\"problem_title\") or problem_id\n\
    \        problem_url = item.get(\"problem_url\", \"\")\n        problem_link =\
    \ (\n            f\"[{problem_title}]({problem_url})\" if problem_url else problem_title\n\
    \        )\n        py = lmap.get(\"pypy\")\n        cd = lmap.get(\"codon\")\n\
    \        cp = lmap.get(\"cpp\")\n        py_max = py.get(\"max_ms\") if py and\
    \ py.get(\"status\") == \"AC\" else None\n        cd_max = cd.get(\"max_ms\")\
    \ if cd and cd.get(\"status\") == \"AC\" else None\n        cp_max = cp.get(\"\
    max_ms\") if cp and cp.get(\"status\") == \"AC\" else None\n        lines.append(\n\
    \            f\"| `{category}` | `{name}` | {libraries} | {problem_link} | \"\n\
    \            f\"{fmt_cell(py)} | {fmt_cell(cd)} | {fmt_cell(cp)} | \"\n      \
    \      f\"{fmt_ratio(py_max, cd_max)} | {fmt_ratio(py_max, cp_max)} |\"\n    \
    \    )\n\n    lines.append(\"\")\n    return \"\\n\".join(lines)\n\n\nHTML_TEMPLATE\
    \ = r\"\"\"<!DOCTYPE html>\n<html lang=\"ja\">\n<head>\n<meta charset=\"UTF-8\"\
    >\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n\
    <title>Library Checker Local Benchmark</title>\n<style>\n  :root {\n    --bg:\
    \ #f6f8fb;\n    --surface: #ffffff;\n    --surface-alt: #f0f4f8;\n    --border:\
    \ #dce3ec;\n    --text: #162032;\n    --muted: #5a6a82;\n    --pypy: #d97706;\n\
    \    --pypy-bg: #fef3c7;\n    --codon: #2563eb;\n    --codon-bg: #dbeafe;\n  \
    \  --cpp: #059669;\n    --cpp-bg: #d1fae5;\n    --bad: #dc2626;\n    --bad-bg:\
    \ #fee2e2;\n    --accent: #1d4ed8;\n    --shadow: 0 1px 3px rgba(15, 23, 42, 0.06),\
    \ 0 1px 2px rgba(15, 23, 42, 0.04);\n  }\n  * { box-sizing: border-box; }\n  body\
    \ {\n    margin: 0;\n    font-family: -apple-system, BlinkMacSystemFont, \"Segoe\
    \ UI\", \"Hiragino Sans\", \"Noto Sans JP\", sans-serif;\n    background: var(--bg);\n\
    \    color: var(--text);\n    line-height: 1.5;\n  }\n  .container {\n    max-width:\
    \ 1360px;\n    margin: 0 auto;\n    padding: 24px 20px 48px;\n  }\n  header {\n\
    \    display: flex;\n    flex-wrap: wrap;\n    justify-content: space-between;\n\
    \    align-items: flex-end;\n    gap: 12px;\n    margin-bottom: 20px;\n  }\n \
    \ h1 {\n    margin: 0;\n    font-size: 1.55rem;\n    letter-spacing: -0.02em;\n\
    \  }\n  .subtitle {\n    margin: 4px 0 0;\n    color: var(--muted);\n    font-size:\
    \ 0.9rem;\n  }\n  .env-pills {\n    display: flex;\n    flex-wrap: wrap;\n   \
    \ gap: 8px;\n  }\n  .pill {\n    background: var(--surface);\n    border: 1px\
    \ solid var(--border);\n    border-radius: 999px;\n    padding: 4px 11px;\n  \
    \  font-size: 0.78rem;\n    color: var(--muted);\n    box-shadow: var(--shadow);\n\
    \  }\n  .pill strong { color: var(--text); font-weight: 600; }\n  .cards {\n \
    \   display: grid;\n    grid-template-columns: repeat(auto-fit, minmax(200px,\
    \ 1fr));\n    gap: 12px;\n    margin-bottom: 18px;\n  }\n  .card {\n    background:\
    \ var(--surface);\n    border: 1px solid var(--border);\n    border-radius: 12px;\n\
    \    padding: 14px 16px;\n    box-shadow: var(--shadow);\n  }\n  .card-label {\n\
    \    font-size: 0.78rem;\n    color: var(--muted);\n    margin-bottom: 4px;\n\
    \  }\n  .card-value {\n    font-size: 1.45rem;\n    font-weight: 700;\n    font-variant-numeric:\
    \ tabular-nums;\n  }\n  .card-sub {\n    font-size: 0.78rem;\n    color: var(--muted);\n\
    \    margin-top: 2px;\n  }\n  .controls {\n    background: var(--surface);\n \
    \   border: 1px solid var(--border);\n    border-radius: 12px;\n    padding: 14px\
    \ 16px;\n    margin-bottom: 16px;\n    box-shadow: var(--shadow);\n    display:\
    \ flex;\n    flex-wrap: wrap;\n    gap: 12px;\n    align-items: center;\n    justify-content:\
    \ space-between;\n  }\n  .control-group {\n    display: flex;\n    flex-wrap:\
    \ wrap;\n    gap: 8px;\n    align-items: center;\n  }\n  input[type=\"search\"\
    ] {\n    padding: 7px 12px;\n    border: 1px solid var(--border);\n    border-radius:\
    \ 8px;\n    font-size: 0.88rem;\n    min-width: 240px;\n    background: var(--bg);\n\
    \    color: var(--text);\n  }\n  input[type=\"search\"]:focus {\n    outline:\
    \ 2px solid rgba(37, 99, 235, 0.25);\n    border-color: var(--accent);\n  }\n\
    \  .btn-group {\n    display: inline-flex;\n    background: var(--surface-alt);\n\
    \    border: 1px solid var(--border);\n    border-radius: 8px;\n    padding: 2px;\n\
    \    gap: 2px;\n  }\n  .btn {\n    border: none;\n    background: transparent;\n\
    \    color: var(--muted);\n    padding: 5px 10px;\n    border-radius: 6px;\n \
    \   font-size: 0.82rem;\n    font-weight: 500;\n    cursor: pointer;\n    transition:\
    \ all 0.12s ease;\n  }\n  .btn:hover { color: var(--text); }\n  .btn.active {\n\
    \    background: var(--surface);\n    color: var(--text);\n    box-shadow: 0 1px\
    \ 2px rgba(15, 23, 42, 0.08);\n    font-weight: 600;\n  }\n  .legend {\n    display:\
    \ flex;\n    flex-wrap: wrap;\n    gap: 14px;\n    font-size: 0.8rem;\n    color:\
    \ var(--muted);\n    align-items: center;\n  }\n  .legend-note {\n    font-size:\
    \ 0.76rem;\n    color: var(--muted);\n  }\n  .dot {\n    display: inline-block;\n\
    \    width: 9px;\n    height: 9px;\n    border-radius: 50%;\n    margin-right:\
    \ 5px;\n  }\n  .table-wrap {\n    background: var(--surface);\n    border: 1px\
    \ solid var(--border);\n    border-radius: 12px;\n    overflow: hidden;\n    box-shadow:\
    \ var(--shadow);\n  }\n  table {\n    width: 100%;\n    border-collapse: collapse;\n\
    \    font-size: 0.88rem;\n  }\n  thead th {\n    background: var(--surface-alt);\n\
    \    color: var(--muted);\n    font-weight: 600;\n    text-align: left;\n    padding:\
    \ 10px 12px;\n    border-bottom: 1px solid var(--border);\n    cursor: pointer;\n\
    \    user-select: none;\n    white-space: nowrap;\n  }\n  thead th.num { text-align:\
    \ right; }\n  thead th:hover { color: var(--text); }\n  thead th .sort-arrow {\
    \ margin-left: 4px; opacity: 0.5; font-size: 0.72rem; }\n  thead th.sorted .sort-arrow\
    \ { opacity: 1; color: var(--accent); }\n  tbody tr.main-row {\n    border-bottom:\
    \ 1px solid var(--border);\n    cursor: pointer;\n    transition: background 0.1s\
    \ ease;\n  }\n  tbody tr.main-row:hover { background: #f8fafc; }\n  tbody tr.main-row.expanded\
    \ { background: #e8eef5; }\n  td.fastest-cell-pypy {\n    background: rgba(254,\
    \ 243, 199, 0.75);\n    box-shadow: inset 0 0 0 1px rgba(217, 119, 6, 0.25);\n\
    \  }\n  td.fastest-cell-codon {\n    background: rgba(219, 234, 254, 0.75);\n\
    \    box-shadow: inset 0 0 0 1px rgba(37, 99, 235, 0.25);\n  }\n  td.fastest-cell-cpp\
    \ {\n    background: rgba(209, 250, 229, 0.72);\n    box-shadow: inset 0 0 0 1px\
    \ rgba(5, 150, 105, 0.25);\n  }\n  td {\n    padding: 10px 12px;\n    vertical-align:\
    \ middle;\n  }\n  td.num {\n    text-align: right;\n    font-variant-numeric:\
    \ tabular-nums;\n    white-space: nowrap;\n  }\n  .cat-tag {\n    display: inline-block;\n\
    \    font-size: 0.72rem;\n    padding: 2px 7px;\n    border-radius: 6px;\n   \
    \ background: var(--surface-alt);\n    color: var(--muted);\n    font-family:\
    \ ui-monospace, SFMono-Regular, Menlo, monospace;\n  }\n  .code-name {\n    font-family:\
    \ ui-monospace, SFMono-Regular, Menlo, monospace;\n    font-weight: 600;\n   \
    \ font-size: 0.84rem;\n  }\n  .prob-link {\n    color: var(--accent);\n    text-decoration:\
    \ none;\n  }\n  .prob-link:hover { text-decoration: underline; }\n  .metric-cell\
    \ {\n    display: flex;\n    flex-direction: column;\n    align-items: flex-end;\n\
    \    gap: 4px;\n    min-width: 112px;\n  }\n  .metric-top {\n    display: flex;\n\
    \    align-items: center;\n    gap: 6px;\n  }\n  .fastest {\n    font-weight:\
    \ 700;\n  }\n  .fastest-pypy { color: #92400e; }\n  .fastest-codon { color: #1e40af;\
    \ }\n  .fastest-cpp { color: #065f46; }\n  .fastest-pill {\n    font-size: 0.68rem;\n\
    \    font-weight: 700;\n    padding: 1px 6px;\n    border-radius: 999px;\n  }\n\
    \  .fastest-pill-pypy { background: var(--pypy-bg); color: #92400e; }\n  .fastest-pill-codon\
    \ { background: var(--codon-bg); color: #1e40af; }\n  .fastest-pill-cpp { background:\
    \ var(--cpp-bg); color: #065f46; }\n  .bar-track {\n    width: 100%;\n    height:\
    \ 6px;\n    background: #e9eef5;\n    border-radius: 999px;\n    overflow: hidden;\n\
    \  }\n  .bar-fill {\n    height: 100%;\n    border-radius: 999px;\n  }\n  .bar-pypy\
    \ { background: var(--pypy); }\n  .bar-codon { background: var(--codon); }\n \
    \ .bar-cpp { background: var(--cpp); }\n  .badge {\n    font-size: 0.7rem;\n \
    \   font-weight: 700;\n    padding: 1px 6px;\n    border-radius: 5px;\n    letter-spacing:\
    \ 0.02em;\n  }\n  .badge-ac { background: var(--cpp-bg); color: #065f46; }\n \
    \ .badge-bad { background: var(--bad-bg); color: var(--bad); }\n  .ratio-pill\
    \ {\n    display: inline-block;\n    padding: 2px 8px;\n    border-radius: 999px;\n\
    \    font-size: 0.8rem;\n    font-weight: 600;\n    font-variant-numeric: tabular-nums;\n\
    \  }\n  .ratio-codon { background: var(--codon-bg); color: #1e40af; }\n  .ratio-cpp\
    \ { background: var(--cpp-bg); color: #065f46; }\n  .ratio-na { color: var(--muted);\
    \ }\n  tr.detail-row td {\n    padding: 0;\n    background: #fbfcfe;\n    border-bottom:\
    \ 1px solid var(--border);\n  }\n  .detail-box {\n    padding: 16px 20px 20px;\n\
    \  }\n  .detail-header {\n    display: flex;\n    flex-wrap: wrap;\n    justify-content:\
    \ space-between;\n    gap: 12px;\n    margin-bottom: 14px;\n  }\n  .detail-lang-grid\
    \ {\n    display: grid;\n    grid-template-columns: repeat(auto-fit, minmax(240px,\
    \ 1fr));\n    gap: 10px;\n    margin-bottom: 16px;\n  }\n  .lang-card {\n    border:\
    \ 1px solid var(--border);\n    border-radius: 10px;\n    padding: 10px 12px;\n\
    \    background: var(--surface);\n  }\n  .lang-card h4 {\n    margin: 0 0 6px;\n\
    \    font-size: 0.88rem;\n    display: flex;\n    justify-content: space-between;\n\
    \    align-items: center;\n  }\n  .lang-kv {\n    display: grid;\n    grid-template-columns:\
    \ auto 1fr;\n    gap: 2px 12px;\n    font-size: 0.8rem;\n  }\n  .lang-kv span:nth-child(odd)\
    \ { color: var(--muted); }\n  .lang-kv span:nth-child(even) {\n    text-align:\
    \ right;\n    font-variant-numeric: tabular-nums;\n    font-family: ui-monospace,\
    \ SFMono-Regular, Menlo, monospace;\n  }\n  .case-table-wrap {\n    max-height:\
    \ 360px;\n    overflow: auto;\n    border: 1px solid var(--border);\n    border-radius:\
    \ 8px;\n    background: var(--surface);\n  }\n  .case-table {\n    width: 100%;\n\
    \    border-collapse: collapse;\n    font-size: 0.8rem;\n  }\n  .case-table th\
    \ {\n    position: sticky;\n    top: 0;\n    background: var(--surface-alt);\n\
    \    padding: 7px 10px;\n    border-bottom: 1px solid var(--border);\n    font-weight:\
    \ 600;\n    color: var(--muted);\n  }\n  .case-table td {\n    padding: 6px 10px;\n\
    \    border-bottom: 1px solid #eef2f6;\n    font-variant-numeric: tabular-nums;\n\
    \  }\n  .case-table tr.worst-case { background: #fffbeb; }\n  .empty {\n    text-align:\
    \ center;\n    padding: 36px;\n    color: var(--muted);\n  }\n  .error-pre {\n\
    \    margin: 8px 0 0;\n    padding: 8px;\n    background: #fef2f2;\n    border:\
    \ 1px solid #fecaca;\n    border-radius: 6px;\n    font-size: 0.75rem;\n    color:\
    \ #991b1b;\n    white-space: pre-wrap;\n    max-height: 140px;\n    overflow:\
    \ auto;\n  }\n</style>\n</head>\n<body>\n<div class=\"container\">\n  <header>\n\
    \    <div>\n      <h1>Library Checker Local Benchmark</h1>\n      <p class=\"\
    subtitle\">PyPy / Codon / C++ \u306E\u5B9F\u884C\u901F\u5EA6\u30FB\u30E1\u30E2\
    \u30EA\u6BD4\u8F03\u30C0\u30C3\u30B7\u30E5\u30DC\u30FC\u30C9\uFF08\u884C\u30AF\
    \u30EA\u30C3\u30AF\u3067\u30B1\u30FC\u30B9\u5225\u8A73\u7D30\u3092\u8868\u793A\
    \uFF09</p>\n    </div>\n    <div class=\"env-pills\" id=\"env-pills\"></div>\n\
    \  </header>\n\n  <section class=\"cards\" id=\"summary-cards\"></section>\n\n\
    \  <section class=\"controls\">\n    <div class=\"control-group\">\n      <input\
    \ type=\"search\" id=\"search\" placeholder=\"\u554F\u984C\u540D\u30FB\u63D0\u51FA\
    \u30B3\u30FC\u30C9\u30FB\u30E9\u30A4\u30D6\u30E9\u30EA\u3067\u691C\u7D22...\"\
    >\n      <div class=\"btn-group\" id=\"cat-buttons\"></div>\n    </div>\n    <div\
    \ class=\"control-group\">\n      <div class=\"btn-group\" id=\"scope-buttons\"\
    >\n        <button class=\"btn active\" data-scope=\"measured\">\u8A08\u6E2C\u6E08\
    \u307F</button>\n        <button class=\"btn\" data-scope=\"multi\">\u8907\u6570\
    \u8A00\u8A9E\u306E\u307F</button>\n        <button class=\"btn\" data-scope=\"\
    all\">\u5168\u63D0\u51FA</button>\n      </div>\n      <div class=\"btn-group\"\
    \ id=\"metric-buttons\">\n        <button class=\"btn active\" data-metric=\"\
    max_ms\">Max (ms)</button>\n        <button class=\"btn\" data-metric=\"sum_ms\"\
    >Sum (ms)</button>\n        <button class=\"btn\" data-metric=\"avg_ms\">Avg (ms)</button>\n\
    \        <button class=\"btn\" data-metric=\"max_rss_mb\">Peak RSS (MB)</button>\n\
    \      </div>\n    </div>\n  </section>\n\n  <div class=\"legend\" style=\"margin:\
    \ 0 4px 10px;\">\n    <span><span class=\"dot\" style=\"background:var(--pypy)\"\
    ></span>PyPy</span>\n    <span><span class=\"dot\" style=\"background:var(--codon)\"\
    ></span>Codon</span>\n    <span><span class=\"dot\" style=\"background:var(--cpp)\"\
    ></span>C++</span>\n    <span class=\"legend-note\">\u30BB\u30EB\u306E\u80CC\u666F\
    \u8272 = \u6700\u901F\u306E AC \u8A00\u8A9E</span>\n    <span style=\"margin-left:auto\"\
    \ id=\"row-count\"></span>\n  </div>\n\n  <div class=\"table-wrap\">\n    <table>\n\
    \      <thead>\n        <tr>\n          <th data-sort=\"category\">\u30AB\u30C6\
    \u30B4\u30EA<span class=\"sort-arrow\"></span></th>\n          <th data-sort=\"\
    name\">\u63D0\u51FA\u30B3\u30FC\u30C9<span class=\"sort-arrow\"></span></th>\n\
    \          <th data-sort=\"libraries\">\u30E9\u30A4\u30D6\u30E9\u30EA<span class=\"\
    sort-arrow\"></span></th>\n          <th data-sort=\"problem\">\u554F\u984C<span\
    \ class=\"sort-arrow\"></span></th>\n          <th class=\"num\" data-sort=\"\
    pypy\">PyPy<span class=\"sort-arrow\"></span></th>\n          <th class=\"num\"\
    \ data-sort=\"codon\">Codon<span class=\"sort-arrow\"></span></th>\n         \
    \ <th class=\"num\" data-sort=\"cpp\">C++<span class=\"sort-arrow\"></span></th>\n\
    \          <th class=\"num\" data-sort=\"ratio_codon\">Codon\u500D\u7387<span\
    \ class=\"sort-arrow\"></span></th>\n          <th class=\"num\" data-sort=\"\
    ratio_cpp\">C++\u500D\u7387<span class=\"sort-arrow\"></span></th>\n        </tr>\n\
    \      </thead>\n      <tbody id=\"tbody\"></tbody>\n    </table>\n  </div>\n\
    </div>\n\n<script id=\"benchmark-data\" type=\"application/json\">__BENCHMARK_JSON__</script>\n\
    <script>\nconst DATA = JSON.parse(document.getElementById(\"benchmark-data\").textContent);\n\
    const LANGS = [\"pypy\", \"codon\", \"cpp\"];\nconst LANG_NAMES = { pypy: \"PyPy\"\
    , codon: \"Codon\", cpp: \"C++\" };\n\nconst state = {\n  search: \"\",\n  category:\
    \ \"all\",\n  scope: \"measured\",\n  metric: \"max_ms\",\n  sortKey: \"name\"\
    ,\n  sortDir: 1,\n  expanded: new Set(),\n};\n\nfunction fmtVal(val, metric) {\n\
    \  if (val == null || Number.isNaN(val)) return \"-\";\n  if (metric === \"max_rss_mb\"\
    ) return `${val.toFixed(1)} MB`;\n  if (val >= 100) return `${val.toFixed(0)}\
    \ ms`;\n  if (val >= 10) return `${val.toFixed(1)} ms`;\n  return `${val.toFixed(2)}\
    \ ms`;\n}\n\nfunction fmtRatio(base, target) {\n  if (base == null || target ==\
    \ null || target <= 0) return null;\n  return base / target;\n}\n\nfunction fmtRatioText(r)\
    \ {\n  if (r == null) return \"-\";\n  return r >= 10 ? `${r.toFixed(1)}x` : `${r.toFixed(2)}x`;\n\
    }\n\nfunction geomean(nums) {\n  const valid = nums.filter(x => x != null && x\
    \ > 0);\n  if (!valid.length) return null;\n  return Math.exp(valid.reduce((a,\
    \ b) => a + Math.log(b), 0) / valid.length);\n}\n\nfunction getMetric(entry, metric)\
    \ {\n  if (!entry || entry.status === \"CE\") return null;\n  return entry[metric]\
    \ ?? null;\n}\n\nfunction escapeHtml(s) {\n  return String(s ?? \"\")\n    .replaceAll(\"\
    &\", \"&amp;\")\n    .replaceAll(\"<\", \"&lt;\")\n    .replaceAll(\">\", \"&gt;\"\
    )\n    .replaceAll('\"', \"&quot;\");\n}\n\nfunction renderEnvAndSummary() {\n\
    \  const meta = DATA.meta || {};\n  const pills = [];\n  if (meta.updated_at)\
    \ pills.push(`<span class=\"pill\">\u66F4\u65B0 <strong>${escapeHtml(meta.updated_at)}</strong></span>`);\n\
    \  if (meta.cpu) pills.push(`<span class=\"pill\">CPU <strong>${escapeHtml(meta.cpu)}</strong></span>`);\n\
    \  for (const lang of LANGS) {\n    if (meta.languages && meta.languages[lang])\
    \ {\n      pills.push(`<span class=\"pill\">${LANG_NAMES[lang]} <strong>${escapeHtml(meta.languages[lang])}</strong></span>`);\n\
    \    }\n  }\n  document.getElementById(\"env-pills\").innerHTML = pills.join(\"\
    \");\n\n  const items = Object.values(DATA.results || {});\n  const measured =\
    \ items.filter(x => x.langs && Object.keys(x.langs).length > 0);\n  const multi\
    \ = measured.filter(x => Object.keys(x.langs).length >= 2);\n  const codonRatios\
    \ = [];\n  const cppRatios = [];\n  let acTotal = 0, runTotal = 0;\n\n  for (const\
    \ item of measured) {\n    const l = item.langs || {};\n    for (const lang of\
    \ LANGS) {\n      if (l[lang]) {\n        runTotal++;\n        if (l[lang].status\
    \ === \"AC\") acTotal++;\n      }\n    }\n    if (l.pypy?.status === \"AC\" &&\
    \ l.pypy.max_ms > 0) {\n      if (l.codon?.status === \"AC\" && l.codon.max_ms\
    \ > 0) codonRatios.push(l.pypy.max_ms / l.codon.max_ms);\n      if (l.cpp?.status\
    \ === \"AC\" && l.cpp.max_ms > 0) cppRatios.push(l.pypy.max_ms / l.cpp.max_ms);\n\
    \    }\n  }\n\n  const cGeo = geomean(codonRatios);\n  const cppGeo = geomean(cppRatios);\n\
    \  document.getElementById(\"summary-cards\").innerHTML = `\n    <div class=\"\
    card\">\n      <div class=\"card-label\">\u8A08\u6E2C\u6E08\u307F\u63D0\u51FA\u30B3\
    \u30FC\u30C9</div>\n      <div class=\"card-value\">${measured.length} <span style=\"\
    font-size:0.95rem;color:var(--muted);font-weight:500\">/ ${items.length}</span></div>\n\
    \      <div class=\"card-sub\">\u8907\u6570\u8A00\u8A9E\u6BD4\u8F03: ${multi.length}\
    \ \u4EF6</div>\n    </div>\n    <div class=\"card\">\n      <div class=\"card-label\"\
    >AC \u7387\uFF08\u5168\u8A00\u8A9E\u5B9F\u884C\uFF09</div>\n      <div class=\"\
    card-value\">${acTotal} / ${runTotal}</div>\n      <div class=\"card-sub\">${runTotal\
    \ ? ((acTotal / runTotal) * 100).toFixed(1) + \"%\" : \"-\"}</div>\n    </div>\n\
    \    <div class=\"card\">\n      <div class=\"card-label\">Codon \u9AD8\u901F\u5316\
    \uFF08vs PyPy\uFF09</div>\n      <div class=\"card-value\" style=\"color:var(--codon)\"\
    >${fmtRatioText(cGeo)}</div>\n      <div class=\"card-sub\">Max \u6642\u9593\u306E\
    \u5E7E\u4F55\u5E73\u5747\uFF08${codonRatios.length} \u4EF6\uFF09</div>\n    </div>\n\
    \    <div class=\"card\">\n      <div class=\"card-label\">C++ \u9AD8\u901F\u5316\
    \uFF08vs PyPy\uFF09</div>\n      <div class=\"card-value\" style=\"color:var(--cpp)\"\
    >${fmtRatioText(cppGeo)}</div>\n      <div class=\"card-sub\">Max \u6642\u9593\
    \u306E\u5E7E\u4F55\u5E73\u5747\uFF08${cppRatios.length} \u4EF6\uFF09</div>\n \
    \   </div>\n  `;\n}\n\nfunction renderCategories() {\n  const cats = [\"all\"\
    , ...new Set(Object.values(DATA.results || {}).map(x => x.category).filter(Boolean).sort())];\n\
    \  const el = document.getElementById(\"cat-buttons\");\n  el.innerHTML = cats.map(c\
    \ =>\n    `<button class=\"btn ${state.category === c ? \"active\" : \"\"}\" data-cat=\"\
    ${escapeHtml(c)}\">${c === \"all\" ? \"All\" : escapeHtml(c)}</button>`\n  ).join(\"\
    \");\n  el.querySelectorAll(\"button\").forEach(btn => {\n    btn.addEventListener(\"\
    click\", () => {\n      state.category = btn.dataset.cat;\n      renderCategories();\n\
    \      renderTable();\n    });\n  });\n}\n\nfunction renderDetail(item) {\n  const\
    \ lmap = item.langs || {};\n  const acCardEntries = LANGS\n    .map(lang => ({\
    \ lang, val: lmap[lang]?.status === \"AC\" ? lmap[lang]?.max_ms : null }))\n \
    \   .filter(x => x.val != null && x.val > 0);\n  const fastestCardMin = acCardEntries.length\
    \ >= 2 ? Math.min(...acCardEntries.map(x => x.val)) : null;\n  const fastestCardLangs\
    \ = fastestCardMin != null\n    ? acCardEntries.filter(x => x.val === fastestCardMin).map(x\
    \ => x.lang)\n    : [];\n\n  const cards = LANGS.map(lang => {\n    const e =\
    \ lmap[lang];\n    if (!e) {\n      return `<div class=\"lang-card\"><h4>${LANG_NAMES[lang]}\
    \ <span class=\"ratio-na\">\u672A\u8A08\u6E2C</span></h4><div style=\"font-size:0.8rem;color:var(--muted)\"\
    >\u63D0\u51FA\u30B3\u30FC\u30C9\u672A\u767B\u9332\u307E\u305F\u306F\u672A\u5B9F\
    \u884C</div></div>`;\n    }\n    const badgeClass = e.status === \"AC\" ? \"badge-ac\"\
    \ : \"badge-bad\";\n    const isFastestCard = fastestCardLangs.includes(lang);\n\
    \    const fastestBadge = isFastestCard ? ` <span class=\"fastest-pill fastest-pill-${lang}\"\
    >\u6700\u901F</span>` : \"\";\n    const cardStyle = isFastestCard ? ` style=\"\
    border-color:var(--${lang})\"` : \"\";\n    const compileLine = e.compile_ms !=\
    \ null ? `<span>\u30B3\u30F3\u30D1\u30A4\u30EB</span><span>${fmtVal(e.compile_ms,\
    \ \"max_ms\")}</span>` : \"\";\n    const errHtml = e.error ? `<pre class=\"error-pre\"\
    >${escapeHtml(e.error)}</pre>` : \"\";\n    return `\n      <div class=\"lang-card\"\
    ${cardStyle}>\n        <h4>\n          <span><span class=\"dot\" style=\"background:var(--${lang})\"\
    ></span>${LANG_NAMES[lang]}${fastestBadge}</span>\n          <span class=\"badge\
    \ ${badgeClass}\">${escapeHtml(e.status)} (${e.passed ?? 0}/${e.total ?? 0})</span>\n\
    \        </h4>\n        <div class=\"lang-kv\">\n          <span>Max</span><span>${fmtVal(e.max_ms,\
    \ \"max_ms\")}</span>\n          <span>Sum</span><span>${fmtVal(e.sum_ms, \"sum_ms\"\
    )}</span>\n          <span>Avg</span><span>${fmtVal(e.avg_ms, \"avg_ms\")}</span>\n\
    \          <span>Peak RSS</span><span>${fmtVal(e.max_rss_mb, \"max_rss_mb\")}</span>\n\
    \          ${compileLine}\n          <span>Source</span><span title=\"${escapeHtml(e.source\
    \ || \"\")}\">${escapeHtml((e.source || \"\").split(\"/\").slice(-2).join(\"/\"\
    ))}</span>\n        </div>\n        ${errHtml}\n      </div>\n    `;\n  }).join(\"\
    \");\n\n  // Build per-case matrix\n  const caseNames = [];\n  const seen = new\
    \ Set();\n  for (const lang of LANGS) {\n    const cases = lmap[lang]?.cases ||\
    \ [];\n    for (const c of cases) {\n      if (!seen.has(c.name)) {\n        seen.add(c.name);\n\
    \        caseNames.push(c.name);\n      }\n    }\n  }\n  const caseMaps = {};\n\
    \  for (const lang of LANGS) {\n    caseMaps[lang] = new Map((lmap[lang]?.cases\
    \ || []).map(c => [c.name, c]));\n  }\n  const maxPerLang = {};\n  for (const\
    \ lang of LANGS) {\n    maxPerLang[lang] = Math.max(0, ...(lmap[lang]?.cases ||\
    \ []).map(c => c.time_ms || 0));\n  }\n\n  let casesHtml = `<div style=\"font-size:0.82rem;color:var(--muted)\"\
    >\u30B1\u30FC\u30B9\u5225\u30C7\u30FC\u30BF\u306F\u3042\u308A\u307E\u305B\u3093\
    \u3002</div>`;\n  if (caseNames.length) {\n    const rows = caseNames.map(cname\
    \ => {\n      const acCaseEntries = LANGS\n        .map(lang => ({ lang, c: caseMaps[lang].get(cname)\
    \ }))\n        .filter(x => x.c && x.c.status === \"AC\" && x.c.time_ms != null\
    \ && x.c.time_ms >= 0);\n      const caseMin = acCaseEntries.length >= 2 ? Math.min(...acCaseEntries.map(x\
    \ => x.c.time_ms)) : null;\n      const fastestCaseLangs = caseMin != null\n \
    \       ? acCaseEntries.filter(x => x.c.time_ms === caseMin).map(x => x.lang)\n\
    \        : [];\n      const cells = LANGS.map(lang => {\n        const c = caseMaps[lang].get(cname);\n\
    \        if (!c) return `<td class=\"num\" style=\"color:var(--muted)\">-</td>`;\n\
    \        const isBad = c.status !== \"AC\";\n        const isWorst = !isBad &&\
    \ maxPerLang[lang] > 0 && c.time_ms === maxPerLang[lang];\n        const isFastestCase\
    \ = !isBad && fastestCaseLangs.includes(lang);\n        const cls = isFastestCase\
    \ ? ` class=\"num fastest fastest-${lang} fastest-cell-${lang}\"` : ` class=\"\
    num\"`;\n        const statusTxt = isBad ? ` <span class=\"badge badge-bad\">${escapeHtml(c.status)}</span>`\
    \ : \"\";\n        return `<td${cls} style=\"${isWorst ? \"text-decoration:underline\"\
    \ : \"\"}\">${fmtVal(c.time_ms, \"max_ms\")}${statusTxt}</td>`;\n      }).join(\"\
    \");\n      const pyT = caseMaps.pypy.get(cname)?.time_ms;\n      const cdT =\
    \ caseMaps.codon.get(cname)?.time_ms;\n      const cpT = caseMaps.cpp.get(cname)?.time_ms;\n\
    \      const isAnyWorst =\n        (pyT != null && pyT === maxPerLang.pypy &&\
    \ maxPerLang.pypy > 0) ||\n        (cdT != null && cdT === maxPerLang.codon &&\
    \ maxPerLang.codon > 0) ||\n        (cpT != null && cpT === maxPerLang.cpp &&\
    \ maxPerLang.cpp > 0);\n      return `<tr class=\"${isAnyWorst ? \"worst-case\"\
    \ : \"\"}\">\n        <td style=\"font-family:ui-monospace,SFMono-Regular,Menlo,monospace\"\
    >${escapeHtml(cname)}</td>\n        ${cells}\n        <td class=\"num\">${fmtRatioText(fmtRatio(pyT,\
    \ cdT))}</td>\n        <td class=\"num\">${fmtRatioText(fmtRatio(pyT, cpT))}</td>\n\
    \      </tr>`;\n    }).join(\"\");\n    casesHtml = `\n      <div class=\"case-table-wrap\"\
    >\n        <table class=\"case-table\">\n          <thead>\n            <tr>\n\
    \              <th>\u30C6\u30B9\u30C8\u30B1\u30FC\u30B9</th>\n              <th\
    \ class=\"num\">PyPy</th>\n              <th class=\"num\">Codon</th>\n      \
    \        <th class=\"num\">C++</th>\n              <th class=\"num\">Codon\u500D\
    \u7387</th>\n              <th class=\"num\">C++\u500D\u7387</th>\n          \
    \  </tr>\n          </thead>\n          <tbody>${rows}</tbody>\n        </table>\n\
    \      </div>\n    `;\n  }\n\n  const tl = item.timelimit != null ? `\u5236\u9650\
    \u6642\u9593: ${item.timelimit}s` : \"\";\n  return `\n    <div class=\"detail-box\"\
    >\n      <div class=\"detail-header\">\n        <div>\n          <strong>${escapeHtml(item.problem_title\
    \ || item.problem_id)}</strong>\n          <span style=\"color:var(--muted);margin-left:8px;font-size:0.84rem\"\
    >${escapeHtml(tl)}</span>\n        </div>\n        ${item.problem_url ? `<a class=\"\
    prob-link\" href=\"${escapeHtml(item.problem_url)}\" target=\"_blank\" rel=\"\
    noopener\">Library Checker \u3067\u554F\u984C\u3092\u958B\u304F \u2197</a>` :\
    \ \"\"}\n      </div>\n      <div class=\"detail-lang-grid\">${cards}</div>\n\
    \      ${casesHtml}\n    </div>\n  `;\n}\n\nfunction renderTable() {\n  const\
    \ q = state.search.trim().toLowerCase();\n  let rows = Object.entries(DATA.results\
    \ || {}).map(([key, item]) => ({ key, ...item }));\n\n  rows = rows.filter(r =>\
    \ {\n    const langCount = Object.keys(r.langs || {}).length;\n    if (state.scope\
    \ === \"measured\" && langCount === 0) return false;\n    if (state.scope ===\
    \ \"multi\" && langCount < 2) return false;\n    if (state.category !== \"all\"\
    \ && r.category !== state.category) return false;\n    if (q) {\n      const libs\
    \ = (r.libraries || []).join(\" \");\n      const hay = `${r.key} ${r.category}\
    \ ${r.name} ${libs} ${r.problem_id} ${r.problem_title || \"\"}`.toLowerCase();\n\
    \      if (!hay.includes(q)) return false;\n    }\n    return true;\n  });\n\n\
    \  const m = state.metric;\n  const sortVal = (r) => {\n    const l = r.langs\
    \ || {};\n    switch (state.sortKey) {\n      case \"category\": return r.category\
    \ || \"\";\n      case \"name\": return r.name || \"\";\n      case \"libraries\"\
    : return (r.libraries || []).join(\" + \");\n      case \"problem\": return r.problem_title\
    \ || r.problem_id || \"\";\n      case \"pypy\": return getMetric(l.pypy, m) ??\
    \ Infinity;\n      case \"codon\": return getMetric(l.codon, m) ?? Infinity;\n\
    \      case \"cpp\": return getMetric(l.cpp, m) ?? Infinity;\n      case \"ratio_codon\"\
    : return fmtRatio(getMetric(l.pypy, m), getMetric(l.codon, m)) ?? -1;\n      case\
    \ \"ratio_cpp\": return fmtRatio(getMetric(l.pypy, m), getMetric(l.cpp, m)) ??\
    \ -1;\n      default: return r.name || \"\";\n    }\n  };\n\n  rows.sort((a, b)\
    \ => {\n    const va = sortVal(a), vb = sortVal(b);\n    if (typeof va === \"\
    string\" && typeof vb === \"string\") return va.localeCompare(vb) * state.sortDir;\n\
    \    return (va - vb) * state.sortDir;\n  });\n\n  document.getElementById(\"\
    row-count\").textContent = `${rows.length} \u4EF6\u8868\u793A`;\n  document.querySelectorAll(\"\
    thead th\").forEach(th => {\n    const active = th.dataset.sort === state.sortKey;\n\
    \    th.classList.toggle(\"sorted\", active);\n    th.querySelector(\".sort-arrow\"\
    ).textContent = active ? (state.sortDir > 0 ? \"\u25B2\" : \"\u25BC\") : \"\"\
    ;\n  });\n\n  const tbody = document.getElementById(\"tbody\");\n  if (!rows.length)\
    \ {\n    tbody.innerHTML = `<tr><td colspan=\"9\" class=\"empty\">\u8A72\u5F53\
    \u3059\u308B\u30D9\u30F3\u30C1\u30DE\u30FC\u30AF\u7D50\u679C\u304C\u3042\u308A\
    \u307E\u305B\u3093\u3002</td></tr>`;\n    return;\n  }\n\n  const htmlParts =\
    \ [];\n  for (const r of rows) {\n    const l = r.langs || {};\n    const vals\
    \ = LANGS.map(lang => getMetric(l[lang], m));\n    const validVals = vals.filter(v\
    \ => v != null && v > 0);\n    const rowMax = validVals.length ? Math.max(...validVals)\
    \ : 0;\n\n    const acEntries = LANGS\n      .map((lang, idx) => ({ lang, val:\
    \ vals[idx], status: l[lang]?.status }))\n      .filter(x => x.status === \"AC\"\
    \ && x.val != null && x.val > 0);\n    const rowMin = acEntries.length >= 2 ?\
    \ Math.min(...acEntries.map(x => x.val)) : null;\n    const fastestLangs = rowMin\
    \ != null ? acEntries.filter(x => x.val === rowMin).map(x => x.lang) : [];\n\n\
    \    const langCells = LANGS.map((lang, idx) => {\n      const e = l[lang];\n\
    \      if (!e) return `<td class=\"num\"><span class=\"ratio-na\">-</span></td>`;\n\
    \      const v = vals[idx];\n      const isBad = e.status !== \"AC\";\n      const\
    \ isFastest = !isBad && fastestLangs.includes(lang);\n      const pct = rowMax\
    \ > 0 && v != null ? Math.max(4, (v / rowMax) * 100) : 0;\n      const badge =\
    \ isBad ? `<span class=\"badge badge-bad\">${escapeHtml(e.status)}</span>` : \"\
    \";\n      const valTxt = e.status === \"CE\" ? \"CE\" : fmtVal(v, m);\n     \
    \ return `<td class=\"num${isFastest ? ` fastest-cell-${lang}` : \"\"}\">\n  \
    \      <div class=\"metric-cell\">\n          <div class=\"metric-top\">${badge}<span\
    \ class=\"${isFastest ? `fastest fastest-${lang}` : \"\"}\">${valTxt}</span></div>\n\
    \          <div class=\"bar-track\"><div class=\"bar-fill bar-${lang}\" style=\"\
    width:${pct.toFixed(1)}%\"></div></div>\n        </div>\n      </td>`;\n    }).join(\"\
    \");\n\n    const pyVal = l.pypy?.status === \"AC\" ? getMetric(l.pypy, m) : null;\n\
    \    const cdVal = l.codon?.status === \"AC\" ? getMetric(l.codon, m) : null;\n\
    \    const cpVal = l.cpp?.status === \"AC\" ? getMetric(l.cpp, m) : null;\n  \
    \  const rCodon = fmtRatio(pyVal, cdVal);\n    const rCpp = fmtRatio(pyVal, cpVal);\n\
    \    const isExp = state.expanded.has(r.key);\n\n    const libHtml = (r.libraries\
    \ && r.libraries.length)\n      ? r.libraries.map(lib => `<span class=\"cat-tag\"\
    >${escapeHtml(lib)}</span>`).join(\" + \")\n      : `<span class=\"ratio-na\"\
    >-</span>`;\n\n    htmlParts.push(`\n      <tr class=\"main-row ${isExp ? \"expanded\"\
    \ : \"\"}\" data-key=\"${escapeHtml(r.key)}\">\n        <td><span class=\"cat-tag\"\
    >${escapeHtml(r.category)}</span></td>\n        <td><span class=\"code-name\"\
    >${escapeHtml(r.name)}</span></td>\n        <td>${libHtml}</td>\n        <td>${r.problem_url\
    \ ? `<a class=\"prob-link\" href=\"${escapeHtml(r.problem_url)}\" target=\"_blank\"\
    \ rel=\"noopener\" onclick=\"event.stopPropagation()\">${escapeHtml(r.problem_title\
    \ || r.problem_id)}</a>` : escapeHtml(r.problem_title || r.problem_id)}</td>\n\
    \        ${langCells}\n        <td class=\"num\">${rCodon != null ? `<span class=\"\
    ratio-pill ratio-codon\">${fmtRatioText(rCodon)}</span>` : `<span class=\"ratio-na\"\
    >-</span>`}</td>\n        <td class=\"num\">${rCpp != null ? `<span class=\"ratio-pill\
    \ ratio-cpp\">${fmtRatioText(rCpp)}</span>` : `<span class=\"ratio-na\">-</span>`}</td>\n\
    \      </tr>\n    `);\n    if (isExp) {\n      htmlParts.push(`<tr class=\"detail-row\"\
    ><td colspan=\"9\">${renderDetail(r)}</td></tr>`);\n    }\n  }\n  tbody.innerHTML\
    \ = htmlParts.join(\"\");\n  tbody.querySelectorAll(\"tr.main-row\").forEach(tr\
    \ => {\n    tr.addEventListener(\"click\", () => {\n      const k = tr.dataset.key;\n\
    \      if (state.expanded.has(k)) state.expanded.delete(k);\n      else state.expanded.add(k);\n\
    \      renderTable();\n    });\n  });\n}\n\ndocument.getElementById(\"search\"\
    ).addEventListener(\"input\", e => {\n  state.search = e.target.value;\n  renderTable();\n\
    });\ndocument.querySelectorAll(\"#scope-buttons button\").forEach(btn => {\n \
    \ btn.addEventListener(\"click\", () => {\n    state.scope = btn.dataset.scope;\n\
    \    document.querySelectorAll(\"#scope-buttons button\").forEach(b => b.classList.toggle(\"\
    active\", b === btn));\n    renderTable();\n  });\n});\ndocument.querySelectorAll(\"\
    #metric-buttons button\").forEach(btn => {\n  btn.addEventListener(\"click\",\
    \ () => {\n    state.metric = btn.dataset.metric;\n    document.querySelectorAll(\"\
    #metric-buttons button\").forEach(b => b.classList.toggle(\"active\", b === btn));\n\
    \    renderTable();\n  });\n});\ndocument.querySelectorAll(\"thead th[data-sort]\"\
    ).forEach(th => {\n  th.addEventListener(\"click\", () => {\n    const key = th.dataset.sort;\n\
    \    if (state.sortKey === key) state.sortDir *= -1;\n    else {\n      state.sortKey\
    \ = key;\n      state.sortDir = key.startsWith(\"ratio_\") ? -1 : 1;\n    }\n\
    \    renderTable();\n  });\n});\n\nrenderEnvAndSummary();\nrenderCategories();\n\
    renderTable();\n</script>\n</body>\n</html>\n\"\"\"\n\n\ndef render_html(data):\n\
    \    raw_json = json.dumps(data, ensure_ascii=False).replace(\"</\", \"<\\\\/\"\
    )\n    return HTML_TEMPLATE.replace(\"__BENCHMARK_JSON__\", raw_json)\n\n\ndef\
    \ render_all(\n    json_path=DEFAULT_JSON,\n    md_path=DEFAULT_MD,\n    html_path=DEFAULT_HTML,\n\
    ):\n    data = json.loads(Path(json_path).read_text(encoding=\"utf-8\"))\n   \
    \ md_path = Path(md_path)\n    html_path = Path(html_path)\n    md_path.parent.mkdir(parents=True,\
    \ exist_ok=True)\n    html_path.parent.mkdir(parents=True, exist_ok=True)\n  \
    \  md_path.write_text(render_markdown(data), encoding=\"utf-8\")\n    html_path.write_text(render_html(data),\
    \ encoding=\"utf-8\")\n    return md_path, html_path\n\n\ndef main():\n    parser\
    \ = argparse.ArgumentParser(description=__doc__)\n    parser.add_argument(\"--input\"\
    , type=Path, default=DEFAULT_JSON)\n    parser.add_argument(\"--md\", type=Path,\
    \ default=DEFAULT_MD)\n    parser.add_argument(\"--html\", type=Path, default=DEFAULT_HTML)\n\
    \    args = parser.parse_args()\n    if not args.input.exists():\n        print(f\"\
    Input JSON not found: {args.input}\", file=sys.stderr)\n        return 1\n   \
    \ md_path, html_path = render_all(args.input, args.md, args.html)\n    print(f\"\
    wrote: {md_path}\")\n    print(f\"wrote: {html_path}\")\n    return 0\n\n\nif\
    \ __name__ == \"__main__\":\n    sys.exit(main())\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/benchmark/render.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/benchmark/render.py
layout: document
redirect_from:
- /library/library-checker-submitcode/benchmark/render.py
- /library/library-checker-submitcode/benchmark/render.py.html
title: library-checker-submitcode/benchmark/render.py
---
