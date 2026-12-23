---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: py
  _verificationStatusIcon: ':warning:'
  attributes:
    PROBLEM: '{problems[0]}\n{result}"'
    links:
    - https://judge\.yosupo\.jp/problem/\w+
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "\"\"\"Build standalone submissions from the template, libraries, and problem\
    \ code.\"\"\"\n\nimport argparse\nimport ast\nimport re\nimport subprocess\nimport\
    \ sys\nfrom pathlib import Path\n\nBASE = Path(__file__).resolve().parent\nROOT\
    \ = BASE.parent\nPYPY_BASE = BASE / \"pypy\"\nSOURCES = PYPY_BASE / \"src\"\n\
    INCLUDE = re.compile(r\"^# include: (.+)$\", re.MULTILINE)\nPROBLEM = re.compile(\n\
    \    r\"^# problem: (https://judge\\.yosupo\\.jp/problem/\\w+)$\", re.MULTILINE\n\
    )\n\nBIT_COUNT_COMPAT = \"\"\"# Library Checker \u306E PyPy 3.9 \u7528\u300216\
    \ \u30D3\u30C3\u30C8\u305A\u3064 1 \u306E\u500B\u6570\u3092\u6570\u3048\u308B\u3002\
    \n_lc_popcount16 = [0]\nfor _ in range(16):\n    _lc_popcount16 += [x + 1 for\
    \ x in _lc_popcount16]\n\n\ndef _lc_bit_count(x):\n    x = abs(x)\n    count =\
    \ 0\n    while x >= 65536:\n        count += _lc_popcount16[x & 65535]\n     \
    \   x >>= 16\n    return count + _lc_popcount16[x]\n\"\"\"\n\n\ndef adapt_bit_count(body):\n\
    \    \"\"\"Replace integer .bit_count() calls only in standalone submissions.\"\
    \"\"\n    if \"bit_count\" not in body:\n        return body\n\n    # AST \u306E\
    \u5217\u756A\u53F7\u306F UTF-8 \u306E\u30D0\u30A4\u30C8\u5358\u4F4D\u3002\u547C\
    \u3073\u51FA\u3057\u4EE5\u5916\u306E\u66F8\u5F0F\u3084\u30B3\u30E1\u30F3\u30C8\
    \u3092\u4FDD\u3064\u3002\n    code = bytearray(body, \"utf-8\")\n    offsets =\
    \ [0]\n    for line in code.splitlines(keepends=True):\n        offsets.append(offsets[-1]\
    \ + len(line))\n    edits = []\n    for node in ast.walk(ast.parse(body)):\n \
    \       if not (\n            isinstance(node, ast.Call)\n            and isinstance(node.func,\
    \ ast.Attribute)\n            and node.func.attr == \"bit_count\"\n          \
    \  and not node.args\n            and not node.keywords\n        ):\n        \
    \    continue\n        value = node.func.value\n        start = offsets[node.lineno\
    \ - 1] + node.col_offset\n        end = offsets[node.end_lineno - 1] + node.end_col_offset\n\
    \        left = offsets[value.lineno - 1] + value.col_offset\n        right =\
    \ offsets[value.end_lineno - 1] + value.end_col_offset\n        edits.append((start,\
    \ left, b\"_lc_bit_count(\"))\n        edits.append((right, end, b\")\"))\n  \
    \  if not edits:\n        return body\n    for start, end, replacement in sorted(edits,\
    \ reverse=True):\n        code[start:end] = replacement\n    return BIT_COUNT_COMPAT\
    \ + \"\\n\\n\" + code.decode(\"utf-8\")\n\n\ndef render(source):\n    included\
    \ = set()\n\n    def expand(path, selection=\"\"):\n        path = path.resolve()\n\
    \        key = (path, selection)\n        if key in included:\n            return\
    \ \"\"\n        included.add(key)\n        content = path.read_text(encoding=\"\
    utf-8\").rstrip()\n        if selection:\n            name, _, occurrence = selection.partition(\"\
    :\")\n            definitions = [\n                node\n                for node\
    \ in ast.parse(content).body\n                if isinstance(node, ast.ClassDef)\
    \ and node.name == name\n            ]\n            index = int(occurrence or\
    \ \"1\") - 1\n            if not 0 <= index < len(definitions):\n            \
    \    raise ValueError(f\"Class not found in {path}: {selection}\")\n         \
    \   node = definitions[index]\n            start = node.decorator_list[0].lineno\
    \ if node.decorator_list else node.lineno\n            content = \"\\n\".join(content.splitlines()[start\
    \ - 1 : node.end_lineno])\n        lines = content.splitlines(keepends=True)\n\
    \        chunks = []\n        cursor = 0\n        for node in ast.parse(content).body:\n\
    \            if not isinstance(node, ast.ImportFrom) or not node.module:\n   \
    \             continue\n            if not node.module.startswith(\"algorithm_library.python.\"\
    ):\n                continue\n            parts = node.module.split(\".\")\n \
    \           dependency = ROOT.joinpath(*parts).with_suffix(\".py\")\n        \
    \    if node.level or any(alias.asname or alias.name == \"*\" for alias in node.names):\n\
    \                raise ValueError(f\"Unsupported library import in {path}: {ast.unparse(node)}\"\
    )\n            chunks.extend(lines[cursor : node.lineno - 1])\n            chunks.append(expand(dependency)\
    \ + \"\\n\")\n            cursor = node.end_lineno\n        chunks.extend(lines[cursor:])\n\
    \        return \"\\n\".join(\n            [\n                f\"# BEGIN LIBRARY:\
    \ {path.relative_to(ROOT).as_posix()}\",\n                \"\".join(chunks).rstrip(),\n\
    \                \"# END LIBRARY\",\n            ]\n        )\n\n    def include(match):\n\
    \        path, _, selection = match.group(1).strip().partition(\":\")\n      \
    \  return expand(ROOT / path, selection)\n\n    template = (PYPY_BASE / \"template.py\"\
    ).read_text(encoding=\"utf-8\").rstrip()\n    body = INCLUDE.sub(include, source.read_text(encoding=\"\
    utf-8\")).rstrip()\n    body = adapt_bit_count(body)\n    origin = source.relative_to(BASE).as_posix()\n\
    \    result = (\n        f\"{template}\\n# Generated by generate.py; edit {origin}\
    \ instead.\\n\\n{body}\\n\"\n    )\n    compile(result, str(source), \"exec\"\
    )\n    return result\n\n\ndef main():\n    parser = argparse.ArgumentParser(description=__doc__)\n\
    \    mode = parser.add_mutually_exclusive_group()\n    mode.add_argument(\n  \
    \      \"--check\",\n        action=\"store_true\",\n        help=\"report outdated\
    \ submissions without writing\",\n    )\n    mode.add_argument(\n        \"--stage\"\
    , action=\"store_true\", help=\"stage generated submissions for commit\"\n   \
    \ )\n    args = parser.parse_args()\n    outdated = False\n    for source in sorted(SOURCES.rglob(\"\
    *.py\")):\n        relative = source.relative_to(SOURCES)\n        result = render(source)\n\
    \        problems = PROBLEM.findall(source.read_text(encoding=\"utf-8\"))\n  \
    \      if len(problems) != 1:\n            print(\n                f\"Expected\
    \ one # problem: URL in {source.relative_to(ROOT)}\",\n                file=sys.stderr,\n\
    \            )\n            return 1\n        output = PYPY_BASE / relative.with_suffix(\"\
    .test.py\")\n        content = f\"# verification-helper: PROBLEM {problems[0]}\\\
    n{result}\"\n        if output.exists() and output.read_text(encoding=\"utf-8\"\
    ) == content:\n            continue\n        if args.check:\n            print(f\"\
    outdated: {output.relative_to(ROOT)}\", file=sys.stderr)\n            outdated\
    \ = True\n        else:\n            output.parent.mkdir(parents=True, exist_ok=True)\n\
    \            output.write_text(content, encoding=\"utf-8\")\n            if args.stage:\n\
    \                subprocess.run([\"git\", \"-C\", str(ROOT), \"add\", \"--\",\
    \ str(output)], check=True)\n            print(f\"generated: {output.relative_to(ROOT)}\"\
    )\n    if outdated:\n        print(\"Run: python3 library-checker-submitcode/generate.py\"\
    , file=sys.stderr)\n        return 1\n    return 0\n\n\nif __name__ == \"__main__\"\
    :\n    sys.exit(main())\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/generate.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/generate.py
layout: document
redirect_from:
- /library/library-checker-submitcode/generate.py
- /library/library-checker-submitcode/generate.py.html
title: library-checker-submitcode/generate.py
---
