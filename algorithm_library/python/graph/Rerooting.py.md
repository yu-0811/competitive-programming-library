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
  code: "class _TwoColumns:\n    __slots__ = ('first', 'second')\n\n    def __init__(self,\
    \ n, initial):\n        first, second = initial\n        self.first = [first]\
    \ * n\n        self.second = [second] * n\n\n    def __getitem__(self, index):\n\
    \        return self.first[index], self.second[index]\n\n    def __setitem__(self,\
    \ index, state):\n        first, second = state\n        self.first[index] = first\n\
    \        self.second[index] = second\n\n    def __len__(self):\n        return\
    \ len(self.first)\n\n    def __iter__(self):\n        return zip(self.first, self.second)\n\
    \n\nclass _ThreeColumns:\n    __slots__ = ('first', 'second', 'third')\n\n   \
    \ def __init__(self, n, initial):\n        first, second, third = initial\n  \
    \      self.first = [first] * n\n        self.second = [second] * n\n        self.third\
    \ = [third] * n\n\n    def __getitem__(self, index):\n        return self.first[index],\
    \ self.second[index], self.third[index]\n\n    def __setitem__(self, index, state):\n\
    \        first, second, third = state\n        self.first[index] = first\n   \
    \     self.second[index] = second\n        self.third[index] = third\n\n    def\
    \ __len__(self):\n        return len(self.first)\n\n    def __iter__(self):\n\
    \        return zip(self.first, self.second, self.third)\n\n\nclass _TupleColumns:\n\
    \    __slots__ = ('columns',)\n\n    def __init__(self, n, initial):\n       \
    \ self.columns = tuple([value] * n for value in initial)\n\n    def __getitem__(self,\
    \ index):\n        return tuple(column[index] for column in self.columns)\n\n\
    \    def __setitem__(self, index, state):\n        if len(state) != len(self.columns):\n\
    \            raise ValueError(\"\u72B6\u614B\u306E\u9805\u76EE\u6570\u304C\u5909\
    \u308F\u308A\u307E\u3057\u305F\")\n        for column, value in zip(self.columns,\
    \ state):\n            column[index] = value\n\n    def __len__(self):\n     \
    \   return len(self.columns[0])\n\n    def __iter__(self):\n        return zip(*self.columns)\n\
    \n\ndef _list_storage(n, initial):\n    return [initial] * n\n\n\ndef column_storage(n,\
    \ initial):\n    \"\"\"\u56FA\u5B9A\u9577\u30BF\u30D7\u30EB\u306E\u5404\u9805\u76EE\
    \u3092\u5225\u306E\u30EA\u30B9\u30C8\u306B\u683C\u7D0D\u3059\u308B\u3002\"\"\"\
    \n    width = len(initial)\n    if width == 2:\n        return _TwoColumns(n,\
    \ initial)\n    if width == 3:\n        return _ThreeColumns(n, initial)\n   \
    \ if width == 0:\n        return _list_storage(n, initial)\n    return _TupleColumns(n,\
    \ initial)\n\n\ndef rerooting(\n    g, e, merge, add_vertex, add_edge, *, storage=_list_storage,\
    \ return_subtrees=True\n):\n    \"\"\"\n    merge \u306F\u7D50\u5408\u7684\u3067\
    \u3001e \u306F\u305D\u306E\u5358\u4F4D\u5143\u3002\u5404\u9802\u70B9\u3067\u306F\
    \ g[v] \u306E\u9806\u306B\u4F75\u5408\u3059\u308B\u3002\n    storage(n, e) \u306F\
    \ e \u3067\u521D\u671F\u5316\u3055\u308C\u305F\u9577\u3055 n \u306E\u683C\u7D0D\
    \u5148\u3092\u4F5C\u308B\u3002\n    \u683C\u7D0D\u5148\u306F\u6574\u6570\u306E\
    \u6DFB\u5B57\u3067\u72B6\u614B\u3092\u8AAD\u307F\u66F8\u304D\u3067\u304D\u308B\
    \u3082\u306E\u3092\u4F7F\u3046\u3002\n\n    \u30C7\u30D5\u30A9\u30EB\u30C8\u3067\
    \u306F (ans, sub_down, sub_up) \u3092\u8FD4\u3059\u3002\n    return_subtrees=False\
    \ \u306E\u5834\u5408\u306F ans \u3060\u3051\u3092\u8FD4\u3059\u3002\n      ans[r]\
    \ = r \u3092\u6839\u3068\u3057\u305F\u3068\u304D\u306E\u6728\u5168\u4F53\u306E\
    \ dp \u306E\u72B6\u614B\n      sub_down[v] = \u9802\u70B9 0 \u3092\u6839\u3068\
    \u3057\u305F\u3068\u304D\u3001\u8FBA (parent[v], v) \u3092\u5207\u3063\u305F\u3068\
    \u304D\u306E v \u5074\u90E8\u5206\u6728\u306E dp \u306E\u72B6\u614B\n      sub_up[v]\
    \ = \u9802\u70B9 0 \u3092\u6839\u3068\u3057\u305F\u3068\u304D\u3001\u8FBA (parent[v],\
    \ v) \u3092\u5207\u3063\u305F\u3068\u304D\u306E\u89AA\u5074\u90E8\u5206\u6728\u306E\
    \ dp \u306E\u72B6\u614B\n      sub_down[0] \u3068 sub_up[0] \u306F e\n    \"\"\
    \"\n    n = len(g)\n    ans = storage(n, e)\n    if n == 1:\n        ans[0] =\
    \ add_vertex(e, 0)\n        if return_subtrees:\n            return ans, storage(1,\
    \ e), storage(1, e)\n        return ans\n\n    parent = [-1] * n\n    order =\
    \ [0]\n    for v in order:\n        p = parent[v]\n        for u, _ in g[v]:\n\
    \            if u != p:\n                parent[u] = v\n                order.append(u)\n\
    \n    # \u3053\u3053\u3067\u306F ans[v] \u306B v \u304B\u3089\u89AA\u3078\u8FBA\
    \u3092\u6E21\u3063\u3066\u5C4A\u304F\u5024\u3092\u683C\u7D0D\u3059\u308B\u3002\
    \n    sub_down = storage(n, e) if return_subtrees else None\n    for v in order[:0:-1]:\n\
    \        row = g[v]\n        degree = len(row)\n        if degree == 1:\n    \
    \        x = e\n            parent_edge = row[0][1]\n        else:\n         \
    \   p = parent[v]\n            if degree == 2:\n                (u, parent_edge),\
    \ (other, w) = row\n                if u == p:\n                    x = ans[other]\n\
    \                else:\n                    x = ans[u]\n                    parent_edge\
    \ = w\n            else:\n                x = e\n                for u, w in row:\n\
    \                    if u == p:\n                        parent_edge = w\n   \
    \                 else:\n                        value = ans[u]\n            \
    \            x = value if x is e else merge(x, value)\n        x = add_vertex(x,\
    \ v)\n        if sub_down is not None:\n            sub_down[v] = x\n        ans[v]\
    \ = add_edge(x, parent_edge)\n\n    # \u89AA\u306E\u51E6\u7406\u3067 ans[v] \u306B\
    \u89AA\u5074\u304B\u3089\u5C4A\u304F\u5024\u3092\u66F8\u304D\u3001v \u306E\u51E6\
    \u7406\u3067\u7B54\u3048\u306B\u7F6E\u304D\u63DB\u3048\u308B\u3002\n    sub_up\
    \ = storage(n, e) if return_subtrees else None\n    for v in order:\n        incoming,\
    \ row = ans[v], g[v]\n        degree = len(row)\n        if degree == 1:\n   \
    \         if v != 0:\n                ans[v] = add_vertex(incoming, v)\n     \
    \       else:\n                u, w = row[0]\n                ans[v] = add_vertex(ans[u],\
    \ v)\n                x = add_vertex(e, v)\n                if sub_up is not None:\n\
    \                    sub_up[u] = x\n                ans[u] = add_edge(x, w)\n\
    \            continue\n\n        p = parent[v]\n        if degree == 2 and p !=\
    \ -1:\n            (u, w), (other, other_w) = row\n            if u == p:\n  \
    \              u, w = other, other_w\n                x = merge(incoming, ans[u])\n\
    \            else:\n                x = merge(ans[u], incoming)\n            ans[v]\
    \ = add_vertex(x, v)\n            x = add_vertex(incoming, v)\n            if\
    \ sub_up is not None:\n                sub_up[u] = x\n            ans[u] = add_edge(x,\
    \ w)\n            continue\n\n        # right[i] \u306F row[i] \u3088\u308A\u53F3\
    \u306B\u3042\u308B\u8FBA\u304B\u3089\u5C4A\u304F\u5024\u3092\u4F75\u5408\u3057\
    \u305F\u3082\u306E\u3002\n        right = [e] * (degree - 1)\n        u, _ = row[-1]\n\
    \        suffix = incoming if u == p else ans[u]\n        for i in range(degree\
    \ - 2, 0, -1):\n            right[i] = suffix\n            u, _ = row[i]\n   \
    \         value = incoming if u == p else ans[u]\n            suffix = merge(value,\
    \ suffix)\n\n        u, w = row[0]\n        left = incoming if u == p else ans[u]\n\
    \        ans[v] = add_vertex(merge(left, suffix), v)\n        if u != p:\n   \
    \         x = add_vertex(suffix, v)\n            if sub_up is not None:\n    \
    \            sub_up[u] = x\n            ans[u] = add_edge(x, w)\n        for i\
    \ in range(1, degree - 1):\n            u, w = row[i]\n            if u == p:\n\
    \                value = incoming\n            else:\n                value =\
    \ ans[u]  # \u5B50\u304B\u3089\u5C4A\u3044\u305F\u5024\u3092\u4E0A\u66F8\u304D\
    \u524D\u306B\u8AAD\u3080\u3002\n                x = add_vertex(merge(left, right[i]),\
    \ v)\n                if sub_up is not None:\n                    sub_up[u] =\
    \ x\n                ans[u] = add_edge(x, w)\n            left = merge(left, value)\n\
    \        u, w = row[-1]\n        if u != p:\n            x = add_vertex(left,\
    \ v)\n            if sub_up is not None:\n                sub_up[u] = x\n    \
    \        ans[u] = add_edge(x, w)\n    if return_subtrees:\n        return ans,\
    \ sub_down, sub_up\n    return ans\n\n\n# \u60C5\u5831 a \u3068 b \u3092\u7D2F\
    \u7A4D\u3059\u308B\n# def merge(a, b):\n#     return (a[0] + b[0], a[1] + b[1])\n\
    \n# \u60C5\u5831 x \u306B\u8FBA\u306E\u60C5\u5831 w \u3092\u52A0\u3048\u308B\n\
    # def add_edge(x, w):\n#     return (x[0] + w * x[1], x[1])\n\n# v: \u9802\u70B9\
    \u756A\u53F7\n# x: \u9802\u70B9 v \u3092\u6839\u3068\u3057\u305F\u3068\u304D\u306E\
    \u90E8\u5206\u6728\u3068 v-(\u90E8\u5206\u6728) \u306E\u8FBA\u306E\u60C5\u5831\
    \u307E\u3067\u3092\u3044\u308C\u305F\u60C5\u5831\n# def add_vertex(x, v):\n# \
    \    return (x[0], x[1] + 1)\n\n# merge\u306E\u5358\u4F4D\u5143 (\u521D\u671F\u5024\
    )\n# e = \n\n# \u4E57\u305B\u308B\u8981\u7D20\u304C 1 \u306A\u3089\n# ans, down,\
    \ up = rerooting(G, e, merge, add_vertex, add_edge)\n# 2\u4EE5\u4E0A\u306A\u3089\
    \n# ans, down, up = rerooting(G, e, merge, add_vertex, add_edge, storage=column_storage)\n\
    # \u7B54\u3048\u3060\u3051\u304C\u5FC5\u8981\u306A\u3089\n# ans = rerooting(G,\
    \ e, merge, add_vertex, add_edge, return_subtrees=False)\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/graph/Rerooting.py
  requiredBy: []
  timestamp: '2026-12-10 22:11:34+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/graph/Rerooting.py
layout: document
redirect_from:
- /library/algorithm_library/python/graph/Rerooting.py
- /library/algorithm_library/python/graph/Rerooting.py.html
title: algorithm_library/python/graph/Rerooting.py
---
