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
    - https://judge.yosupo.jp/submission/400748
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# HLD\u3002\u53C2\u8003: https://judge.yosupo.jp/submission/400748\nclass\
    \ LCA:\n    # n: \u9802\u70B9\u6570\u3001E: \u8FBA\u96C6\u5408, r: \u6728\u306E\
    \u6839\n    def __init__(self, n, E, r=0):\n        par = self.par = [0] * (n\
    \ + 1)\n        dep = self.dep = [-1] * (n + 1)\n        siz = self.siz = [1]\
    \ * (n + 1)\n        jmp = self.jmp = [-1] * (n + 1)\n        tin = self.tin =\
    \ [0] * (n + 1)\n        deg = [0] * (n + 1)\n\n        for u, v in E:\n     \
    \       deg[u] += 1\n            deg[v] += 1\n            par[u] ^= v\n      \
    \      par[v] ^= u\n        que = []\n        for u in range(n + 1):\n       \
    \     if deg[u] == 1 and u != r:\n                que.append(u)\n            elif\
    \ deg[u] == 0:\n                par[u] = -1\n        # Codon \u3067\u3082\u63A2\
    \u7D22\u4E2D\u306B que \u3078\u8FFD\u52A0\u3057\u305F\u9802\u70B9\u3092\u51E6\u7406\
    \u3067\u304D\u308B\u3088\u3046\u6DFB\u5B57\u3067\u8AAD\u3080\u3002\n        i\
    \ = 0\n        while i < len(que):\n            u = que[i]\n            i += 1\n\
    \            v = par[u]\n            siz[v] += siz[u]\n            if siz[u] >\
    \ tin[v]:\n                tin[v] = siz[u]\n                jmp[v] = u\n     \
    \       par[v] ^= u\n            deg[v] -= 1\n            if deg[v] == 1 and v\
    \ != r:\n                que.append(v)\n        par[r] = -1\n\n        if jmp[r]\
    \ >= 0:\n            siz[jmp[r]] = -siz[jmp[r]]\n        jmp[r] = -1\n       \
    \ siz[r] = tin[r] + 1\n        dep[r] = tin[r] = 0\n        # \u6B21\u6570\u306E\
    \u914D\u5217\u3092\u518D\u5229\u7528\u3002order[tin[u]] = u\u3001jmp[u] \u306F\
    \u91CD\u3044\u30D1\u30B9\u306E\u5148\u982D\u306E\u89AA\u3002\n        deg.pop()\n\
    \        order = self.order = deg\n        order[0] = r\n        for u in reversed(que):\n\
    \            v = par[u]\n            dep[u] = dep[v] + 1\n            h, b = jmp[u],\
    \ tin[u] + 1\n            if h >= 0:\n                siz[h] = -siz[h]\n     \
    \       if siz[u] < 0:\n                tin[u] = tin[v] + 1\n                jmp[u]\
    \ = jmp[v]\n            else:\n                tin[u] = tin[v] + siz[v]\n    \
    \            siz[v] += siz[u]\n                jmp[u] = v\n            siz[u]\
    \ = b\n            order[tin[u]] = u\n\n    # u \u3068 v \u306E LCA \u3092\u8FD4\
    \u3059 O(log N)\n    def lca(self, u, v):\n        tin, jmp = self.tin, self.jmp\n\
    \        l, r = tin[u], tin[v]\n        if l > r:\n            l, r = r, l\n \
    \           u, v = v, u\n        if r < l + self.siz[u]:\n            return u\n\
    \        v = jmp[v]\n        while l < tin[v]:\n            v = jmp[v]\n     \
    \   return v\n\n    # v \u304B\u3089 k \u8FBA\u4E0A\u306E\u7956\u5148\u3002k =\
    \ 0 \u306A\u3089 v\u3001\u7BC4\u56F2\u5916\u306A\u3089 -1\u3002O(log N)\n    def\
    \ kth_ancestor(self, v, k):\n        dep, jmp = self.dep, self.jmp\n        if\
    \ k < 0 or k > dep[v]:\n            return -1\n        target = dep[v] - k\n \
    \       while jmp[v] >= 0 and dep[jmp[v]] >= target:\n            v = jmp[v]\n\
    \        # \u540C\u3058\u91CD\u3044\u30D1\u30B9\u306E\u4E2D\u3067\u306F\u6DF1\u3055\
    \u306E\u5DEE\u3068 tin \u306E\u5DEE\u304C\u4E00\u81F4\u3059\u308B\u3002\n    \
    \    return self.order[self.tin[v] - (dep[v] - target)]\n\n    # u \u304B\u3089\
    \ v \u306B\u5411\u304B\u3063\u3066 k \u8FBA\u9032\u3093\u3060\u9802\u70B9\u3002\
    \u7BC4\u56F2\u5916\u306A\u3089 -1\u3002O(log N)\n    def jump(self, u, v, k):\n\
    \        dep = self.dep\n        a = self.lca(u, v)\n        up = dep[u] - dep[a]\n\
    \        if k <= up:\n            return self.kth_ancestor(u, k)\n        return\
    \ self.kth_ancestor(v, up + dep[v] - dep[a] - k)\n\n    # v \u81EA\u8EAB\u3092\
    \u542B\u3080\u90E8\u5206\u6728\u306E order \u4E0A\u306E\u534A\u958B\u533A\u9593\
    \ [l, r)\u3002O(1)\n    def subtree_range(self, v):\n        l = self.tin[v]\n\
    \        return l, l + self.siz[v]\n\n    # \u4E21\u7AEF\u3092\u542B\u3080 u \u2192\
    \ v \u306E\u9802\u70B9\u5217\u3092 order \u4E0A\u306E\u534A\u958B\u533A\u9593\
    \ [l, r) \u306B\u5206\u89E3\u3002O(log N)\n    # directed=True \u3067\u306F\u9006\
    \u5411\u304D\u306E\u533A\u9593\u3060\u3051 (r, l) \u3067\u8FD4\u3057\u3001r-1\
    \ \u304B\u3089 l \u307E\u3067\u8AAD\u3080\u3002\n    def path_segments(self, u,\
    \ v, directed=False):\n        tin, dep, jmp = self.tin, self.dep, self.jmp\n\
    \        d = dep[self.lca(u, v)]\n        left: list[tuple[int, int]] = []\n \
    \       right: list[tuple[int, int]] = []\n        # LCA \u3092\u542B\u3080\u91CD\
    \u3044\u30D1\u30B9\u307E\u3067\u4E21\u7AEF\u304B\u3089\u767B\u308B\u3002\n   \
    \     while jmp[u] >= 0 and dep[jmp[u]] >= d:\n            p = jmp[u]\n      \
    \      r = tin[u] + 1\n            l = r - (dep[u] - dep[p])\n            left.append((r,\
    \ l) if directed else (l, r))\n            u = p\n        while jmp[v] >= 0 and\
    \ dep[jmp[v]] >= d:\n            p = jmp[v]\n            r = tin[v] + 1\n    \
    \        right.append((r - (dep[v] - dep[p]), r))\n            v = p\n       \
    \ if tin[u] > tin[v]:\n            l, r = tin[v], tin[u] + 1\n            left.append((r,\
    \ l) if directed else (l, r))\n        else:\n            left.append((tin[u],\
    \ tin[v] + 1))\n        left.extend(reversed(right))\n        return left\n\n\
    \    # \u69CB\u7BC9\u6642\u306E\u6839\u3092\u57FA\u6E96\u306B\u3001u \u306E\u90E8\
    \u5206\u6728\u306B v \u304C\u542B\u307E\u308C\u308B\u304B O(1)\n    def is_in_subtree(self,\
    \ u, v):\n        tin = self.tin\n        return tin[u] <= tin[v] < tin[u] + self.siz[u]\n\
    \n    # u \u3068 v \u306E\u8DDD\u96E2\u3092\u8FD4\u3059\n    def get_distance(self,\
    \ u, v):\n        dep = self.dep\n        return dep[u] + dep[v] - 2 * dep[self.lca(u,\
    \ v)]\n\n    # u-v \u306E\u30D1\u30B9\u304Cvia\u3092\u901A\u308B\u304B\uFF08\u7AEF\
    \u70B9\u3082\u542B\u3080\uFF09\n    def is_on_path(self, u, v, via):\n       \
    \ anc_u = self.is_in_subtree(via, u)\n        anc_v = self.is_in_subtree(via,\
    \ v)\n        return anc_u != anc_v or anc_u and self.lca(u, v) == via\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/graph/LCA.py
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/graph/LCA.py
layout: document
redirect_from:
- /library/algorithm_library/codon/graph/LCA.py
- /library/algorithm_library/codon/graph/LCA.py.html
title: algorithm_library/codon/graph/LCA.py
---
