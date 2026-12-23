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
  code: "# Segtree.py \u3092\u5199\u7D4C\u6E08\u307F\u306E\u5834\u5408\u306E\u5909\
    \u66F4\u624B\u9806:\n# 1. \u4F7F\u3046\u6210\u5206\u6570\u306E Columns \u30AF\u30E9\
    \u30B9\u30921\u3064\u8FFD\u52A0\u3059\u308B\uFF082\u6210\u5206\u306A\u3089 Columns2\uFF09\
    \u3002\n# 2. segtree \u306E __init__ \u5168\u4F53\u3092\u3001\u4E0B\u306E __init__\
    \ \u306B\u5DEE\u3057\u66FF\u3048\u308B\u3002\n# 3. add \u3082\u4F7F\u3046\u5834\
    \u5408\u306F\u3001\u4E0B\u306E\u300C\u5909\u66F4\u300D\u3068\u4ED8\u3051\u305F\
    2\u884C\u3092\u53CD\u6620\u3059\u308B\u3002\n# \u307B\u304B\u306E\u30E1\u30BD\u30C3\
    \u30C9\u306F\u305D\u306E\u307E\u307E\u4F7F\u3048\u308B\u3002\n# \u547C\u3073\u51FA\
    \u3057: segtree(v, op, (0, 0), Columns2)  # op \u306B\u5408\u3046\u5358\u4F4D\u5143\
    \u3092\u6E21\u3059\n\n\nclass Columns2:\n    __slots__ = (\"a\", \"b\")\n\n  \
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
    \ TupleSegtree:  # \u3059\u3079\u3066 0-index\n    # \u5909\u66F4: __init__ \u5168\
    \u4F53\u3092\u5DEE\u3057\u66FF\u3048\u308B\u3002\n    # columns \u306B\u4F7F\u3046\
    \u30AF\u30E9\u30B9\u3092\u76F4\u63A5\u6307\u5B9A\u3059\u308B\u3002\n    def __init__(s,\
    \ v, op, e, columns):\n        s.n = len(v)\n        z = s.z = 1 << (max(1, s.n)\
    \ - 1).bit_length()\n        s.e = e = tuple(e)\n        s.op = op\n        d\
    \ = s.d = columns(2 * z, e)  # [e] \u306E\u30EA\u30B9\u30C8\u3092 Columns \u306B\
    \u7F6E\u304D\u63DB\u3048\u308B\n        for i, value in enumerate(v, z):  # Columns\
    \ \u306F\u30B9\u30E9\u30A4\u30B9\u4EE3\u5165\u3067\u304D\u306A\u3044\u306E\u3067\
    1\u70B9\u305A\u3064\n            d[i] = value\n        for i in range(z - 1, 0,\
    \ -1):\n            d[i] = op(d[2 * i], d[2 * i + 1])\n\n    def _rebuild(s, p):\n\
    \        d, op = s.d, s.op\n        while p > 1:\n            p >>= 1\n      \
    \      d[p] = op(d[2 * p], d[2 * p + 1])\n\n    # 1 \u70B9\u66F4\u65B0\n    def\
    \ set(s, p, x):\n        assert 0 <= p < s.n\n        p += s.z\n        s.d[p]\
    \ = x\n        s._rebuild(p)\n\n    # 1 \u70B9\u52A0\u7B97\uFF08\u30BF\u30D7\u30EB\
    \u306E\u6210\u5206\u3054\u3068\u306B\u52A0\u7B97\uFF09\n    def add(s, p, x):\n\
    \        assert 0 <= p < s.n\n        assert len(x) == len(s.e)  # \u5909\u66F4\
    : \u3053\u306E\u884C\u3092\u8FFD\u52A0\n        p += s.z\n        s.d[p] = tuple(a\
    \ + b for a, b in zip(s.d[p], x))  # \u5909\u66F4: s.d[p] += x \u3092\u7F6E\u304D\
    \u63DB\u3048\u308B\n        s._rebuild(p)\n\n    # \u5143\u306E\u914D\u5217\u306E\
    \ p \u756A\u76EE\u306E\u8981\u7D20\u3092\u53D6\u5F97\n    def get(s, p):\n   \
    \     assert 0 <= p < s.n\n        return s.d[p + s.z]\n\n    # [l,r) \u306E\u6F14\
    \u7B97\u7D50\u679C\u3092\u8FD4\u3059\n    def prod(s, l, r):\n        assert 0\
    \ <= l <= r <= s.n\n        if l == r:\n            return s.e\n        d, op\
    \ = s.d, s.op\n        sml = smr = s.e\n        l += s.z\n        r += s.z\n \
    \       while l < r:\n            if l & 1:\n                sml = op(sml, d[l])\n\
    \                l += 1\n            if r & 1:\n                smr = op(d[r -\
    \ 1], smr)\n            l >>= 1\n            r >>= 1\n        return op(sml, smr)\n\
    \n    # \u5168\u533A\u9593\u306E\u6F14\u7B97\u7D50\u679C\u3092\u8FD4\u3059\n \
    \   def all_prod(s):\n        return s.d[1]\n\n    def max_right(s, l, check):\n\
    \        \"\"\"check(prod(l, r)) \u3092\u6E80\u305F\u3059\u6700\u5927\u306E r\u3002\
    check(e) \u304C\u771F\u3067\u5358\u8ABF\u3067\u3042\u308B\u3053\u3068\u3002\"\"\
    \"\n        assert 0 <= l <= s.n\n        assert check(s.e)\n        if l == s.n:\n\
    \            return s.n\n        d, op, z = s.d, s.op, s.z\n        l += z\n \
    \       sm = s.e\n        while True:\n            while l % 2 == 0:\n       \
    \         l >>= 1\n            nxt = op(sm, d[l])\n            if not check(nxt):\n\
    \                while l < z:\n                    l *= 2\n                  \
    \  nxt = op(sm, d[l])\n                    if check(nxt):\n                  \
    \      sm = nxt\n                        l += 1\n                return l - z\n\
    \            sm = nxt\n            l += 1\n            if (l & -l) == l:\n   \
    \             return s.n\n\n    def min_left(s, r, check):\n        \"\"\"check(prod(l,\
    \ r)) \u3092\u6E80\u305F\u3059\u6700\u5C0F\u306E l\u3002check(e) \u304C\u771F\u3067\
    \u5358\u8ABF\u3067\u3042\u308B\u3053\u3068\u3002\"\"\"\n        assert 0 <= r\
    \ <= s.n\n        assert check(s.e)\n        if r == 0:\n            return 0\n\
    \        d, op, z = s.d, s.op, s.z\n        r += z\n        sm = s.e\n       \
    \ while True:\n            r -= 1\n            while r > 1 and r % 2:\n      \
    \          r >>= 1\n            nxt = op(d[r], sm)\n            if not check(nxt):\n\
    \                while r < z:\n                    r = 2 * r + 1\n           \
    \         nxt = op(d[r], sm)\n                    if check(nxt):\n           \
    \             sm = nxt\n                        r -= 1\n                return\
    \ r + 1 - z\n            sm = nxt\n            if (r & -r) == r:\n           \
    \     return 0\n\n    # print(seg) \u3067\u8449\u306E\u5024\uFF08\u5143\u306E\u914D\
    \u5217\uFF09\u3092\u8868\u793A\u3059\u308B\n    def __str__(s):\n        return\
    \ str([s.get(i) for i in range(s.n)])\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/data_structure/TupleSegtree.py
  requiredBy: []
  timestamp: '2026-12-23 19:57:07+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/data_structure/TupleSegtree.py
layout: document
redirect_from:
- /library/algorithm_library/python/data_structure/TupleSegtree.py
- /library/algorithm_library/python/data_structure/TupleSegtree.py.html
title: algorithm_library/python/data_structure/TupleSegtree.py
---
