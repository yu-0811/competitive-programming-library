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
    \ algorithm_library/python/data_structure/SortedSet.py\n\n\ndef main():\n    n,\
    \ q = map(int, readline().split())\n    a = list(map(int, readline().split()))\n\
    \    init_pos = {}\n    for i, x in enumerate(a):\n        init_pos.setdefault(x,\
    \ []).append(i)\n    pos = {x: SortedSet(idxs) for x, idxs in init_pos.items()}\n\
    \n    ans = []\n    for _ in range(q):\n        query = list(map(int, readline().split()))\n\
    \        if query[0] == 0:\n            k, v = query[1], query[2]\n          \
    \  old = a[k]\n            if old == v:\n                continue\n          \
    \  pos[old].discard(k)\n            a[k] = v\n            s = pos.get(v)\n   \
    \         if s is None:\n                pos[v] = SortedSet([k])\n           \
    \ else:\n                s.add(k)\n        else:\n            l, r, x = query[1],\
    \ query[2], query[3]\n            s = pos.get(x)\n            ans.append(str(s.index(r)\
    \ - s.index(l)) if s is not None else \"0\")\n\n    if ans:\n        print(\"\\\
    n\".join(ans))\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/data_structure/point_set_range_frequency.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/data_structure/point_set_range_frequency.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/data_structure/point_set_range_frequency.py
- /library/library-checker-submitcode/pypy/src/data_structure/point_set_range_frequency.py.html
title: library-checker-submitcode/pypy/src/data_structure/point_set_range_frequency.py
---
