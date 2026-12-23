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
    - https://judge.yosupo.jp/problem/bipartitematching
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/bipartitematching\n# include:\
    \ algorithm_library/codon/graph/hopcroft_karp.py\n\n\ndef main():\n    nme = ms()\n\
    \    n, m, e = nme[0], nme[1], nme[2]\n    g: list[list[int]] = [[] for _ in range(n)]\n\
    \    for _ in range(e):\n        uv = ms()\n        g[uv[0]].append(uv[1])\n \
    \   p = hopcroft_karp(g, m)\n    ans: list[str] = [f\"{u} {v}\" for u, v in enumerate(p)\
    \ if v >= 0]\n    sys.stdout.write(f\"{len(ans)}\\n\")\n    if ans:\n        sys.stdout.write(\"\
    \\n\".join(ans) + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/bipartitematching_hopcroft_karp.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/bipartitematching_hopcroft_karp.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/bipartitematching_hopcroft_karp.py
- /library/library-checker-submitcode/codon/graph/bipartitematching_hopcroft_karp.py.html
title: library-checker-submitcode/codon/graph/bipartitematching_hopcroft_karp.py
---
