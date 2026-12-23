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
  code: "# template.py \u306E bit_length \u3092\u4F7F\u3046\u3002\n# \u5024\u3068\u4F5C\
    \u7528\u306F\u305D\u308C\u305E\u308C\u6574\u6570\u3067\u3082\u30BF\u30D7\u30EB\
    \u3067\u3082\u3088\u3044\u3002Codon \u3067\u306F\u3069\u3061\u3089\u3082\u76F4\
    \u63A5 list \u306B\u4FDD\u6301\u3059\u308B\u3002\n# TupleLazySegtree(v, op, (0,\
    \ 0), mp, comp, 0)       # \u5024\u3060\u3051\u30BF\u30D7\u30EB\n# TupleLazySegtree(v,\
    \ op, 0, mp, comp, (1, 0))       # \u4F5C\u7528\u3060\u3051\u30BF\u30D7\u30EB\n\
    # Python \u7248\u3068\u540C\u3058 columns / lazy_columns \u3082\u6307\u5B9A\u3067\
    \u304D\u308B\u3002Columns2 \u306A\u3069\u306F TupleSegtree.py \u3067\u5B9A\u7FA9\
    \u3002\n\n\nclass TupleLazySegtree:\n    def __init__(self, v, op, e, mp, comp,\
    \ ide, columns=None, lazy_columns=None):\n        self.n = len(v)\n        self.log\
    \ = bit_length(max(1, self.n) - 1)\n        z = self.z = 1 << self.log\n     \
    \   self.e = e\n        self.ide = ide\n        self.op = op\n        self.mp\
    \ = mp\n        self.comp = comp\n        d = self.d = List(Array(2 * z), 2 *\
    \ z)\n        lz = self.lz = List(Array(z), z)\n        for i in range(z):\n \
    \           lz[i] = ide\n        d[0] = e\n        for i in range(self.n):\n \
    \           d[z + i] = v[i]\n        for i in range(self.n, z):\n            d[z\
    \ + i] = e\n        for i in range(z - 1, 0, -1):\n            d[i] = op(d[2 *\
    \ i], d[2 * i + 1])\n\n    def _push(s, k):\n        lz = s.lz\n        f = lz[k]\n\
    \        if f == s.ide:\n            return\n        d, mp, comp = s.d, s.mp,\
    \ s.comp\n        c = 2 * k\n        d[c] = mp(f, d[c])\n        d[c + 1] = mp(f,\
    \ d[c + 1])\n        if c < s.z:\n            lz[c] = comp(f, lz[c])\n       \
    \     lz[c + 1] = comp(f, lz[c + 1])\n        lz[k] = s.ide\n\n    def set(s,\
    \ p, x):\n        \"\"\"p \u756A\u76EE\u306E\u5024\u3092 x \u306B\u66F4\u65B0\u3059\
    \u308B\u3002\"\"\"\n        assert 0 <= p < s.n\n        d, op, push = s.d, s.op,\
    \ s._push\n        p += s.z\n        for i in range(s.log, 0, -1):\n         \
    \   push(p >> i)\n        d[p] = x\n        p >>= 1\n        while p:\n      \
    \      d[p] = op(d[2 * p], d[2 * p + 1])\n            p >>= 1\n\n    def get(s,\
    \ p):\n        assert 0 <= p < s.n\n        push = s._push\n        p += s.z\n\
    \        for i in range(s.log, 0, -1):\n            push(p >> i)\n        return\
    \ s.d[p]\n\n    def prod(s, l, r):\n        assert 0 <= l <= r <= s.n\n      \
    \  if l == r:\n            return s.e\n        d, op, push = s.d, s.op, s._push\n\
    \        l += s.z\n        r += s.z\n        left = (l.__cttz__() + 1)\n     \
    \   right = (r.__cttz__() + 1)\n        for i in range(s.log, 0, -1):\n      \
    \      if i >= left:\n                push(l >> i)\n            if i >= right:\n\
    \                push(r >> i)\n        sml = smr = s.e\n        while l < r:\n\
    \            if l & 1:\n                sml = op(sml, d[l])\n                l\
    \ += 1\n            if r & 1:\n                smr = op(d[r - 1], smr)\n     \
    \       l >>= 1\n            r >>= 1\n        return op(sml, smr)\n\n    def all_prod(s):\n\
    \        return s.d[1]\n\n    def apply_point(s, p, f):\n        assert 0 <= p\
    \ < s.n\n        d, op, push = s.d, s.op, s._push\n        p += s.z\n        for\
    \ i in range(s.log, 0, -1):\n            push(p >> i)\n        d[p] = s.mp(f,\
    \ d[p])\n        p >>= 1\n        while p:\n            d[p] = op(d[2 * p], d[2\
    \ * p + 1])\n            p >>= 1\n\n    def apply(s, l, r, f):\n        assert\
    \ 0 <= l <= r <= s.n\n        if l == r:\n            return\n        d, lz =\
    \ s.d, s.lz\n        op, mp, comp = s.op, s.mp, s.comp\n        push, z = s._push,\
    \ s.z\n        l += z\n        r += z\n        left = (l.__cttz__() + 1)\n   \
    \     right = (r.__cttz__() + 1)\n        for i in range(s.log, 0, -1):\n    \
    \        if i >= left:\n                push(l >> i)\n            if i >= right:\n\
    \                push(r >> i)\n        l2, r2 = l, r\n        while l < r:\n \
    \           if l & 1:\n                d[l] = mp(f, d[l])\n                if\
    \ l < z:\n                    lz[l] = comp(f, lz[l])\n                l += 1\n\
    \            if r & 1:\n                r -= 1\n                d[r] = mp(f, d[r])\n\
    \                if r < z:\n                    lz[r] = comp(f, lz[r])\n     \
    \       l >>= 1\n            r >>= 1\n        for i in range(1, s.log + 1):\n\
    \            if i >= left:\n                k = l2 >> i\n                d[k]\
    \ = op(d[2 * k], d[2 * k + 1])\n            if i >= right:\n                k\
    \ = r2 >> i\n                d[k] = op(d[2 * k], d[2 * k + 1])\n\n    def max_right(s,\
    \ l, check):\n        \"\"\"check(prod(l, r)) \u3092\u6E80\u305F\u3059\u6700\u5927\
    \u306E r\u3002check(e) \u304C\u771F\u3067\u5358\u8ABF\u3067\u3042\u308B\u3053\u3068\
    \u3002\"\"\"\n        assert 0 <= l <= s.n\n        assert check(s.e)\n      \
    \  if l == s.n:\n            return s.n\n        d, op, push = s.d, s.op, s._push\n\
    \        z = s.z\n        l += z\n        for i in range(s.log, 0, -1):\n    \
    \        push(l >> i)\n        sm = s.e\n        while True:\n            while\
    \ l % 2 == 0:\n                l >>= 1\n            nxt = op(sm, d[l])\n     \
    \       if not check(nxt):\n                while l < z:\n                   \
    \ push(l)\n                    l *= 2\n                    nxt = op(sm, d[l])\n\
    \                    if check(nxt):\n                        sm = nxt\n      \
    \                  l += 1\n                return l - z\n            sm = nxt\n\
    \            l += 1\n            if (l & -l) == l:\n                return s.n\n\
    \n    def min_left(s, r, check):\n        \"\"\"check(prod(l, r)) \u3092\u6E80\
    \u305F\u3059\u6700\u5C0F\u306E l\u3002check(e) \u304C\u771F\u3067\u5358\u8ABF\u3067\
    \u3042\u308B\u3053\u3068\u3002\"\"\"\n        assert 0 <= r <= s.n\n        assert\
    \ check(s.e)\n        if r == 0:\n            return 0\n        d, op, push =\
    \ s.d, s.op, s._push\n        z = s.z\n        r += z\n        for i in range(s.log,\
    \ 0, -1):\n            push((r - 1) >> i)\n        sm = s.e\n        while True:\n\
    \            r -= 1\n            while r > 1 and r % 2:\n                r >>=\
    \ 1\n            nxt = op(d[r], sm)\n            if not check(nxt):\n        \
    \        while r < z:\n                    push(r)\n                    r = 2\
    \ * r + 1\n                    nxt = op(d[r], sm)\n                    if check(nxt):\n\
    \                        sm = nxt\n                        r -= 1\n          \
    \      return r + 1 - z\n            sm = nxt\n            if (r & -r) == r:\n\
    \                return 0\n\n    def __str__(s):\n        return str([s.get(i)\
    \ for i in range(s.n)])\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/TupleLazySegtree.py
  requiredBy: []
  timestamp: '2026-12-23 20:55:42+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/TupleLazySegtree.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/TupleLazySegtree.py
- /library/algorithm_library/codon/data_structure/TupleLazySegtree.py.html
title: algorithm_library/codon/data_structure/TupleLazySegtree.py
---
