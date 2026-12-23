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
  code: "def hopcroft_karp(g, m):\n    # g[u] \u306F\u5DE6\u9802\u70B9 u \u306E\u96A3\
    \u63A5\u5148\u3002\u53F3\u9802\u70B9\u306F 0 \u4EE5\u4E0A m \u672A\u6E80\u3002\
    \n    # \u5DE6\u9802\u70B9\u3054\u3068\u306E\u76F8\u624B\u3092\u8FD4\u3059\u3002\
    \u672A\u30DE\u30C3\u30C1\u306F -1\u3002O((V+E)\u221AV)\n    n = len(g)\n    left\
    \ = [-1] * n\n    right = [-1] * m\n    head = [0] * (m + 1)\n    start = Array[int](n\
    \ + 1)\n    start[0] = 0\n    # \u9577\u3055 1 \u306E\u5897\u52A0\u8DEF\u306F\u6700\
    \u521D\u306E\u8D70\u67FB\u3067\u307E\u3068\u3081\u3066\u51E6\u7406\u3059\u308B\
    \u3002\n    free = 0\n    for u, row in enumerate(g):\n        start[u + 1] =\
    \ start[u] + len(row)\n        for v in row:\n            head[v] += 1\n     \
    \       if left[u] < 0 and right[v] < 0:\n                left[u] = v\n      \
    \          right[v] = u\n        if row and left[u] < 0:\n            free +=\
    \ 1\n    if not free:\n        return left\n    for v in range(m):\n        head[v\
    \ + 1] += head[v]\n    # \u9806\u65B9\u5411\u3001\u9006\u65B9\u5411\u3068\u3082\
    \ CSR \u5F62\u5F0F\u3067\u4FDD\u6301\u3059\u308B\u3002\n    to = Array[int](head[m])\n\
    \    rev = Array[int](head[m])\n    for u, row in enumerate(g):\n        for j,\
    \ v in enumerate(row):\n            to[start[u] + j] = v\n            head[v]\
    \ -= 1\n            rev[head[v]] = u\n\n    src = [v for v in range(m) if right[v]\
    \ < 0 and head[v] < head[v + 1]]\n    dist = Array[int](n)\n    que = Array[int](m)\n\
    \    starts = Array[int](free)\n    path = Array[int](n)\n    it = Array[int](n)\n\
    \    while free and src:\n        # \u7A7A\u3044\u3066\u3044\u308B\u53F3\u9802\
    \u70B9\u304B\u3089\u9006\u5411\u304D BFS\u3002\u5897\u52A0\u8DEF\u306E\u59CB\u70B9\
    \u304C\u8DDD\u96E2\u9806\u306B\u4E26\u3076\u3002\n        for u in range(n):\n\
    \            dist[u] = -1\n        for i, v in enumerate(src):\n            que[i]\
    \ = v\n        front, tail = 0, len(src)\n        size = d = 0\n        while\
    \ front < tail:\n            end = tail\n            while front < end:\n    \
    \            v = que[front]\n                front += 1\n                for e\
    \ in range(head[v], head[v + 1]):\n                    u = rev[e]\n          \
    \          if dist[u] < 0:\n                        dist[u] = d\n            \
    \            w = left[u]\n                        if w < 0:\n                \
    \            starts[size] = u\n                            size += 1\n       \
    \                 else:\n                            que[tail] = w\n         \
    \                   tail += 1\n            d += 1\n        if not size:\n    \
    \        break\n\n        # \u307E\u305A\u6700\u77ED\u5897\u52A0\u8DEF\u3092\u6975\
    \u5927\u306B\u9078\u3073\u3001\u6B8B\u3063\u305F\u9802\u70B9\u3067\u3088\u308A\
    \u9577\u3044\u7D4C\u8DEF\u3082\u63A2\u3059\u3002\n        for i in range(size):\n\
    \            s = starts[i]\n            path[0] = s\n            it[s] = start[s]\n\
    \            sp = 0\n            while sp >= 0:\n                u = path[sp]\n\
    \                for j in range(it[u], start[u + 1]):\n                    v =\
    \ to[j]\n                    w = right[v]\n                    if w < 0:\n   \
    \                     if dist[u] == 0:\n                            for k in range(sp,\
    \ -1, -1):\n                                x = path[k]\n                    \
    \            dist[x] = -1\n                                right[v] = x\n    \
    \                            left[x], v = v, left[x]\n                       \
    \     free -= 1\n                            sp = -1\n                       \
    \     break\n                    elif dist[u] > 0 and dist[w] == dist[u] - 1:\n\
    \                        it[u] = j + 1\n                        sp += 1\n    \
    \                    path[sp] = w\n                        it[w] = start[w]\n\
    \                        break\n                else:\n                    dist[u]\
    \ = -1\n                    sp -= 1\n        src = [v for v in src if right[v]\
    \ < 0]\n    return left\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/graph/hopcroft_karp.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/graph/hopcroft_karp.py
layout: document
redirect_from:
- /library/algorithm_library/codon/graph/hopcroft_karp.py
- /library/algorithm_library/codon/graph/hopcroft_karp.py.html
title: algorithm_library/codon/graph/hopcroft_karp.py
---
