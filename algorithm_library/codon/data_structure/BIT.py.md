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
  code: "# template.py \u306E bit_length \u3092\u4F7F\u3046\u3002\nclass RangeAddBIT:\
    \  # \u533A\u9593\u52A0\u7B97\u533A\u9593\u548C\n    def __init__(self, n: int):\n\
    \        self.n = n\n        self.bit = [[0] * n for _ in range(2)]\n\n    # \u521D\
    \u671F\u914D\u5217 a \u304B\u3089 O(n) \u3067\u69CB\u7BC9\u3059\u308B\u5834\u5408\
    \u306F __init__ \u3092\u3053\u3061\u3089\u306B\u5DEE\u3057\u66FF\u3048\u308B\u3002\
    \n    # def __init__(self, a):\n    #     n = self.n = len(a)\n    #     b0, b1\
    \ = self.bit = [[0] * n, [0] * n]\n    #     p = 0\n    #     for i, x in enumerate(a):\n\
    \    #         d = x - p\n    #         p = x\n    #         b0[i] -= i * d\n\
    \    #         b1[i] += d\n    #         j = i | (i + 1)\n    #         if j <\
    \ n:\n    #             b0[j] += b0[i]\n    #             b1[j] += b1[i]\n\n \
    \   def rangeadd(s, l, r, x):  # [l,r)\u306Bx\u3092\u52A0\u7B97\n        b0, b1\
    \ = s.bit\n        n = s.n\n        c = -x * l\n        while l < n:\n       \
    \     b0[l] += c\n            b1[l] += x\n            l |= l + 1\n        c =\
    \ x * r\n        while r < n:\n            b0[r] += c\n            b1[r] -= x\n\
    \            r |= r + 1\n\n    def _sum(s, i): # \u533A\u9593 [0, i) \u306E\u548C\
    \n        b0, b1 = s.bit\n        s0 = s1 = 0\n        idx = i - 1\n        while\
    \ idx >= 0:\n            s0 += b0[idx]\n            s1 += b1[idx]\n          \
    \  idx = (idx & (idx + 1)) - 1\n        return s0 + s1 * i\n\n    def sum(s, l,\
    \ r): # \u533A\u9593 [l, r) \u306E\u548C\n        return s._sum(r) - s._sum(l)\n\
    \n    # a[0] + ... + a[x] >= w \u3068\u306A\u308B\u6700\u5C0F\u306E x \u3092 O(log\
    \ n) \u3067\u6C42\u3081\u308B\n    # \u5404\u8981\u7D20\u306F\u975E\u8CA0\u3067\
    \u3042\u308B\u3053\u3068\u3002w <= 0 \u306A\u3089 0\u3001\u898B\u3064\u304B\u3089\
    \u306A\u3051\u308C\u3070 n\n    def lower_bound(s, w):\n        if w <= 0:\n \
    \           return 0\n\n        b0, b1 = s.bit\n        n = s.n\n        x = -1\n\
    \        s0 = s1 = 0\n        step = 1 << bit_length(n)\n        while step:\n\
    \            nxt = x + step\n            if nxt < n:\n                t0 = s0\
    \ + b0[nxt]\n                t1 = s1 + b1[nxt]\n                if t0 + t1 * (nxt\
    \ + 1) < w:\n                    x, s0, s1 = nxt, t0, t1\n            step >>=\
    \ 1\n        return x + 1\n\n\nclass BIT:  # 1\u70B9\u52A0\u7B97\u533A\u9593\u548C\
    \n    def __init__(self, a):\n        d = self.d = a\n        n = self.n = len(d)\n\
    \        for i in range(n):\n            j = i | (i + 1)\n            if j < n:\n\
    \                d[j] += d[i]\n\n    def add(s, p, x):\n        assert 0 <= p\
    \ < s.n\n        d = s.d\n        while p < s.n:\n            d[p] += x\n    \
    \        p |= p + 1\n\n    def set(s, p, x):\n        s.add(p, x - s.get(p))\n\
    \n    def get(s, p):\n        return s.prod(p, p + 1)\n\n    def prod0(s, r):\n\
    \        res = 0\n        while r:\n            res += s.d[r - 1]\n          \
    \  r &= r - 1\n        return res\n\n    def prod(s, l, r):\n        assert 0\
    \ <= l <= r <= s.n\n        return s.prod0(r) - s.prod0(l)\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/BIT.py
  requiredBy: []
  timestamp: '2026-12-11 16:29:36+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/BIT.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/BIT.py
- /library/algorithm_library/codon/data_structure/BIT.py.html
title: algorithm_library/codon/data_structure/BIT.py
---
