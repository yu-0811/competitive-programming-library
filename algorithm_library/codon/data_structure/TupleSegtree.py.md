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
  code: "# template.py \u306E bit_length \u3092\u4F7F\u3046\u3002\n# Codon \u3067\u306F\
    \u30BF\u30D7\u30EB\u304C\u5024\u578B\u3068\u3057\u3066\u9023\u7D9A\u914D\u7F6E\
    \u3055\u308C\u308B\u305F\u3081\u3001TupleSegtree \u672C\u4F53\u3067\u306F\n# \u30BF\
    \u30D7\u30EB\u3092\u76F4\u63A5 list \u306B\u4FDD\u6301\u3059\u308B\u3002Columns2/3/4\
    \ \u306F\u547C\u3073\u51FA\u3057\u4E92\u63DB\u306E\u305F\u3081\u306B\u6B8B\u3057\
    \u3066\u3044\u308B\u3002\nimport internal.static as _tuple_segtree_static\n\n\n\
    class Columns2:\n    def add_items(s, a, b):\n        return a[0] + b[0], a[1]\
    \ + b[1]\n\n    def __init__(self, n, e):\n        self.a = [e[0]] * n\n     \
    \   self.b = [e[1]] * n\n\n    def __getitem__(s, i):\n        return s.a[i],\
    \ s.b[i]\n\n    def __setitem__(s, i, x):\n        s.a[i], s.b[i] = x\n\n\nclass\
    \ Columns3:\n    def add_items(s, a, b):\n        return a[0] + b[0], a[1] + b[1],\
    \ a[2] + b[2]\n\n    def __init__(self, n, e):\n        self.a = [e[0]] * n\n\
    \        self.b = [e[1]] * n\n        self.c = [e[2]] * n\n\n    def __getitem__(s,\
    \ i):\n        return s.a[i], s.b[i], s.c[i]\n\n    def __setitem__(s, i, x):\n\
    \        s.a[i], s.b[i], s.c[i] = x\n\n\nclass Columns4:\n    def add_items(s,\
    \ a, b):\n        return a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3]\n\n\
    \    def __init__(self, n, e):\n        self.a = [e[0]] * n\n        self.b =\
    \ [e[1]] * n\n        self.c = [e[2]] * n\n        self.d = [e[3]] * n\n\n   \
    \ def __getitem__(s, i):\n        return s.a[i], s.b[i], s.c[i], s.d[i]\n\n  \
    \  def __setitem__(s, i, x):\n        s.a[i], s.b[i], s.c[i], s.d[i] = x\n\n\n\
    class TupleSegtree:  # \u3059\u3079\u3066 0-index\n    def __init__(self, v, op,\
    \ e, columns=Columns2):\n        self.n = len(v)\n        z = self.z = 1 << bit_length(max(1,\
    \ self.n) - 1)\n        self.e = e\n        self.op = op\n        d = self.d =\
    \ List(Array(2 * z), 2 * z)\n        d[0] = e\n        for i in range(self.n):\n\
    \            d[z + i] = v[i]\n        for i in range(self.n, z):\n           \
    \ d[z + i] = e\n        for i in range(z - 1, 0, -1):\n            d[i] = op(d[2\
    \ * i], d[2 * i + 1])\n\n    def _rebuild(s, p):\n        d, op = s.d, s.op\n\
    \        while p > 1:\n            p >>= 1\n            d[p] = op(d[2 * p], d[2\
    \ * p + 1])\n\n    # 1 \u70B9\u66F4\u65B0\n    def set(s, p, x):\n        assert\
    \ 0 <= p < s.n\n        p += s.z\n        s.d[p] = x\n        s._rebuild(p)\n\n\
    \    # 1 \u70B9\u52A0\u7B97\uFF08\u30BF\u30D7\u30EB\u306E\u6210\u5206\u3054\u3068\
    \u306B\u52A0\u7B97\uFF09\n    def add(s, p, x):\n        assert 0 <= p < s.n\n\
    \        p += s.z\n        cur = s.d[p]\n        if _tuple_segtree_static.len(x)\
    \ == 2:\n            s.d[p] = (cur[0] + x[0], cur[1] + x[1])\n        elif _tuple_segtree_static.len(x)\
    \ == 3:\n            s.d[p] = (cur[0] + x[0], cur[1] + x[1], cur[2] + x[2])\n\
    \        elif _tuple_segtree_static.len(x) == 4:\n            s.d[p] = (cur[0]\
    \ + x[0], cur[1] + x[1], cur[2] + x[2], cur[3] + x[3])\n        else:\n      \
    \      raise ValueError(\"unsupported tuple length\")\n        s._rebuild(p)\n\
    \n    # \u5143\u306E\u914D\u5217\u306E p \u756A\u76EE\u306E\u8981\u7D20\u3092\u53D6\
    \u5F97\n    def get(s, p):\n        assert 0 <= p < s.n\n        return s.d[p\
    \ + s.z]\n\n    # [l,r) \u306E\u6F14\u7B97\u7D50\u679C\u3092\u8FD4\u3059\n   \
    \ def prod(s, l, r):\n        assert 0 <= l <= r <= s.n\n        if l == r:\n\
    \            return s.e\n        d, op = s.d, s.op\n        sml = smr = s.e\n\
    \        l += s.z\n        r += s.z\n        while l < r:\n            if l &\
    \ 1:\n                sml = op(sml, d[l])\n                l += 1\n          \
    \  if r & 1:\n                smr = op(d[r - 1], smr)\n            l >>= 1\n \
    \           r >>= 1\n        return op(sml, smr)\n\n    # \u5168\u533A\u9593\u306E\
    \u6F14\u7B97\u7D50\u679C\u3092\u8FD4\u3059\n    def all_prod(s):\n        return\
    \ s.d[1]\n\n    def max_right(s, l, check):\n        \"\"\"check(prod(l, r)) \u3092\
    \u6E80\u305F\u3059\u6700\u5927\u306E r\u3002check(e) \u304C\u771F\u3067\u5358\u8ABF\
    \u3067\u3042\u308B\u3053\u3068\u3002\"\"\"\n        assert 0 <= l <= s.n\n   \
    \     assert check(s.e)\n        if l == s.n:\n            return s.n\n      \
    \  d, op, z = s.d, s.op, s.z\n        l += z\n        sm = s.e\n        while\
    \ True:\n            while l % 2 == 0:\n                l >>= 1\n            nxt\
    \ = op(sm, d[l])\n            if not check(nxt):\n                while l < z:\n\
    \                    l *= 2\n                    nxt = op(sm, d[l])\n        \
    \            if check(nxt):\n                        sm = nxt\n              \
    \          l += 1\n                return l - z\n            sm = nxt\n      \
    \      l += 1\n            if (l & -l) == l:\n                return s.n\n\n \
    \   def min_left(s, r, check):\n        \"\"\"check(prod(l, r)) \u3092\u6E80\u305F\
    \u3059\u6700\u5C0F\u306E l\u3002check(e) \u304C\u771F\u3067\u5358\u8ABF\u3067\u3042\
    \u308B\u3053\u3068\u3002\"\"\"\n        assert 0 <= r <= s.n\n        assert check(s.e)\n\
    \        if r == 0:\n            return 0\n        d, op, z = s.d, s.op, s.z\n\
    \        r += z\n        sm = s.e\n        while True:\n            r -= 1\n \
    \           while r > 1 and r % 2:\n                r >>= 1\n            nxt =\
    \ op(d[r], sm)\n            if not check(nxt):\n                while r < z:\n\
    \                    r = 2 * r + 1\n                    nxt = op(d[r], sm)\n \
    \                   if check(nxt):\n                        sm = nxt\n       \
    \                 r -= 1\n                return r + 1 - z\n            sm = nxt\n\
    \            if (r & -r) == r:\n                return 0\n\n    # print(seg) \u3067\
    \u8449\u306E\u5024\uFF08\u5143\u306E\u914D\u5217\uFF09\u3092\u8868\u793A\u3059\
    \u308B\n    def __str__(s):\n        return str([s.get(i) for i in range(s.n)])\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/TupleSegtree.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/TupleSegtree.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/TupleSegtree.py
- /library/algorithm_library/codon/data_structure/TupleSegtree.py.html
title: algorithm_library/codon/data_structure/TupleSegtree.py
---
