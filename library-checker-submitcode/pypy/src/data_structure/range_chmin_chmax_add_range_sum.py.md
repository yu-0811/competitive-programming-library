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
    - https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum\n\
    # include: algorithm_library/python/data_structure/SegtreeBeats.py\n\n\ndef main():\n\
    \    N, Q = map(int, readline().split())\n    seg = SegtreeBeats(list(map(int,\
    \ readline().split())))\n    ans = []\n    for _ in range(Q):\n        q = list(map(int,\
    \ readline().split()))\n        t, l, r = q[0], q[1], q[2]\n        if t == 0:\n\
    \            seg.range_chmin(l, r, q[3])\n        elif t == 1:\n            seg.range_chmax(l,\
    \ r, q[3])\n        elif t == 2:\n            seg.range_add(l, r, q[3])\n    \
    \    else:\n            ans.append(str(seg.range_sum(l, r)))\n    sys.stdout.write(\"\
    \\n\".join(ans) + (\"\\n\" if ans else \"\"))\n\n\nif __name__ == \"__main__\"\
    :\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/data_structure/range_chmin_chmax_add_range_sum.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/data_structure/range_chmin_chmax_add_range_sum.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/data_structure/range_chmin_chmax_add_range_sum.py
- /library/library-checker-submitcode/pypy/src/data_structure/range_chmin_chmax_add_range_sum.py.html
title: library-checker-submitcode/pypy/src/data_structure/range_chmin_chmax_add_range_sum.py
---
