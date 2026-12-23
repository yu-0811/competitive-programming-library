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
    - https://judge.yosupo.jp/problem/area_of_union_of_rectangles
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/area_of_union_of_rectangles\n\
    # include: algorithm_library/python/data_structure/LazySegtree.py\n# include:\
    \ algorithm_library/python/techniques/TupleSort.py\nfrom bisect import bisect_left\n\
    \n\ndef main():\n    n = int(readline())\n    rects = []\n    ys = []\n    for\
    \ _ in range(n):\n        l, d, r, u = map(int, readline().split())\n        rects.append((l,\
    \ d, r, u))\n        ys.append(d)\n        ys.append(u)\n\n    ys = sorted(set(ys))\n\
    \    m = len(ys) - 1\n    if m <= 0:\n        print(0)\n        return\n\n   \
    \ events = []\n    for l, d, r, u in rects:\n        di = bisect_left(ys, d)\n\
    \        ui = bisect_left(ys, u)\n        events.append((l, 1, di, ui))\n    \
    \    events.append((r, -1, di, ui))\n\n    def combine(left, right):\n       \
    \ if left[0] < right[0]:\n            return left\n        if right[0] < left[0]:\n\
    \            return right\n        return left[0], left[1] + right[1]\n\n    def\
    \ mapping(f, v):\n        return v[0] + f, v[1]\n\n    def composition(f, g):\n\
    \        return f + g\n\n    init = [(0, ys[i + 1] - ys[i]) for i in range(m)]\n\
    \    tree = lazy_segtree(init, combine, (10**18, 0), mapping, composition, 0)\n\
    \    total_y = ys[-1] - ys[0]\n\n    ans = 0\n    prev_x = 0\n    first = True\n\
    \    for x, delta, di, ui in tuple_sort(events, 1):\n        if not first and\
    \ x > prev_x:\n            mn, cnt = tree.prod(0, m)\n            covered = total_y\
    \ - (cnt if mn == 0 else 0)\n            ans += covered * (x - prev_x)\n     \
    \   first = False\n        prev_x = x\n        tree.apply(di, ui, delta)\n\n \
    \   print(ans)\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/data_structure/area_of_union_of_rectangles.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/data_structure/area_of_union_of_rectangles.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/data_structure/area_of_union_of_rectangles.py
- /library/library-checker-submitcode/pypy/src/data_structure/area_of_union_of_rectangles.py.html
title: library-checker-submitcode/pypy/src/data_structure/area_of_union_of_rectangles.py
---
