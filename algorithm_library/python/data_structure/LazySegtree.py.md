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
  code: "class _LazyColumns:\n    # PyPy \u3067\u306F\u6574\u6570\u5217\u3092\u6210\
    \u5206\u5225\u306B\u6301\u3064\u3068\u3001\u9577\u5BFF\u547D\u306E\u30BF\u30D7\
    \u30EB\u3092\u5927\u91CF\u306B\u4FDD\u6301\u305B\u305A\u306B\u6E08\u3080\u3002\
    \n    def __init__(s, n, e):\n        s.a, s.b = [e[0]] * n, [e[1]] * n\n    \
    \    s.c = [e[2]] * n if len(e) == 3 else None\n        s.rows = None\n\n    def\
    \ __getitem__(s, i):\n        if s.rows is not None:\n            return s.rows[i]\n\
    \        if s.c is None:\n            return s.a[i], s.b[i]\n        return s.a[i],\
    \ s.b[i], s.c[i]\n\n    def __setitem__(s, i, x):\n        if s.rows is not None:\n\
    \            s.rows[i] = x\n        elif s.c is None and type(x) is tuple and\
    \ len(x) == 2:\n            s.a[i], s.b[i] = x\n        elif s.c is not None and\
    \ type(x) is tuple and len(x) == 3:\n            s.a[i], s.b[i], s.c[i] = x\n\
    \        else:\n            # \u5024\u304C\u5358\u4F4D\u5143\u3068\u7570\u306A\
    \u308B\u578B\u30FB\u6210\u5206\u6570\u306A\u3089\u901A\u5E38\u306E\u30EA\u30B9\
    \u30C8\u306B\u623B\u3059\u3002\n            s.rows = [s[j] for j in range(len(s.a))]\n\
    \            s.a = s.b = s.c = None\n            s.rows[i] = x\n\n\ndef _lazy_storage(n,\
    \ e):\n    if type(e) is tuple and len(e) in (2, 3) and all(type(x) is int for\
    \ x in e):\n        return _LazyColumns(n, e)\n    return [e] * n\n\n\nclass lazy_segtree:\
    \  # \u3059\u3079\u3066 0-index\n    def _all_apply(s, k, f):\n        s.d[k]\
    \ = s.mp(f, s.d[k])\n        if k >= s.z:\n            return\n        if s.pend\
    \ is None:\n            s.lz[k] = s.comp(f, s.lz[k])\n        else:\n        \
    \    # \u672A\u4F1D\u64AD\u306E\u64CD\u4F5C\u304C\u306A\u3051\u308C\u3070\u5408\
    \u6210\u3092\u7701\u7565\u3067\u304D\u308B\u3002\n            s.lz[k] = s.comp(f,\
    \ s.lz[k]) if s.pend[k] else f\n            s.pend[k] = 1\n\n    def _push(s,\
    \ k):\n        lz, pend = s.lz, s.pend\n        if pend is None:\n           \
    \ f = lz[k]\n            if f is s.ide:\n                return\n            lz[k]\
    \ = s.ide\n        else:\n            if not pend[k]:\n                return\n\
    \            f = lz[k]\n            pend[k] = 0\n        s._all_apply(k << 1,\
    \ f)\n        s._all_apply((k << 1) | 1, f)\n\n    def __init__(s, v, op, e, mp,\
    \ comp, ide):\n        s.n = len(v)\n        s.log = (s.n - 1).bit_length()\n\
    \        z = s.z = 1 << s.log\n        d = s.d = _lazy_storage(2 * z, e)\n   \
    \     s.lz = _lazy_storage(z, ide)\n        # \u5217\u3054\u3068\u306B\u6301\u3064\
    \u5834\u5408\u306F\u53D6\u5F97\u6642\u306B\u30BF\u30D7\u30EB\u3092\u4F5C\u308A\
    \u76F4\u3059\u306E\u3067\u3001\u5358\u4F4D\u5143\u3068\u306E is \u6BD4\u8F03\u306F\
    \u4F7F\u3048\u306A\u3044\u3002\n        s.pend = bytearray(z) if isinstance(s.lz,\
    \ _LazyColumns) else None\n        s.e = e\n        s.op = op\n        s.mp =\
    \ mp\n        s.comp = comp\n        s.ide = ide\n        for i, x in enumerate(v,\
    \ z):\n            d[i] = x\n        for i in range(z - 1, 0, -1):\n         \
    \   d[i] = op(d[2 * i], d[2 * i + 1])\n\n    def _push_bounds(s, l, r):\n    \
    \    push = s._push\n        # \u5883\u754C\u304C\u63C3\u308F\u305A\u3001\u4F1D\
    \u64AD\u30FB\u518D\u8A08\u7B97\u304C\u5FC5\u8981\u306B\u306A\u308B\u6700\u521D\
    \u306E\u6BB5\n        left = (l & -l).bit_length()\n        right = (r & -r).bit_length()\n\
    \        # \u5171\u901A\u306E\u7956\u5148\u306F\u53F3\u7AEF\u306E\u7D4C\u8DEF\u3067\
    \u4E00\u5EA6\u3060\u3051\u51E6\u7406\u3059\u308B\u3002\n        split = min(s.log\
    \ + 1, (l ^ r).bit_length())\n        for i in range(s.log, right - 1, -1):\n\
    \            push(r >> i)\n        for i in range(split - 1, left - 1, -1):\n\
    \            push(l >> i)\n        return left, right, split\n\n    # \u533A\u9593\
    \ [l,r) \u306E\u6F14\u7B97\u7D50\u679C\u3092\u8FD4\u3059\n    def prod(s, l, r):\n\
    \        assert 0 <= l <= r <= s.n\n        if l == r:\n            return s.e\n\
    \        if l == 0 and r == s.n:\n            return s.d[1]\n        d, op = s.d,\
    \ s.op\n        l += s.z\n        r += s.z\n        s._push_bounds(l, r)\n   \
    \     sml = smr = s.e\n        while l < r:\n            if l & 1:\n         \
    \       sml = op(sml, d[l])\n                l += 1\n            if r & 1:\n \
    \               smr = op(d[r - 1], smr)\n            l >>= 1\n            r >>=\
    \ 1\n        return op(sml, smr)\n\n    # \u533A\u9593\u64CD\u4F5C\n    # f \u306F\
    \ mp \u306B\u4E0E\u3048\u308B\u5F15\u6570\u306E f\n    def apply(s, l, r, f):\n\
    \        assert 0 <= l <= r <= s.n\n        if l == r:\n            return\n \
    \       d, op, z = s.d, s.op, s.z\n        l += z\n        r += z\n        left,\
    \ right, split = s._push_bounds(l, r)\n        l2, r2 = l, r\n        while l\
    \ < r:\n            if l & 1:\n                s._all_apply(l, f)\n          \
    \      l += 1\n            if r & 1:\n                r -= 1\n               \
    \ s._all_apply(r, f)\n            l >>= 1\n            r >>= 1\n        for i\
    \ in range(left, split):\n            k = l2 >> i\n            d[k] = op(d[2 *\
    \ k], d[2 * k + 1])\n        for i in range(right, s.log + 1):\n            k\
    \ = r2 >> i\n            d[k] = op(d[2 * k], d[2 * k + 1])\n\n    # option: \u4E00\
    \u70B9\u66F4\u65B0\n    def set(s, p, x):\n        assert 0 <= p < s.n\n     \
    \   d, op, push = s.d, s.op, s._push\n        p += s.z\n        for i in range(s.log,\
    \ 0, -1):\n            push(p >> i)\n        d[p] = x\n        p >>= 1\n     \
    \   while p:\n            d[p] = op(d[2 * p], d[2 * p + 1])\n            p >>=\
    \ 1\n\n    # option: d[p] \u3092\u53D6\u5F97\u3059\u308B\n    def get(s, p):\n\
    \        assert 0 <= p < s.n\n        push = s._push\n        p += s.z\n     \
    \   for i in range(s.log, 0, -1):\n            push(p >> i)\n        return s.d[p]\n\
    \n    # option: \u4E00\u70B9\u306B\u5BFE\u3057\u3066\u64CD\u4F5C\u3059\u308B\n\
    \    def apply_point(s, p, f):\n        assert 0 <= p < s.n\n        d, op, push\
    \ = s.d, s.op, s._push\n        p += s.z\n        for i in range(s.log, 0, -1):\n\
    \            push(p >> i)\n        d[p] = s.mp(f, d[p])\n        p >>= 1\n   \
    \     while p:\n            d[p] = op(d[2 * p], d[2 * p + 1])\n            p >>=\
    \ 1\n    \n    # option: \u5168\u533A\u9593\u306E\u6F14\u7B97\u7D50\u679C\u3092\
    \u8FD4\u3059\n    def all_prod(s):\n        return s.d[1]\n\n    # option: check(operate(data[l],data[l+1],...,data[r-1]))\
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
  path: algorithm_library/python/data_structure/LazySegtree.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/data_structure/LazySegtree.py
layout: document
redirect_from:
- /library/algorithm_library/python/data_structure/LazySegtree.py
- /library/algorithm_library/python/data_structure/LazySegtree.py.html
title: algorithm_library/python/data_structure/LazySegtree.py
---
