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
    - https://judge.yosupo.jp/problem/vertex_set_path_composite
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/vertex_set_path_composite\n# include:\
    \ algorithm_library/python/graph/LCA.py\n# include: algorithm_library/python/data_structure/Segtree.py\n\
    \n\n# \u9806\u65B9\u5411\u3068\u9006\u65B9\u5411\u3067\u50BE\u304D\u306F\u540C\
    \u3058\u306A\u306E\u3067\u3001\u5207\u7247\u3060\u3051\u4E21\u65B9\u5411\u3092\
    \u6301\u3064\u3002\ndef compose(left, right):\n    a, b, rev_b = left\n    c,\
    \ d, rev_d = right\n    return a * c % mod, (b * c + d) % mod, (rev_d * a + rev_b)\
    \ % mod\n\n\ndef main():\n    n, q = map(int, readline().split())\n    functions\
    \ = []\n    for _ in range(n):\n        a, b = map(int, readline().split())\n\
    \        functions.append((a, b, b))\n    edges = (map(int, readline().split())\
    \ for _ in range(n - 1))\n    tree = LCA(n, edges)\n    seg = segtree([functions[v]\
    \ for v in tree.order], compose, (1, 0, 0))\n    ans = []\n    for _ in range(q):\n\
    \        t, u, v, x = map(int, readline().split())\n        if t == 0:\n     \
    \       seg.set(tree.tin[u], (v, x, x))\n        else:\n            for l, r in\
    \ tree.path_segments(u, v, directed=True):\n                if l < r:\n      \
    \              a, b, _ = seg.prod(l, r)\n                else:\n             \
    \       a, _, b = seg.prod(r, l)\n                x = (a * x + b) % mod\n    \
    \        ans.append(str(x))\n    if ans:\n        sys.stdout.write(\"\\n\".join(ans)\
    \ + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/graph/vertex_set_path_composite.py
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/graph/vertex_set_path_composite.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/graph/vertex_set_path_composite.py
- /library/library-checker-submitcode/pypy/src/graph/vertex_set_path_composite.py.html
title: library-checker-submitcode/pypy/src/graph/vertex_set_path_composite.py
---
