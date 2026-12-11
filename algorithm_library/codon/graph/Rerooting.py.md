---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: py
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# g[v] \u306E\u96A3\u63A5\u9806\u306B merge \u3059\u308B\u3002g[v] \u306E\
    \u8981\u7D20\u306F (\u96A3\u63A5\u9802\u70B9, \u8FBA\u306E\u60C5\u5831)\u3002\n\
    def rerooting(g, e, merge, add_vertex, add_edge, return_subtrees: Literal[bool]\
    \ = True):\n    \"\"\"\u6839\u3054\u3068\u306E\u7B54\u3048\u3092\u6C42\u3081\u308B\
    \u3002merge \u306F\u7D50\u5408\u7684\u3067\u3001e \u306F\u5358\u4F4D\u5143\u3002\
    \n\n    ans[v] \u306F v \u3092\u6839\u3068\u3059\u308B\u6728\u5168\u4F53\u306E\
    \u60C5\u5831\u3002down[v] \u3068 up[v] \u306F\u9802\u70B9 0 \u3092\u6839\u306B\
    \u3057\u305F\u3068\u304D\u3001\n    v \u3068\u89AA\u306E\u9593\u306E\u8FBA\u3092\
    \u9664\u3044\u305F v \u5074\u3001\u89AA\u5074\u306E\u60C5\u5831\u3002return_subtrees=False\
    \ \u3067\u306F ans \u3092\u8FD4\u3059\u3002\n    \"\"\"\n    n = len(g)\n    parent\
    \ = [-1] * n\n    order = [0] if n else []\n    i = 0\n    while i < len(order):\n\
    \        v = order[i]\n        i += 1\n        for u, _ in g[v]:\n           \
    \ if u != parent[v]:\n                parent[u] = v\n                order.append(u)\n\
    \n    down = [e] * n\n    into_parent = [e] * n\n    for v in reversed(order):\n\
    \        value = e\n        for u, _ in g[v]:\n            if u != parent[v]:\n\
    \                value = merge(value, into_parent[u])\n        down[v] = add_vertex(value,\
    \ v)\n        if v != 0:\n            for u, edge in g[v]:\n                if\
    \ u == parent[v]:\n                    into_parent[v] = add_edge(down[v], edge)\n\
    \                    break\n\n    ans = [e] * n\n    up = [e] * n\n    from_parent\
    \ = [e] * n\n    for v in order:\n        row = g[v]\n        degree = len(row)\n\
    \        suffix = [e] * (degree + 1)\n        for j in range(degree - 1, -1, -1):\n\
    \            u, _ = row[j]\n            value = from_parent[v] if u == parent[v]\
    \ else into_parent[u]\n            suffix[j] = merge(value, suffix[j + 1])\n \
    \       ans[v] = add_vertex(suffix[0], v)\n        prefix = e\n        for j,\
    \ (u, edge) in enumerate(row):\n            if u == parent[v]:\n             \
    \   value = from_parent[v]\n            else:\n                value = into_parent[u]\n\
    \                up[u] = add_vertex(merge(prefix, suffix[j + 1]), v)\n       \
    \         from_parent[u] = add_edge(up[u], edge)\n            prefix = merge(prefix,\
    \ value)\n\n    if return_subtrees:\n        return ans, down, up\n    return\
    \ ans\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/graph/Rerooting.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/graph/Rerooting.py
layout: document
redirect_from:
- /library/algorithm_library/codon/graph/Rerooting.py
- /library/algorithm_library/codon/graph/Rerooting.py.html
title: algorithm_library/codon/graph/Rerooting.py
---
