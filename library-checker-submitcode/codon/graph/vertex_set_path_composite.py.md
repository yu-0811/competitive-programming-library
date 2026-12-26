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
    \ algorithm_library/codon/graph/LCA.py\n# include: algorithm_library/codon/data_structure/Segtree.py\n\
    \n\n# \u9806\u65B9\u5411\u3068\u9006\u65B9\u5411\u3067\u50BE\u304D\u306F\u540C\
    \u3058\u306A\u306E\u3067\u3001\u5207\u7247\u3060\u3051\u4E21\u65B9\u5411\u3092\
    \u6301\u3064\u3002\ndef compose(left: tuple[int, int, int], right: tuple[int,\
    \ int, int]) -> tuple[int, int, int]:\n    a, b, rev_b = left\n    c, d, rev_d\
    \ = right\n    return a * c % mod, (b * c + d) % mod, (rev_d * a + rev_b) % mod\n\
    \n\ndef main():\n    nq = ms()\n    n, q = nq[0], nq[1]\n    functions: list[tuple[int,\
    \ int, int]] = []\n    for _ in range(n):\n        ab = ms()\n        functions.append((ab[0],\
    \ ab[1], ab[1]))\n    edges: list[tuple[int, int]] = []\n    for _ in range(n\
    \ - 1):\n        uv = ms()\n        edges.append((uv[0], uv[1]))\n    tree = LCA(n,\
    \ edges)\n    seg = segtree([functions[v] for v in tree.order], compose, (1, 0,\
    \ 0))\n    ans: list[str] = []\n    for _ in range(q):\n        query = ms()\n\
    \        t, u, v, x = query[0], query[1], query[2], query[3]\n        if t ==\
    \ 0:\n            seg.set(tree.tin[u], (v, x, x))\n        else:\n           \
    \ for l, r in tree.path_segments(u, v, directed=True):\n                if l <\
    \ r:\n                    a, b, _ = seg.prod(l, r)\n                else:\n  \
    \                  a, _, b = seg.prod(r, l)\n                x = (a * x + b) %\
    \ mod\n            ans.append(str(x))\n    if ans:\n        sys.stdout.write(\"\
    \\n\".join(ans) + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/vertex_set_path_composite.py
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/vertex_set_path_composite.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/vertex_set_path_composite.py
- /library/library-checker-submitcode/codon/graph/vertex_set_path_composite.py.html
title: library-checker-submitcode/codon/graph/vertex_set_path_composite.py
---
