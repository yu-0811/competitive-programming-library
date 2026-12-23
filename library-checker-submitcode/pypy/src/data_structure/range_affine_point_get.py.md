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
    - https://judge.yosupo.jp/problem/range_affine_point_get
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/range_affine_point_get\n# include:\
    \ algorithm_library/python/data_structure/LazySegtree.py\n\n\ndef main():\n  \
    \  n, q = map(int, readline().split())\n    a = list(map(int, readline().split()))\n\
    \n    def combine(left, right):\n        return 0\n\n    def mapping(f, x):\n\
    \        return (f[0] * x + f[1]) % mod\n\n    def composition(f, g):\n      \
    \  return f[0] * g[0] % mod, (f[0] * g[1] + f[1]) % mod\n\n    tree = lazy_segtree(a,\
    \ combine, 0, mapping, composition, (1, 0))\n    ans = []\n    for _ in range(q):\n\
    \        query = list(map(int, readline().split()))\n        if query[0] == 0:\n\
    \            tree.apply(query[1], query[2], (query[3], query[4]))\n        else:\n\
    \            ans.append(str(tree.get(query[1])))\n    if ans:\n        print(\"\
    \\n\".join(ans))\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/data_structure/range_affine_point_get.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/data_structure/range_affine_point_get.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/data_structure/range_affine_point_get.py
- /library/library-checker-submitcode/pypy/src/data_structure/range_affine_point_get.py.html
title: library-checker-submitcode/pypy/src/data_structure/range_affine_point_get.py
---
