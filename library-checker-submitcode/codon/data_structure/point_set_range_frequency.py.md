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
    - https://judge.yosupo.jp/problem/point_set_range_frequency
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/point_set_range_frequency\n# include:\
    \ algorithm_library/codon/data_structure/SortedSet.py\n\n\ndef main():\n    nq\
    \ = ms()\n    n, q = nq[0], nq[1]\n    a = ms()\n    init_pos: dict[int, list[int]]\
    \ = {}\n    for i, x in enumerate(a):\n        if x in init_pos:\n           \
    \ init_pos[x].append(i)\n        else:\n            init_pos[x] = [i]\n    pos:\
    \ dict[int, SortedSet] = {x: SortedSet(idxs) for x, idxs in init_pos.items()}\n\
    \n    ans: list[str] = []\n    for _ in range(q):\n        qr = ms()\n       \
    \ if qr[0] == 0:\n            k, v = qr[1], qr[2]\n            old = a[k]\n  \
    \          if old == v:\n                continue\n            pos[old].discard(k)\n\
    \            a[k] = v\n            if v in pos:\n                pos[v].add(k)\n\
    \            else:\n                pos[v] = SortedSet([k])\n        else:\n \
    \           l, r, x = qr[1], qr[2], qr[3]\n            if x in pos:\n        \
    \        s = pos[x]\n                ans.append(str(s.index(r) - s.index(l)))\n\
    \            else:\n                ans.append(\"0\")\n\n    if ans:\n       \
    \ sys.stdout.write(\"\\n\".join(ans) + \"\\n\")\n\n\nif __name__ == \"__main__\"\
    :\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/point_set_range_frequency.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/point_set_range_frequency.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/point_set_range_frequency.py
- /library/library-checker-submitcode/codon/data_structure/point_set_range_frequency.py.html
title: library-checker-submitcode/codon/data_structure/point_set_range_frequency.py
---
