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
  code: "# n: \u5909\u6570\u6570\n# clause: \u8981\u7D20 (i, f, j, g) \u306F (x[i]\
    \ == f) or (x[j] == g) 0-indexed\n# \u6E80\u305F\u3059T/F\u306E\u7D44\u304C\u3042\
    \u308C\u3070\u305D\u308C\u3092\u3001\u306A\u3051\u308C\u3070None\u3092\u8FD4\u3059\
    \ndef two_sat(n: int, clause):\n    N = 2 * n\n    s = [0] * (N + 1)\n    # \u7BC0\
    \u3092 2 \u56DE\u8D70\u67FB\u3057\u3001\u542B\u610F\u30B0\u30E9\u30D5\u3092 CSR\
    \ \u306B\u76F4\u63A5\u66F8\u304D\u8FBC\u3080\u3002\n    clauses = clause if isinstance(clause,\
    \ list) else list(clause)\n    for i, f, j, g in clauses:\n        s[2 * i + (not\
    \ f)] += 1\n        s[2 * j + (not g)] += 1\n    for i in range(N):\n        s[i\
    \ + 1] += s[i]\n    to = Array[int](s[N])\n    for i, f, j, g in clauses:\n  \
    \      a, b = 2 * i + (not f), 2 * j + (not g)\n        s[a] -= 1\n        to[s[a]]\
    \ = b ^ 1\n        s[b] -= 1\n        to[s[b]] = a ^ 1\n    d = [-1] * N  # \u672A\
    \u8A2A\u554F: -1\u3001\u63A2\u7D22\u4E2D: S \u5185\u306E\u4F4D\u7F6E\u3001\u78BA\
    \u5B9A\u6E08\u307F: N \u4EE5\u4E0A\n    S, P = List[int](N), List[int](N)  # S:\
    \ \u672A\u78BA\u5B9A\u306E\u9802\u70B9\u3001P: \u6210\u5206\u306E\u6839\u5019\u88DC\
    \u306E\u4F4D\u7F6E\n    st = List[int](N)\n    k = N\n    for r in range(N):\n\
    \        if d[r] != -1:\n            continue\n        if s[r] == s[r + 1]:\n\
    \            d[r] = k\n            k += 1\n            continue\n        st.append(r)\n\
    \        while st:\n            v = st.pop()\n            if v < 0:  # ~v \u306F\
    \u5E30\u308A\u304C\u3051\n                if P[-1] == d[~v]:\n               \
    \     b = P.pop()\n                    while len(S) > b:\n                   \
    \     u = S.pop()\n                        d[u] = k\n                        if\
    \ d[u ^ 1] == k:\n                            return None\n                  \
    \  k += 1\n            elif d[v] == -1:\n                d[v] = len(S)\n     \
    \           S.append(v)\n                P.append(d[v])\n                st.append(~v)\n\
    \                # \u96A3\u63A5\u30EA\u30B9\u30C8\u306E\u30B9\u30E9\u30A4\u30B9\
    \u3092\u4F5C\u3089\u305A\u3001\u78BA\u5B9A\u6E08\u307F\u306E\u6210\u5206\u306F\
    \u98DB\u3070\u3059\u3002\n                for i in range(s[v], s[v + 1]):\n  \
    \                  u = to[i]\n                    if d[u] < N:\n             \
    \           st.append(u)\n            else:\n                while P[-1] > d[v]:\n\
    \                    P.pop()\n    return [d[2 * i] > d[2 * i + 1] for i in range(n)]\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/techniques/2-SAT.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/techniques/2-SAT.py
layout: document
redirect_from:
- /library/algorithm_library/codon/techniques/2-SAT.py
- /library/algorithm_library/codon/techniques/2-SAT.py.html
title: algorithm_library/codon/techniques/2-SAT.py
---
