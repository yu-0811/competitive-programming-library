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
  code: "# template.py \u306E bit_length \u3092\u4F7F\u3046\u3002\nclass segtree:\
    \  # \u3059\u3079\u3066 0-index\n    def __init__(self, v, op, e):\n        self.n\
    \ = len(v)\n        self.op = op\n        self.e = e\n        z = self.z = 1 <<\
    \ bit_length(max(1, self.n) - 1)\n        d = self.d = List(Array(2 * z), 2 *\
    \ z)\n        d[0] = e\n        for i in range(self.n):\n            d[z + i]\
    \ = v[i]\n        for i in range(self.n, z):\n            d[z + i] = e\n     \
    \   for i in range(z - 1, 0, -1):\n            d[i] = op(d[2 * i], d[2 * i + 1])\n\
    \n    def _rebuild(s, p):\n        d, op = s.d, s.op\n        while p > 1:\n \
    \           p >>= 1\n            d[p] = op(d[2 * p], d[2 * p + 1])\n\n    # 1\
    \ \u70B9\u66F4\u65B0\n    def set(s, p, x):\n        assert 0 <= p < s.n\n   \
    \     p += s.z\n        s.d[p] = x\n        s._rebuild(p)\n\n    # \u5143\u306E\
    \u914D\u5217\u306E p \u756A\u76EE\u306E\u8981\u7D20\u3092\u53D6\u5F97\n    def\
    \ get(s, p):\n        assert 0 <= p < s.n\n        return s.d[p + s.z]\n\n   \
    \ # [l,r) \u306E\u6F14\u7B97\u7D50\u679C\u3092\u8FD4\u3059\n    def prod(s, l,\
    \ r):\n        assert 0 <= l <= r <= s.n\n        d, op = s.d, s.op\n        sml\
    \ = smr = s.e\n        l += s.z\n        r += s.z\n        while l < r:\n    \
    \        if l & 1:\n                sml = op(sml, d[l])\n                l +=\
    \ 1\n            if r & 1:\n                smr = op(d[r - 1], smr)\n        \
    \    l >>= 1\n            r >>= 1\n        return op(sml, smr)\n\n    # option:\
    \ 1 \u70B9\u52A0\u7B97\n    def add(s, p, x):\n        assert 0 <= p < s.n\n \
    \       p += s.z\n        s.d[p] += x\n        s._rebuild(p)\n\n    # option:\
    \ \u5168\u533A\u9593\u306E\u6F14\u7B97\u7D50\u679C\u3092\u8FD4\u3059\n    def\
    \ all_prod(s):\n        return s.d[1]\n\n    # option: check(operate(data[l],data[l+1],...,data[r-1]))\
    \ = True\n    # \u3092\u6E80\u305F\u3059\u6700\u5927\u306E r \u3092\u8FD4\u3059\
    \n    def max_right(s, l, check):\n        assert 0 <= l <= s.n\n        assert\
    \ check(s.e)\n        if l == s.n:\n            return s.n\n        d, op, z =\
    \ s.d, s.op, s.z\n        l += z\n        sm = s.e\n        while True:\n    \
    \        while l % 2 == 0:\n                l >>= 1\n            nxt = op(sm,\
    \ d[l])\n            if not check(nxt):\n                while l < z:\n      \
    \              l *= 2\n                    nxt = op(sm, d[l])\n              \
    \      if check(nxt):\n                        sm = nxt\n                    \
    \    l += 1\n                return l - z\n            sm = nxt\n            l\
    \ += 1\n            if (l & -l) == l:\n                return s.n\n\n    # option:\
    \ check(operate(data[l],data[l+1],...,data[r-1])) = True\n    # \u3092\u6E80\u305F\
    \u3059\u6700\u5C0F\u306E l \u3092\u8FD4\u3059\n    def min_left(s, r, check):\n\
    \        assert 0 <= r <= s.n\n        assert check(s.e)\n        if r == 0:\n\
    \            return 0\n        d, op, z = s.d, s.op, s.z\n        r += z\n   \
    \     sm = s.e\n        while True:\n            r -= 1\n            while r >\
    \ 1 and (r % 2):\n                r >>= 1\n            nxt = op(d[r], sm)\n  \
    \          if not check(nxt):\n                while r < z:\n                \
    \    r = 2 * r + 1\n                    nxt = op(d[r], sm)\n                 \
    \   if check(nxt):\n                        sm = nxt\n                       \
    \ r -= 1\n                return r + 1 - z\n            sm = nxt\n           \
    \ if (r & -r) == r:\n                return 0\n\n    # option: print(seg) \u3067\
    \u8449\u306E\u5024\uFF08\u5143\u306E\u914D\u5217\uFF09\u3092\u8868\u793A\u3059\
    \u308B\n    def __str__(s):\n        return str([s.get(i) for i in range(s.n)])\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/Segtree.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/Segtree.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/Segtree.py
- /library/algorithm_library/codon/data_structure/Segtree.py.html
title: algorithm_library/codon/data_structure/Segtree.py
---
