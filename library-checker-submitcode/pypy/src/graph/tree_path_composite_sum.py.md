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
    - https://judge.yosupo.jp/problem/tree_path_composite_sum
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/tree_path_composite_sum\n# include:\
    \ algorithm_library/python/graph/Rerooting.py\n\n\ndef main():\n    N = int(readline())\n\
    \n    # \u72B6\u614B\u306E\u4E0A\u4F4D\u30D3\u30C3\u30C8\u306B\u7DCF\u548C\u3001\
    \u4E0B\u4F4D\u30D3\u30C3\u30C8\u306B\u9802\u70B9\u6570\u3092\u683C\u7D0D\u3059\
    \u308B\u3002\n    # \u9802\u70B9\u6570\u306F\u4F75\u5408\u5F8C\u3082 N \u4EE5\u4E0B\
    \u306A\u306E\u3067\u3001\u52A0\u7B97\u3067\u4E0A\u4F4D\u30D3\u30C3\u30C8\u306B\
    \u7E70\u308A\u4E0A\u304C\u3089\u306A\u3044\u3002\n    count_bits = N.bit_length()\n\
    \    count_mask = (1 << count_bits) - 1\n    packed_mod = mod << count_bits\n\
    \    vertex_state = [(value << count_bits) | 1 for value in map(int, readline().split())]\n\
    \n    # \u8FBA\u306E\u4FC2\u6570\u3082\u3001\u3069\u3061\u3089\u3082 mod \u672A\
    \u6E80\u306A\u306E\u3067\u4E00\u3064\u306E\u6574\u6570\u306B\u683C\u7D0D\u3059\
    \u308B\u3002\n    coefficient_bits = mod.bit_length()\n    coefficient_mask =\
    \ (1 << coefficient_bits) - 1\n    g = [[] for _ in range(N)]\n    for _ in range(N\
    \ - 1):\n        u, v, b, c = map(int, readline().split())\n        weight = (b\
    \ << coefficient_bits) | c\n        g[u].append((v, weight))\n        g[v].append((u,\
    \ weight))\n\n    def merge(a, b):\n        return (a + b) % packed_mod\n\n  \
    \  def add_vertex(x, v):\n        return (x + vertex_state[v]) % packed_mod\n\n\
    \    def add_edge(x, weight):\n        b = weight >> coefficient_bits\n      \
    \  c = weight & coefficient_mask\n        total = x >> count_bits\n        count\
    \ = x & count_mask\n        total = (b * total + c * count) % mod\n        return\
    \ (total << count_bits) | count\n\n    ans = rerooting(g, 0, merge, add_vertex,\
    \ add_edge, return_subtrees=False)\n    print(\" \".join([str(x >> count_bits)\
    \ for x in ans]))\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/pypy/src/graph/tree_path_composite_sum.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/pypy/src/graph/tree_path_composite_sum.py
layout: document
redirect_from:
- /library/library-checker-submitcode/pypy/src/graph/tree_path_composite_sum.py
- /library/library-checker-submitcode/pypy/src/graph/tree_path_composite_sum.py.html
title: library-checker-submitcode/pypy/src/graph/tree_path_composite_sum.py
---
