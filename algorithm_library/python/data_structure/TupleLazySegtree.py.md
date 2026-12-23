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
  code: "# \u30BF\u30D7\u30EB\u306F\u6210\u5206\u3054\u3068\u306E\u914D\u5217\u306B\
    \u3001\u6574\u6570\u306F\u901A\u5E38\u306E\u30EA\u30B9\u30C8\u306B\u683C\u7D0D\
    \u3059\u308B\u9045\u5EF6\u30BB\u30B0\u6728\u3002\n# \u30BF\u30D7\u30EB\u306E\u5074\
    \u3060\u3051\u6210\u5206\u6570\u306B\u5408\u3046 Columns \u30AF\u30E9\u30B9\u3092\
    \u6307\u5B9A\u3059\u308B\u3002\n# TupleLazySegtree(v, op, (0, 0), mp, comp, 0,\
    \ columns=Columns2)      # \u5024\u3060\u3051\u30BF\u30D7\u30EB\n# TupleLazySegtree(v,\
    \ op, 0, mp, comp, (1, 0), lazy_columns=Columns2) # \u4F5C\u7528\u3060\u3051\u30BF\
    \u30D7\u30EB\n# TupleLazySegtree(v, op, e, mp, comp, ide, Columns2, Columns2)\
    \       # \u4E21\u65B9\u30BF\u30D7\u30EB\n# LazySegtree.py \u3092\u5199\u7D4C\u6E08\
    \u307F\u306A\u3089\u3001\u5FC5\u8981\u306A Columns \u30AF\u30E9\u30B9\u3092\u8FFD\
    \u52A0\u3057\u3001\n# __init__ \u3092\u4E0B\u306E\u3082\u306E\u306B\u5DEE\u3057\
    \u66FF\u3048\u308C\u3070\u3088\u3044\u3002pend \u306F\u5E38\u306B bytearray \u3092\
    \u4F7F\u3046\u3002\n\n\nclass Columns2:\n    __slots__ = (\"a\", \"b\")\n\n  \
    \  def __init__(s, n, e):\n        s.a = [e[0]] * n\n        s.b = [e[1]] * n\n\
    \n    def __getitem__(s, i):\n        return s.a[i], s.b[i]\n\n    def __setitem__(s,\
    \ i, x):\n        s.a[i], s.b[i] = x\n\n\nclass Columns3:\n    __slots__ = (\"\
    a\", \"b\", \"c\")\n\n    def __init__(s, n, e):\n        s.a = [e[0]] * n\n \
    \       s.b = [e[1]] * n\n        s.c = [e[2]] * n\n\n    def __getitem__(s, i):\n\
    \        return s.a[i], s.b[i], s.c[i]\n\n    def __setitem__(s, i, x):\n    \
    \    s.a[i], s.b[i], s.c[i] = x\n\nclass Columns4:\n    __slots__ = (\"a\", \"\
    b\", \"c\", \"d\")\n\n    def __init__(s, n, e):\n        s.a = [e[0]] * n\n \
    \       s.b = [e[1]] * n\n        s.c = [e[2]] * n\n        s.d = [e[3]] * n\n\
    \n    def __getitem__(s, i):\n        return s.a[i], s.b[i], s.c[i], s.d[i]\n\n\
    \    def __setitem__(s, i, x):\n        s.a[i], s.b[i], s.c[i], s.d[i] = x\n\n\
    class Columns5:\n    __slots__ = (\"a\", \"b\", \"c\", \"d\", \"e\")\n\n    def\
    \ __init__(s, n, e):\n        s.a = [e[0]] * n\n        s.b = [e[1]] * n\n   \
    \     s.c = [e[2]] * n\n        s.d = [e[3]] * n\n        s.e = [e[4]] * n\n\n\
    \    def __getitem__(s, i):\n        return s.a[i], s.b[i], s.c[i], s.d[i], s.e[i]\n\
    \n    def __setitem__(s, i, x):\n        s.a[i], s.b[i], s.c[i], s.d[i], s.e[i]\
    \ = x\n\nclass Columns6:\n    __slots__ = (\"a\", \"b\", \"c\", \"d\", \"e\",\
    \ \"f\")\n\n    def __init__(s, n, e):\n        s.a = [e[0]] * n\n        s.b\
    \ = [e[1]] * n\n        s.c = [e[2]] * n\n        s.d = [e[3]] * n\n        s.e\
    \ = [e[4]] * n\n        s.f = [e[5]] * n\n\n    def __getitem__(s, i):\n     \
    \   return s.a[i], s.b[i], s.c[i], s.d[i], s.e[i], s.f[i]\n\n    def __setitem__(s,\
    \ i, x):\n        s.a[i], s.b[i], s.c[i], s.d[i], s.e[i], s.f[i] = x\n\nclass\
    \ TupleLazySegtree:\n    def __init__(s, v, op, e, mp, comp, ide, columns=None,\
    \ lazy_columns=None):\n        s.n = len(v)\n        s.log = (max(1, s.n) - 1).bit_length()\n\
    \        z = s.z = 1 << s.log\n        s.e = tuple(e) if columns is not None else\
    \ e\n        s.ide = tuple(ide) if lazy_columns is not None else ide\n       \
    \ s.op = op\n        s.mp = mp\n        s.comp = comp\n        d = s.d = columns(2\
    \ * z, s.e) if columns is not None else [e] * (2 * z)\n        s.lz = lazy_columns(z,\
    \ s.ide) if lazy_columns is not None else [ide] * z\n        s.pend = bytearray(z)\
    \  # \u5404\u5185\u90E8\u30CE\u30FC\u30C9\u306B\u672A\u4F1D\u64AD\u306E\u30BF\u30B0\
    \u304C\u3042\u308B\u304B\n        for i, value in enumerate(v, z):  # Columns\
    \ \u306F\u30B9\u30E9\u30A4\u30B9\u4EE3\u5165\u3067\u304D\u306A\u3044\u306E\u3067\
    1\u70B9\u305A\u3064\n            d[i] = value\n        for i in range(z - 1, 0,\
    \ -1):\n            d[i] = op(d[2 * i], d[2 * i + 1])\n\n    def _all_apply(s,\
    \ k, f):\n        s.d[k] = s.mp(f, s.d[k])\n        if k < s.z:\n            s.lz[k]\
    \ = s.comp(f, s.lz[k]) if s.pend[k] else f\n            s.pend[k] = 1\n\n    def\
    \ _push(s, k):\n        if not s.pend[k]:\n            return\n        f = s.lz[k]\n\
    \        s.pend[k] = 0\n        s._all_apply(k << 1, f)\n        s._all_apply((k\
    \ << 1) | 1, f)\n\n    def set(s, p, x):\n        \"\"\"p \u756A\u76EE\u306E\u5024\
    \u3092 x \u306B\u66F4\u65B0\u3059\u308B\u3002\"\"\"\n        assert 0 <= p < s.n\n\
    \        d, op, push = s.d, s.op, s._push\n        p += s.z\n        for i in\
    \ range(s.log, 0, -1):\n            push(p >> i)\n        d[p] = x\n        p\
    \ >>= 1\n        while p:\n            d[p] = op(d[2 * p], d[2 * p + 1])\n   \
    \         p >>= 1\n\n    def get(s, p):\n        assert 0 <= p < s.n\n       \
    \ push = s._push\n        p += s.z\n        for i in range(s.log, 0, -1):\n  \
    \          push(p >> i)\n        return s.d[p]\n\n    def _push_bounds(s, l, r):\n\
    \        push = s._push\n        # \u5883\u754C\u304C\u63C3\u308F\u305A\u3001\u4F1D\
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
    \ = r2 >> i\n            d[k] = op(d[2 * k], d[2 * k + 1])\n\n    def all_prod(s):\n\
    \        return s.d[1]\n\n    def apply_point(s, p, f):\n        assert 0 <= p\
    \ < s.n\n        d, op, push = s.d, s.op, s._push\n        p += s.z\n        for\
    \ i in range(s.log, 0, -1):\n            push(p >> i)\n        d[p] = s.mp(f,\
    \ d[p])\n        p >>= 1\n        while p:\n            d[p] = op(d[2 * p], d[2\
    \ * p + 1])\n            p >>= 1\n\n    def max_right(s, l, check):\n        \"\
    \"\"check(prod(l, r)) \u3092\u6E80\u305F\u3059\u6700\u5927\u306E r\u3002check(e)\
    \ \u304C\u771F\u3067\u5358\u8ABF\u3067\u3042\u308B\u3053\u3068\u3002\"\"\"\n \
    \       assert 0 <= l <= s.n\n        assert check(s.e)\n        if l == s.n:\n\
    \            return s.n\n        d, op, push = s.d, s.op, s._push\n        z =\
    \ s.z\n        l += z\n        for i in range(s.log, 0, -1):\n            push(l\
    \ >> i)\n        sm = s.e\n        while True:\n            while l % 2 == 0:\n\
    \                l >>= 1\n            nxt = op(sm, d[l])\n            if not check(nxt):\n\
    \                while l < z:\n                    push(l)\n                 \
    \   l *= 2\n                    nxt = op(sm, d[l])\n                    if check(nxt):\n\
    \                        sm = nxt\n                        l += 1\n          \
    \      return l - z\n            sm = nxt\n            l += 1\n            if\
    \ (l & -l) == l:\n                return s.n\n\n    def min_left(s, r, check):\n\
    \        \"\"\"check(prod(l, r)) \u3092\u6E80\u305F\u3059\u6700\u5C0F\u306E l\u3002\
    check(e) \u304C\u771F\u3067\u5358\u8ABF\u3067\u3042\u308B\u3053\u3068\u3002\"\"\
    \"\n        assert 0 <= r <= s.n\n        assert check(s.e)\n        if r == 0:\n\
    \            return 0\n        d, op, push = s.d, s.op, s._push\n        z = s.z\n\
    \        r += z\n        for i in range(s.log, 0, -1):\n            push((r -\
    \ 1) >> i)\n        sm = s.e\n        while True:\n            r -= 1\n      \
    \      while r > 1 and r % 2:\n                r >>= 1\n            nxt = op(d[r],\
    \ sm)\n            if not check(nxt):\n                while r < z:\n        \
    \            push(r)\n                    r = 2 * r + 1\n                    nxt\
    \ = op(d[r], sm)\n                    if check(nxt):\n                       \
    \ sm = nxt\n                        r -= 1\n                return r + 1 - z\n\
    \            sm = nxt\n            if (r & -r) == r:\n                return 0\n\
    \n    def __str__(s):\n        return str([s.get(i) for i in range(s.n)])\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/data_structure/TupleLazySegtree.py
  requiredBy: []
  timestamp: '2026-12-23 19:57:07+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/data_structure/TupleLazySegtree.py
layout: document
redirect_from:
- /library/algorithm_library/python/data_structure/TupleLazySegtree.py
- /library/algorithm_library/python/data_structure/TupleLazySegtree.py.html
title: algorithm_library/python/data_structure/TupleLazySegtree.py
---
