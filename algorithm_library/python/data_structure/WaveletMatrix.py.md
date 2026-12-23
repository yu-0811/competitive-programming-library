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
  code: "from bisect import bisect_left\n\n\nclass _WaveletLevel:\n    def __init__(s,\
    \ bit, blocks):\n        s.bit = bit\n        s.blocks = blocks\n        # \u4E0B\
    \u4F4D 16 \u30D3\u30C3\u30C8\u306F 0 \u5074\u306B\u9032\u3080\u4F4D\u7F6E\u3001\
    \u4E0A\u4F4D\u306F\u30D6\u30ED\u30C3\u30AF\u306E\u624B\u524D\u307E\u3067\u306E\
    \ 0 \u306E\u500B\u6570\u3002\n        total = 0\n        for i, block in enumerate(blocks):\n\
    \            blocks[i] = (total << 16) | block\n            total += block.bit_count()\n\
    \        s.mid = total\n\n    def rank0(s, l, r):\n        # [0, l), [0, r) \u306E\
    \ 0 \u306E\u500B\u6570\u3092\u307E\u3068\u3081\u3066\u6C42\u3081\u308B\u3002\n\
    \        u, v = s.blocks[l >> 4], s.blocks[r >> 4]\n        a = (u >> 16) + (u\
    \ & ((1 << (l & 15)) - 1)).bit_count()\n        b = (v >> 16) + (v & ((1 << (r\
    \ & 15)) - 1)).bit_count()\n        return a, b\n\n\nclass WaveletMatrix:\n  \
    \  \"\"\"\u9759\u7684\u306A\u914D\u5217\u306E\u534A\u958B\u533A\u9593 [l, r) \u306B\
    \u5BFE\u3059\u308B\u9806\u4F4D\u30FB\u500B\u6570\u30AF\u30A8\u30EA\u3002\n\n \
    \   \u5024\u306E\u7A2E\u985E\u6570\u3092 \u03C3 \u3068\u3057\u3066\u3001\u69CB\
    \u7BC9 O(n log(\u03C3+1))\u3001\n    \u5404\u30AF\u30A8\u30EA O(log(\u03C3+1))\u3002\
    \u5024\u306F\u6BD4\u8F03\u30FB\u30CF\u30C3\u30B7\u30E5\u53EF\u80FD\u306A\u3082\
    \u306E\u306B\u9650\u308B\u3002\n    \"\"\"\n\n    def __init__(s, data):\n   \
    \     s.n = n = len(data)\n        unique = set(data)\n        # \u6574\u6570\u306E\
    \u5024\u57DF\u304C\u72ED\u3051\u308C\u3070\u6700\u5C0F\u5024\u3092\u5F15\u304F\
    \u3060\u3051\u3067\u3001\u5EA7\u6A19\u5727\u7E2E\u306B\u6BD4\u3079\u3066\u9AD8\
    \u3005 1 \u6BB5\u5897\u3048\u308B\u3002\n        if n and all(type(x) is int for\
    \ x in data):\n            lo, hi = min(unique), max(unique)\n        else:\n\
    \            lo = hi = None\n        if lo is not None and hi - lo < 2 * len(unique):\n\
    \            s.rank = None\n            s.values = range(lo, hi + 1)\n       \
    \     a = [x - lo for x in data]\n        else:\n            s.values = sorted(unique)\n\
    \            s.rank = rank = {x: i for i, x in enumerate(s.values)}\n        \
    \    a = [rank[x] for x in data]\n        del unique\n        s.levels = []\n\
    \        ones = [0] * n\n        for shift in reversed(range(max(0, len(s.values)\
    \ - 1).bit_length())):\n            # r = n \u3067\u3082\u30D6\u30ED\u30C3\u30AF\
    \u3092\u53C2\u7167\u3067\u304D\u308B\u3088\u3046\u306B\u3059\u308B\u3002\n   \
    \         blocks = [0] * ((n >> 4) + 1)\n            z = 0\n            for i,\
    \ x in enumerate(a):\n                zero = 1 - ((x >> shift) & 1)\n        \
    \        blocks[i >> 4] |= zero << (i & 15)\n                # \u4E21\u5074\u306E\
    \u7A7A\u304D\u4F4D\u7F6E\u306B\u66F8\u304D\u3001\u8A72\u5F53\u3059\u308B\u5074\
    \u306E\u8981\u7D20\u6570\u3060\u3051\u3092\u5897\u3084\u3059\u3002\n         \
    \       # z <= i \u306A\u306E\u3067 a \u306E\u672A\u51E6\u7406\u90E8\u5206\u306F\
    \u4E0A\u66F8\u304D\u3057\u306A\u3044\u3002\n                a[z] = ones[i - z]\
    \ = x\n                z += zero\n            s.levels.append(_WaveletLevel(1\
    \ << shift, blocks))\n            if shift:\n                a[z:] = ones[: n\
    \ - z]\n\n    def kth_smallest(s, l, r, k):\n        \"\"\"\u5C0F\u3055\u3044\u65B9\
    \u304B\u3089 k \u756A\u76EE\u306E\u5024\u3092\u8FD4\u3059\u3002k \u306F 0 \u59CB\
    \u307E\u308A\u3002\"\"\"\n        assert 0 <= l <= r <= s.n and 0 <= k < r - l\n\
    \        x = 0\n        for level in s.levels:\n            a, b = level.rank0(l,\
    \ r)\n            if k < b - a:\n                l, r = a, b\n            else:\n\
    \                k -= b - a\n                x |= level.bit\n                l,\
    \ r = level.mid + l - a, level.mid + r - b\n        return s.values[x]\n\n   \
    \ def kth_largest(s, l, r, k):\n        \"\"\"\u5927\u304D\u3044\u65B9\u304B\u3089\
    \ k \u756A\u76EE\u306E\u5024\u3092\u8FD4\u3059\u3002k \u306F 0 \u59CB\u307E\u308A\
    \u3002\"\"\"\n        return s.kth_smallest(l, r, r - l - 1 - k)\n\n    def _lower_bound(s,\
    \ x):\n        if s.rank is None and type(x) is int:\n            return x - s.values.start\n\
    \        return bisect_left(s.values, x)\n\n    def count(s, l, r, x):\n     \
    \   \"\"\"x \u306E\u51FA\u73FE\u56DE\u6570\u3092\u8FD4\u3059\u3002\"\"\"\n   \
    \     assert 0 <= l <= r <= s.n\n        if s.rank is None:\n            i = s._lower_bound(x)\n\
    \            if not 0 <= i < len(s.values) or s.values[i] != x:\n            \
    \    return 0\n        else:\n            i = s.rank.get(x)\n            if i\
    \ is None:\n                return 0\n        for level in s.levels:\n       \
    \     a, b = level.rank0(l, r)\n            if i & level.bit:\n              \
    \  l, r = level.mid + l - a, level.mid + r - b\n            else:\n          \
    \      l, r = a, b\n        return r - l\n\n    def count_lt(s, l, r, x):\n  \
    \      \"\"\"x \u672A\u6E80\u306E\u8981\u7D20\u6570\u3092\u8FD4\u3059\u3002\"\"\
    \"\n        assert 0 <= l <= r <= s.n\n        i = s._lower_bound(x)\n       \
    \ if i <= 0:\n            return 0\n        if i >= len(s.values):\n         \
    \   return r - l\n        less = 0\n        for level in s.levels:\n         \
    \   a, b = level.rank0(l, r)\n            if i & level.bit:\n                #\
    \ 0 \u5074\u306F\u3059\u3079\u3066 x \u672A\u6E80\u30021 \u5074\u3060\u3051\u3092\
    \u6B21\u306E\u6BB5\u3067\u8ABF\u3079\u308B\u3002\n                less += b -\
    \ a\n                l, r = level.mid + l - a, level.mid + r - b\n           \
    \ else:\n                l, r = a, b\n        return less\n\n    def range_freq(s,\
    \ l, r, lower, upper):\n        \"\"\"lower \u4EE5\u4E0A upper \u672A\u6E80\u306E\
    \u8981\u7D20\u6570\u3092\u8FD4\u3059\u3002\"\"\"\n        if lower >= upper:\n\
    \            return 0\n        return s.count_lt(l, r, upper) - s.count_lt(l,\
    \ r, lower)\n\n    def prev_value(s, l, r, x):\n        \"\"\"x \u672A\u6E80\u306E\
    \u6700\u5927\u5024\u3092\u8FD4\u3059\u3002\u5B58\u5728\u3057\u306A\u3051\u308C\
    \u3070 None\u3002\"\"\"\n        k = s.count_lt(l, r, x)\n        return s.kth_smallest(l,\
    \ r, k - 1) if k else None\n\n    def next_value(s, l, r, x):\n        \"\"\"\
    x \u4EE5\u4E0A\u306E\u6700\u5C0F\u5024\u3092\u8FD4\u3059\u3002\u5B58\u5728\u3057\
    \u306A\u3051\u308C\u3070 None\u3002\"\"\"\n        k = s.count_lt(l, r, x)\n \
    \       return s.kth_smallest(l, r, k) if k < r - l else None\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/data_structure/WaveletMatrix.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/data_structure/WaveletMatrix.py
layout: document
redirect_from:
- /library/algorithm_library/python/data_structure/WaveletMatrix.py
- /library/algorithm_library/python/data_structure/WaveletMatrix.py.html
title: algorithm_library/python/data_structure/WaveletMatrix.py
---
