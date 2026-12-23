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
    - https://judge.yosupo.jp/problem/lcm_convolution
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/lcm_convolution\n# include: algorithm_library/python/math/PIE.py\n\
    \n\ndef main():\n    n = int(readline())\n    a = [0] + list(map(int, readline().split()))\n\
    \    b = [0] + list(map(int, readline().split()))\n    sieve = PIE(n)\n\n    fa\
    \ = [0] * (n + 1)\n    fb = [0] * (n + 1)\n    for d in range(1, n + 1):\n   \
    \     ad = a[d]\n        bd = b[d]\n        if ad:\n            for k in range(d,\
    \ n + 1, d):\n                fa[k] += ad\n        if bd:\n            for k in\
    \ range(d, n + 1, d):\n                fb[k] += bd\n\n    h = [0] * (n + 1)\n\
    \    for k in range(1, n + 1):\n        h[k] = (fa[k] % mod) * (fb[k] % mod) %\
    \ mod\n\n    mu = sieve.mebius\n    ans = [0] * (n + 1)\n    for m in range(1,\
    \ n + 1):\n        mum = mu[m]\n        if not mum:\n            continue\n  \
    \      if mum == 1:\n            for d in range(1, n // m + 1):\n            \
    \    ans[d * m] += h[d]\n        else:\n            for d in range(1, n // m +\
    \ 1):\n                ans[d * m] -= h[d]\n\n    print(*(x % mod for x in ans[1:]))\n\
    \n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/math/lcm_convolution.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/math/lcm_convolution.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/math/lcm_convolution.py
- /library/library-checker-submitcode/pypy/src/math/lcm_convolution.py.html
title: library-checker-submitcode/pypy/src/math/lcm_convolution.py
---
