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
  code: "# template.py \u306E bit_length \u3092\u4F7F\u3046\u3002\nclass lazy_segtree:\
    \  # \u3059\u3079\u3066 0-index\n    def _push(s, k):\n        lz = s.lz\n   \
    \     f = lz[k]\n        # \u521D\u671F\u72B6\u614B\u30FB\u4F1D\u64AD\u6E08\u307F\
    \u306E\u30BF\u30B0\u306F\u4F55\u3082\u3057\u306A\u3044\n        if f == s.ide:\n\
    \            return\n        d, mp, comp = s.d, s.mp, s.comp\n        c = 2 *\
    \ k\n        d[c] = mp(f, d[c])\n        d[c + 1] = mp(f, d[c + 1])\n        if\
    \ c < s.z:\n            lz[c] = comp(f, lz[c])\n            lz[c + 1] = comp(f,\
    \ lz[c + 1])\n        lz[k] = s.ide\n\n    def __init__(self, v, op, e, mp, comp,\
    \ ide):\n        self.n = len(v)\n        self.log = bit_length(max(1, self.n)\
    \ - 1)\n        z = self.z = 1 << self.log\n        d = self.d = List(Array(2\
    \ * z), 2 * z)\n        lz = self.lz = List(Array(z), z)\n        for i in range(z):\n\
    \            lz[i] = ide\n        self.e = e\n        self.op = op\n        self.mp\
    \ = mp\n        self.comp = comp\n        self.ide = ide\n        d[0] = e\n \
    \       for i in range(self.n):\n            d[z + i] = v[i]\n        for i in\
    \ range(self.n, z):\n            d[z + i] = e\n        for i in range(z - 1, 0,\
    \ -1):\n            d[i] = op(d[2 * i], d[2 * i + 1])\n\n    # \u533A\u9593 [l,r)\
    \ \u306E\u6F14\u7B97\u7D50\u679C\u3092\u8FD4\u3059\n    def prod(s, l, r):\n \
    \       assert 0 <= l <= r <= s.n\n        if l == r:\n            return s.e\n\
    \        d, op, push = s.d, s.op, s._push\n        l += s.z\n        r += s.z\n\
    \        # \u5883\u754C\u304C\u63C3\u308F\u305A\u3001\u4F1D\u64AD\u30FB\u518D\u8A08\
    \u7B97\u304C\u5FC5\u8981\u306B\u306A\u308B\u6700\u521D\u306E\u6BB5\n        left\
    \ = (l.__cttz__() + 1)\n        right = (r.__cttz__() + 1)\n        for i in range(s.log,\
    \ 0, -1):\n            if i >= left:\n                push(l >> i)\n         \
    \   if i >= right:\n                push(r >> i)\n        sml = smr = s.e\n  \
    \      while l < r:\n            if l & 1:\n                sml = op(sml, d[l])\n\
    \                l += 1\n            if r & 1:\n                smr = op(d[r -\
    \ 1], smr)\n            l >>= 1\n            r >>= 1\n        return op(sml, smr)\n\
    \n    # \u533A\u9593\u64CD\u4F5C\n    # f \u306F mp \u306B\u4E0E\u3048\u308B\u5F15\
    \u6570\u306E f\n    def apply(s, l, r, f):\n        assert 0 <= l <= r <= s.n\n\
    \        if l == r:\n            return\n        d, lz = s.d, s.lz\n        op,\
    \ mp, comp = s.op, s.mp, s.comp\n        push, z = s._push, s.z\n        l +=\
    \ z\n        r += z\n        # \u5883\u754C\u304C\u63C3\u308F\u305A\u3001\u4F1D\
    \u64AD\u30FB\u518D\u8A08\u7B97\u304C\u5FC5\u8981\u306B\u306A\u308B\u6700\u521D\
    \u306E\u6BB5\n        left = (l.__cttz__() + 1)\n        right = (r.__cttz__()\
    \ + 1)\n        for i in range(s.log, 0, -1):\n            if i >= left:\n   \
    \             push(l >> i)\n            if i >= right:\n                push(r\
    \ >> i)\n        l2, r2 = l, r\n        while l < r:\n            if l & 1:\n\
    \                d[l] = mp(f, d[l])\n                if l < z:\n             \
    \       lz[l] = comp(f, lz[l])\n                l += 1\n            if r & 1:\n\
    \                r -= 1\n                d[r] = mp(f, d[r])\n                if\
    \ r < z:\n                    lz[r] = comp(f, lz[r])\n            l >>= 1\n  \
    \          r >>= 1\n        for i in range(1, s.log + 1):\n            if i >=\
    \ left:\n                k = l2 >> i\n                d[k] = op(d[2 * k], d[2\
    \ * k + 1])\n            if i >= right:\n                k = r2 >> i\n       \
    \         d[k] = op(d[2 * k], d[2 * k + 1])\n\n    # option: \u4E00\u70B9\u66F4\
    \u65B0\n    def set(s, p, x):\n        assert 0 <= p < s.n\n        d, op, push\
    \ = s.d, s.op, s._push\n        p += s.z\n        for i in range(s.log, 0, -1):\n\
    \            push(p >> i)\n        d[p] = x\n        p >>= 1\n        while p:\n\
    \            d[p] = op(d[2 * p], d[2 * p + 1])\n            p >>= 1\n\n    # option:\
    \ d[p] \u3092\u53D6\u5F97\u3059\u308B\n    def get(s, p):\n        assert 0 <=\
    \ p < s.n\n        push = s._push\n        p += s.z\n        for i in range(s.log,\
    \ 0, -1):\n            push(p >> i)\n        return s.d[p]\n\n    # option: \u4E00\
    \u70B9\u306B\u5BFE\u3057\u3066\u64CD\u4F5C\u3059\u308B\n    def apply_point(s,\
    \ p, f):\n        assert 0 <= p < s.n\n        d, op, push = s.d, s.op, s._push\n\
    \        p += s.z\n        for i in range(s.log, 0, -1):\n            push(p >>\
    \ i)\n        d[p] = s.mp(f, d[p])\n        p >>= 1\n        while p:\n      \
    \      d[p] = op(d[2 * p], d[2 * p + 1])\n            p >>= 1\n\n    # option:\
    \ \u5168\u533A\u9593\u306E\u6F14\u7B97\u7D50\u679C\u3092\u8FD4\u3059\n    def\
    \ all_prod(s):\n        return s.d[1]\n\n    # option: check(operate(data[l],data[l+1],...,data[r-1]))\
    \ = True\n    # \u3092\u6E80\u305F\u3059\u6700\u5927\u306E r \u3092\u8FD4\u3059\
    \n    def max_right(s, l, check):\n        assert 0 <= l <= s.n\n        assert\
    \ check(s.e)\n        if l == s.n:\n            return s.n\n        d, op, push\
    \ = s.d, s.op, s._push\n        z = s.z\n        l += z\n        for i in range(s.log,\
    \ 0, -1):\n            push(l >> i)\n        sm = s.e\n        while True:\n \
    \           while l % 2 == 0:\n                l >>= 1\n            nxt = op(sm,\
    \ d[l])\n            if not check(nxt):\n                while l < z:\n      \
    \              push(l)\n                    l *= 2\n                    nxt =\
    \ op(sm, d[l])\n                    if check(nxt):\n                        sm\
    \ = nxt\n                        l += 1\n                return l - z\n      \
    \      sm = nxt\n            l += 1\n            if (l & -l) == l:\n         \
    \       return s.n\n\n    # option: check(operate(data[l],data[l+1],...,data[r-1]))\
    \ = True\n    # \u3092\u6E80\u305F\u3059\u6700\u5C0F\u306E l \u3092\u8FD4\u3059\
    \n    def min_left(s, r, check):\n        assert 0 <= r <= s.n\n        assert\
    \ check(s.e)\n        if r == 0:\n            return 0\n        d, op, push =\
    \ s.d, s.op, s._push\n        z = s.z\n        r += z\n        for i in range(s.log,\
    \ 0, -1):\n            push((r - 1) >> i)\n        sm = s.e\n        while True:\n\
    \            r -= 1\n            while r > 1 and (r % 2):\n                r >>=\
    \ 1\n            nxt = op(d[r], sm)\n            if not check(nxt):\n        \
    \        while r < z:\n                    push(r)\n                    r = 2\
    \ * r + 1\n                    nxt = op(d[r], sm)\n                    if check(nxt):\n\
    \                        sm = nxt\n                        r -= 1\n          \
    \      return r + 1 - z\n            sm = nxt\n            if (r & -r) == r:\n\
    \                return 0\n\n    # option: print(seg) \u3067\u9045\u5EF6\u3092\
    \u53CD\u6620\u3057\u305F\u8981\u7D20\u3092\u8868\u793A\uFF08O(N log N)\uFF09\n\
    \    def __str__(s):\n        return str([s.get(i) for i in range(s.n)])\n\n\n\
    # data \u306E\u5358\u4F4D\u5143\ne = 0\n# lazy \u306E\u5358\u4F4D\u5143\n# \u533A\
    \u9593\u66F4\u65B0\u306A\u3089 lazy \u3068\u3057\u3066\u3068\u308A\u3048\u306A\
    \u3044\u5024\u306B\u3059\u308B\nide = 0\n\n\n# \u533A\u9593\u306B\u5BFE\u3057\u3066\
    \u884C\u3044\u305F\u3044\u6F14\u7B97\ndef op(a, b):\n    return a + b\n\n\n# \u9045\
    \u5EF6\u3055\u305B\u3066\u3044\u305F\u64CD\u4F5C\u3092data\u306B\u4F1D\u642C\u3055\
    \u305B\u308B\u95A2\u6570\n# f \u304C\u9045\u5EF6\u3055\u305B\u305F\u64CD\u4F5C\
    \u3001x \u304Cdata\n# ex. \u533A\u9593\u52A0\u7B97\u306A\u3089 f+x\ndef mp(f,\
    \ x):\n    # \u533A\u9593\u66F4\u65B0\u306A\u3089\n    # if f==ide: return x\n\
    \    return f + x\n\n\n# \u65E2\u306B\u9045\u5EF6\u3055\u305B\u3066\u3044\u305F\
    \u64CD\u4F5C\u306B\u3055\u3089\u306B\u64CD\u4F5C\u3092\u8FFD\u52A0\u3059\u308B\
    \u95A2\u6570\n# f \u304C\u8FFD\u52A0\u3059\u308B\u64CD\u4F5C\u3001g \u304C\u3044\
    \u307E\u307E\u3067\u306E\u64CD\u4F5C\ndef comp(f, g):\n    # \u533A\u9593\u66F4\
    \u65B0\u306A\u3089\n    # if f==ide: return g\n    return f + g\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/LazySegtree.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/LazySegtree.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/LazySegtree.py
- /library/algorithm_library/codon/data_structure/LazySegtree.py.html
title: algorithm_library/codon/data_structure/LazySegtree.py
---
