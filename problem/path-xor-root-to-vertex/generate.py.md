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
  code: "\"\"\"\u554F\u984C\u306E\u5165\u529B\u3068\u671F\u5F85\u51FA\u529B\u3092\
    \ in/ \u3068 out/ \u306B\u751F\u6210\u3059\u308B\u3002\"\"\"\n\nfrom pathlib import\
    \ Path\nfrom random import Random\n\nROOT = Path(__file__).resolve().parent\n\
    MAX_N = 300_000\n\n\ndef cases():\n    yield \"sample_1\", \"1101\", [1, 1, 2]\n\
    \    yield \"sample_2\", \"1101011011\", [1, 1, 2, 2, 3, 4, 4, 7, 7]\n    for\
    \ bits in (\"00\", \"01\", \"10\", \"11\"):\n        yield f\"min_{bits}\", bits,\
    \ [1]\n\n    yield \"leading_zeros\", \"000010110101\", [1, 2, 3, 4, 4, 5, 7,\
    \ 6, 8, 8, 9]\n    yield \"cancel\", \"001100\", [1, 1, 2, 3, 4]\n    yield \"\
    carry\", \"101111110111111111\", range(1, 18)\n    yield \"modulo\", \"10110100\"\
    \ * 10, range(1, 80)\n\n    rng = Random(919)\n\n    def bits_for(n):\n      \
    \  return \"\".join(rng.choices(\"01\", k=n))\n\n    n = MAX_N\n    yield \"star\"\
    , bits_for(n), [1] * (n - 1)\n    yield \"binary\", \"1\" * (n - 1), [v // 2 for\
    \ v in range(2, n)]\n    yield \"random_tree\", bits_for(n), [rng.randrange(1,\
    \ v) for v in range(2, n + 1)]\n    yield \"chain_ones\", \"1\" * n, range(1,\
    \ n)\n    yield \"chain_mixed\", \"1\" + bits_for(n - 1), range(1, n)\n\n    #\
    \ \u9577\u3044\u5E79\u306E\u9014\u4E2D\u304B\u3089\u3082\u679D\u3092\u4F38\u3070\
    \u3057\u3001\u6DF1\u3044\u4F4D\u7F6E\u3067\u306E\u5206\u5C90\u3068\u7E70\u308A\
    \u4E0A\u304C\u308A\u3092\u6DF7\u305C\u308B\u3002\n    m = n // 2\n    parents\
    \ = list(range(1, m))\n    parents.extend(rng.randrange(m // 2, v) for v in range(m\
    \ + 1, n + 1))\n    yield \"deep_branches\", bits_for(m) + \"1\" * m, parents\n\
    \n\ndef answer(bits, parents):\n    children = [[] for _ in bits]\n    for v,\
    \ p in enumerate(parents, 1):\n        children[p - 1].append(v)\n\n    # DFS\
    \ \u9806\u306B\u76F4\u524D\u306E\u30D1\u30B9\u306E\u672B\u5C3E\u3092\u524A\u308A\
    \u3001\u5171\u901A\u90E8\u5206\u306E\u4E8C\u9032\u6570\u3092\u518D\u5229\u7528\
    \u3059\u308B\u3002\n    stack = [(0, 0)]\n    value = length = result = 0\n  \
    \  while stack:\n        v, depth = stack.pop()\n        value >>= length - depth\n\
    \        value = (value << 1) | int(bits[v])\n        length = depth + 1\n   \
    \     result ^= value + 1\n        stack.extend((u, length) for u in children[v])\n\
    \    return result % 998244353\n\n\nif __name__ == \"__main__\":\n    for folder\
    \ in (\"in\", \"out\"):\n        (ROOT / folder).mkdir(exist_ok=True)\n    for\
    \ name, bits, parents in cases():\n        data = f\"{len(bits)}\\n{bits}\\n{'\
    \ '.join(map(str, parents))}\\n\"\n        (ROOT / \"in\" / f\"{name}.in\").write_text(data)\n\
    \        (ROOT / \"out\" / f\"{name}.out\").write_text(f\"{answer(bits, parents)}\\\
    n\")\n"
  dependsOn: []
  isVerificationFile: false
  path: problem/path-xor-root-to-vertex/generate.py
  requiredBy: []
  timestamp: '2026-12-19 00:30:08+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: problem/path-xor-root-to-vertex/generate.py
layout: document
redirect_from:
- /library/problem/path-xor-root-to-vertex/generate.py
- /library/problem/path-xor-root-to-vertex/generate.py.html
title: problem/path-xor-root-to-vertex/generate.py
---
