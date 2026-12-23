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
  code: "# template.py \u306E bit_length \u3092\u4F7F\u3046\u3002\nfrom bisect import\
    \ bisect_left\n\n\n@tuple\nclass _WaveletLevel:\n    bit: int\n    mid: int\n\
    \    zeros: list[u64]\n    prefix: list[u32]\n\n    def rank0(s, l: int, r: int)\
    \ -> tuple[int, int]:\n        # [0, l), [0, r) \u306E 0 \u306E\u500B\u6570\u3092\
    \u307E\u3068\u3081\u3066\u6C42\u3081\u308B\u3002\n        li = l >> 6\n      \
    \  ri = r >> 6\n        a = int(s.prefix[li]) + (s.zeros[li] & ((u64(1) << u64(l\
    \ & 63)) - u64(1))).popcnt()\n        b = int(s.prefix[ri]) + (s.zeros[ri] & ((u64(1)\
    \ << u64(r & 63)) - u64(1))).popcnt()\n        return a, b\n\n\nclass WaveletMatrix:\n\
    \    \"\"\"\u9759\u7684\u306A\u914D\u5217\u306E\u534A\u958B\u533A\u9593 [l, r)\
    \ \u306B\u5BFE\u3059\u308B\u9806\u4F4D\u30FB\u500B\u6570\u30AF\u30A8\u30EA\u3002\
    \n\n    \u5024\u306E\u7A2E\u985E\u6570\u3092 \u03C3 \u3068\u3057\u3066\u3001\u69CB\
    \u7BC9 O(n log(\u03C3+1))\u3001\n    \u5404\u30AF\u30A8\u30EA O(log(\u03C3+1))\u3002\
    \u5024\u306F\u6BD4\u8F03\u30FB\u30CF\u30C3\u30B7\u30E5\u53EF\u80FD\u306A\u3082\
    \u306E\u306B\u9650\u308B\u3002\n    \"\"\"\n\n    def __init__(self, data: list[T],\
    \ T: type):\n        self.n = n = len(data)\n        unique = set(data)\n    \
    \    self.values: list[T] = []\n        self.rank: dict[T, int] = {}\n       \
    \ a: list[int] = []\n        # \u6574\u6570\u306E\u5024\u57DF\u304C\u72ED\u3051\
    \u308C\u3070\u6700\u5C0F\u5024\u3092\u5F15\u304F\u3060\u3051\u3067\u3001\u5EA7\
    \u6A19\u5727\u7E2E\u306B\u6BD4\u3079\u3066\u9AD8\u3005 1 \u6BB5\u5897\u3048\u308B\
    \u3002\n        if isinstance(data, list[int]) and n:\n            lo, hi = min(unique),\
    \ max(unique)\n            if Int[128](hi) - Int[128](lo) < Int[128](2 * len(unique)):\n\
    \                self.values = [lo + i for i in range(hi - lo + 1)]\n        \
    \        a = [x - lo for x in data]\n        if not self.values:\n           \
    \ self.values = sorted(unique)\n            self.rank = {x: i for i, x in enumerate(self.values)}\n\
    \            a = [self.rank[x] for x in data]\n        self.levels: list[_WaveletLevel]\
    \ = []\n        ones = [0] * n\n        num_blocks = (n >> 6) + 1\n        for\
    \ shift in range(bit_length(max(0, len(self.values) - 1)) - 1, -1, -1):\n    \
    \        # r = n \u3067\u3082\u30D6\u30ED\u30C3\u30AF\u3092\u53C2\u7167\u3067\u304D\
    \u308B\u3088\u3046\u306B\u3059\u308B\u3002\n            zeros = [u64(0)] * num_blocks\n\
    \            prefix = [u32(0)] * num_blocks\n            z = 0\n            for\
    \ i in range(n):\n                x = a[i]\n                if ((x >> shift) &\
    \ 1) == 0:\n                    zeros[i >> 6] |= u64(1) << u64(i & 63)\n     \
    \               a[z] = x\n                    z += 1\n                else:\n\
    \                    ones[i - z] = x\n            total = 0\n            for i\
    \ in range(num_blocks):\n                prefix[i] = u32(total)\n            \
    \    total += zeros[i].popcnt()\n            self.levels.append(_WaveletLevel(1\
    \ << shift, total, zeros, prefix))\n            if shift and z < n:\n        \
    \        str.memcpy(\n                    (a.arr.ptr + z).as_byte(),\n       \
    \             ones.arr.ptr.as_byte(),\n                    (n - z) * 8,\n    \
    \            )\n\n    def kth_smallest(s, l, r, k):\n        \"\"\"\u5C0F\u3055\
    \u3044\u65B9\u304B\u3089 k \u756A\u76EE\u306E\u5024\u3092\u8FD4\u3059\u3002k \u306F\
    \ 0 \u59CB\u307E\u308A\u3002\"\"\"\n        assert 0 <= l <= r <= s.n and 0 <=\
    \ k < r - l\n        x = 0\n        for level in s.levels:\n            a, b =\
    \ level.rank0(l, r)\n            if k < b - a:\n                l, r = a, b\n\
    \            else:\n                k -= b - a\n                x |= level.bit\n\
    \                l, r = level.mid + l - a, level.mid + r - b\n        return s.values[x]\n\
    \n    def kth_largest(s, l, r, k):\n        \"\"\"\u5927\u304D\u3044\u65B9\u304B\
    \u3089 k \u756A\u76EE\u306E\u5024\u3092\u8FD4\u3059\u3002k \u306F 0 \u59CB\u307E\
    \u308A\u3002\"\"\"\n        return s.kth_smallest(l, r, r - l - 1 - k)\n\n   \
    \ def _lower_bound(s, x):\n        if isinstance(s.values, list[int]) and isinstance(x,\
    \ int):\n            if len(s.rank) == 0 and s.values:\n                if x <=\
    \ s.values[0]:\n                    return 0\n                if x > s.values[-1]:\n\
    \                    return len(s.values)\n                return x - s.values[0]\n\
    \        return bisect_left(s.values, x)\n\n    def count(s, l, r, x):\n     \
    \   \"\"\"x \u306E\u51FA\u73FE\u56DE\u6570\u3092\u8FD4\u3059\u3002\"\"\"\n   \
    \     assert 0 <= l <= r <= s.n\n        if len(s.rank):\n            i = s.rank.get(x,\
    \ -1)\n            if i < 0:\n                return 0\n        else:\n      \
    \      i = s._lower_bound(x)\n            if i == len(s.values) or s.values[i]\
    \ != x:\n                return 0\n        for level in s.levels:\n          \
    \  a, b = level.rank0(l, r)\n            if i & level.bit:\n                l,\
    \ r = level.mid + l - a, level.mid + r - b\n            else:\n              \
    \  l, r = a, b\n        return r - l\n\n    def count_lt(s, l, r, x):\n      \
    \  \"\"\"x \u672A\u6E80\u306E\u8981\u7D20\u6570\u3092\u8FD4\u3059\u3002\"\"\"\n\
    \        assert 0 <= l <= r <= s.n\n        i = s._lower_bound(x)\n        if\
    \ i <= 0:\n            return 0\n        if i >= len(s.values):\n            return\
    \ r - l\n        less = 0\n        for level in s.levels:\n            a, b =\
    \ level.rank0(l, r)\n            if i & level.bit:\n                # 0 \u5074\
    \u306F\u3059\u3079\u3066 x \u672A\u6E80\u30021 \u5074\u3060\u3051\u3092\u6B21\u306E\
    \u6BB5\u3067\u8ABF\u3079\u308B\u3002\n                less += b - a\n        \
    \        l, r = level.mid + l - a, level.mid + r - b\n            else:\n    \
    \            l, r = a, b\n        return less\n\n    def range_freq(s, l, r, lower,\
    \ upper):\n        \"\"\"lower \u4EE5\u4E0A upper \u672A\u6E80\u306E\u8981\u7D20\
    \u6570\u3092\u8FD4\u3059\u3002\"\"\"\n        if lower >= upper:\n           \
    \ return 0\n        return s.count_lt(l, r, upper) - s.count_lt(l, r, lower)\n\
    \n    def prev_value(s, l, r, x):\n        \"\"\"x \u672A\u6E80\u306E\u6700\u5927\
    \u5024\u3092\u8FD4\u3059\u3002\u5B58\u5728\u3057\u306A\u3051\u308C\u3070 None\u3002\
    \"\"\"\n        k = s.count_lt(l, r, x)\n        return s.kth_smallest(l, r, k\
    \ - 1) if k else None\n\n    def next_value(s, l, r, x):\n        \"\"\"x \u4EE5\
    \u4E0A\u306E\u6700\u5C0F\u5024\u3092\u8FD4\u3059\u3002\u5B58\u5728\u3057\u306A\
    \u3051\u308C\u3070 None\u3002\"\"\"\n        k = s.count_lt(l, r, x)\n       \
    \ return s.kth_smallest(l, r, k) if k < r - l else None\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/WaveletMatrix.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/WaveletMatrix.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/WaveletMatrix.py
- /library/algorithm_library/codon/data_structure/WaveletMatrix.py.html
title: algorithm_library/codon/data_structure/WaveletMatrix.py
---
