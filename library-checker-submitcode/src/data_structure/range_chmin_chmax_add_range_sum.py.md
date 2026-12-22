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
    \    data = list(map(int, sys.stdin.buffer.read().split()))\n    N, Q = data[0],\
    \ data[1]\n    seg = SegtreeBeats(data[2 : 2 + N])\n    ans = []\n    i = 2 +\
    \ N\n    end = len(data)\n    while i < end:\n        t = data[i]\n        if\
    \ t == 0:\n            seg.range_chmin(data[i + 1], data[i + 2], data[i + 3])\n\
    \            i += 4\n        elif t == 1:\n            seg.range_chmax(data[i\
    \ + 1], data[i + 2], data[i + 3])\n            i += 4\n        elif t == 2:\n\
    \            seg.range_add(data[i + 1], data[i + 2], data[i + 3])\n          \
    \  i += 4\n        else:\n            ans.append(str(seg.range_sum(data[i + 1],\
    \ data[i + 2])))\n            i += 3\n    sys.stdout.write(\"\\n\".join(ans) +\
    \ (\"\\n\" if ans else \"\"))\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/src/data_structure/range_chmin_chmax_add_range_sum.py
  requiredBy: []
  timestamp: '2026-12-22 21:25:17+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/src/data_structure/range_chmin_chmax_add_range_sum.py
layout: document
redirect_from:
- /library/library-checker-submitcode/src/data_structure/range_chmin_chmax_add_range_sum.py
- /library/library-checker-submitcode/src/data_structure/range_chmin_chmax_add_range_sum.py.html
title: library-checker-submitcode/src/data_structure/range_chmin_chmax_add_range_sum.py
---
