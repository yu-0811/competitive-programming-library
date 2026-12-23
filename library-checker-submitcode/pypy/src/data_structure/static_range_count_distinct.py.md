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
    - https://judge.yosupo.jp/problem/static_range_count_distinct
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/static_range_count_distinct\n\
    # include: algorithm_library/python/data_structure/WaveletMatrix.py\n\n\ndef main():\n\
    \    N, Q = map(int, readline().split())\n    last = {}\n    prev = []\n    for\
    \ i, x in enumerate(map(int, readline().split())):\n        prev.append(last.get(x,\
    \ -1))\n        last[x] = i\n    wm = WaveletMatrix(prev)\n    ans = []\n    for\
    \ _ in range(Q):\n        l, r = map(int, readline().split())\n        # \u76F4\
    \u524D\u306E\u51FA\u73FE\u4F4D\u7F6E\u304C l \u672A\u6E80\u306A\u3089\u3001\u3053\
    \u306E\u533A\u9593\u3067\u306E\u6700\u521D\u306E\u51FA\u73FE\u3002\n        ans.append(str(wm.count_lt(l,\
    \ r, l)))\n    sys.stdout.write(\"\\n\".join(ans) + (\"\\n\" if ans else \"\"\
    ))\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/data_structure/static_range_count_distinct.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/data_structure/static_range_count_distinct.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/data_structure/static_range_count_distinct.py
- /library/library-checker-submitcode/pypy/src/data_structure/static_range_count_distinct.py.html
title: library-checker-submitcode/pypy/src/data_structure/static_range_count_distinct.py
---
