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
    - https://judge.yosupo.jp/problem/static_range_frequency
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/static_range_frequency\n# include:\
    \ algorithm_library/python/data_structure/MargeSortTree.py\n\n\ndef main():\n\
    \    _, q = map(int, readline().split())\n    count = range_frequency(map(int,\
    \ readline().split()))\n    ans = []\n    for _ in range(q):\n        l, r, x\
    \ = map(int, readline().split())\n        ans.append(str(count(l, r, x)))\n  \
    \  sys.stdout.write(\"\\n\".join(ans) + (\"\\n\" if ans else \"\"))\n\n\nif __name__\
    \ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/data_structure/static_range_frequency_positions.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/data_structure/static_range_frequency_positions.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/data_structure/static_range_frequency_positions.py
- /library/library-checker-submitcode/pypy/src/data_structure/static_range_frequency_positions.py.html
title: library-checker-submitcode/pypy/src/data_structure/static_range_frequency_positions.py
---
