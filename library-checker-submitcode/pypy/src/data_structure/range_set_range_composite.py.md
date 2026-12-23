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
    - https://judge.yosupo.jp/problem/range_set_range_composite
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/range_set_range_composite\n# include:\
    \ algorithm_library/python/data_structure/LazySegtree.py\n\n\ndef main():\n  \
    \  n, q = map(int, readline().split())\n    values = []\n    for _ in range(n):\n\
    \        a, b = map(int, readline().split())\n        values.append((a, b, 1))\n\
    \n    pow_a = [0] * 21\n    pow_b = [0] * 21\n    cache_c = -2\n    cache_d =\
    \ -2\n    cache_max = 0\n\n    def combine(left, right):\n        a1, b1, l1 =\
    \ left\n        a2, b2, l2 = right\n        return a2 * a1 % mod, (a2 * b1 + b2)\
    \ % mod, l1 + l2\n\n    def mapping(f, v):\n        nonlocal cache_c, cache_d,\
    \ cache_max\n        c, d = f\n        if c == -1:\n            return v\n   \
    \     length = v[2]\n        if length == 0:\n            return 1, 0, 0\n   \
    \     if length == 1:\n            return c, d, 1\n        if c != cache_c or\
    \ d != cache_d:\n            cache_c = c\n            cache_d = d\n          \
    \  pow_a[0] = c\n            pow_b[0] = d\n            cache_max = 0\n       \
    \ need = length.bit_length() - 1\n        while cache_max < need:\n          \
    \  pa = pow_a[cache_max]\n            pb = pow_b[cache_max]\n            cache_max\
    \ += 1\n            pow_a[cache_max] = pa * pa % mod\n            pow_b[cache_max]\
    \ = (pa * pb + pb) % mod\n        if (length & (length - 1)) == 0:\n         \
    \   return pow_a[need], pow_b[need], length\n        ra, rb = 1, 0\n        k\
    \ = length\n        bit = 0\n        while k:\n            if k & 1:\n       \
    \         pa = pow_a[bit]\n                pb = pow_b[bit]\n                ra\
    \ = pa * ra % mod\n                rb = (pa * rb + pb) % mod\n            k >>=\
    \ 1\n            bit += 1\n        return ra, rb, length\n\n    def composition(f,\
    \ g):\n        return g if f[0] == -1 else f\n\n    tree = lazy_segtree(values,\
    \ combine, (1, 0, 0), mapping, composition, (-1, 0))\n    ans = []\n    for _\
    \ in range(q):\n        query = list(map(int, readline().split()))\n        if\
    \ query[0] == 0:\n            tree.apply(query[1], query[2], (query[3], query[4]))\n\
    \        else:\n            a, b, _ = tree.prod(query[1], query[2])\n        \
    \    ans.append(str((a * query[3] + b) % mod))\n    if ans:\n        print(\"\\\
    n\".join(ans))\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/data_structure/range_set_range_composite.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/data_structure/range_set_range_composite.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/data_structure/range_set_range_composite.py
- /library/library-checker-submitcode/pypy/src/data_structure/range_set_range_composite.py.html
title: library-checker-submitcode/pypy/src/data_structure/range_set_range_composite.py
---
