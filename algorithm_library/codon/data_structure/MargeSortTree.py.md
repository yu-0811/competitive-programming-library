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
    \ bisect_left, bisect_right\n\n\n# \u9759\u7684\u306A\u914D\u5217 A \u306E\u533A\
    \u9593 [l, r) \u306B\u3001\u5024 x \u304C\u4F55\u56DE\u51FA\u73FE\u3059\u308B\u304B\
    \u3092\u7B54\u3048\u308B\u95A2\u6570 count \u3092\u8FD4\u3059\n# count = range_frequency(data)\
    \ \u3067\u524D\u51E6\u7406\uFF08\u671F\u5F85 O(n)\uFF09\u3002\n# count(l, r, x)\
    \ \u306F\u534A\u958B\u533A\u9593 [l, r) \u5185\u306E x \u306E\u500B\u6570\u3092\
    \u8FD4\u3059\u3002\ndef range_frequency(data):\n    # \u51FA\u73FE\u4F4D\u7F6E\
    \u3092\u5024\u3054\u3068\u306B\u307E\u3068\u3081\u3066\u4E00\u3064\u306E\u914D\
    \u5217\u306B\u683C\u7D0D\u3059\u308B\u3002\n    ids = {}\n    groups = [ids.setdefault(x,\
    \ len(ids)) for x in data]\n    start = [0] * (len(ids) + 1)\n    for g in groups:\n\
    \        start[g] += 1\n    for g in range(len(ids)):\n        start[g + 1] +=\
    \ start[g]\n    pos = [0] * len(groups)\n    for i in range(len(groups) - 1, -1,\
    \ -1):\n        g = groups[i]\n        start[g] -= 1\n        pos[start[g]] =\
    \ i\n\n    def count(l, r, x):\n        g = ids.get(x, -1)\n        if g < 0 or\
    \ l >= r:\n            return 0\n        lo, hi = start[g], start[g + 1]\n   \
    \     a = bisect_left(pos, l, lo, hi)\n        return bisect_left(pos, r, a, hi)\
    \ - a\n\n    return count\n\n\n@tuple\nclass _MergeLevel:\n    width: int\n  \
    \  blocks: list[tuple[u64, int]]\n\n    def rank(s, i):\n        bits, base =\
    \ s.blocks[i >> 6]\n        return base + (bits & ((u64(1) << u64(i & 63)) - u64(1))).popcnt()\n\
    \n\nclass MergeSortTree:\n    \"\"\"\u69CB\u7BC9 O(n log n)\u3001\u533A\u9593\u5185\
    \u306E\u500B\u6570\u30AF\u30A8\u30EA O(log n)\u3002\"\"\"\n    def __init__(self,\
    \ data):\n        self.n = n = len(data)\n        self.size = 1 << bit_length(max(0,\
    \ n - 1))\n        self.levels: list[_MergeLevel] = []\n        src, dst = data[:],\
    \ data[:]\n        width = 1\n        while width < self.size:\n            #\
    \ \u5404\u6BB5\u3067\u5168\u30CE\u30FC\u30C9\u3092\u9023\u7D9A\u3057\u3066\u30DE\
    \u30FC\u30B8\u3059\u308B\u3002\u5DE6\u306E\u5B50\u304B\u3089\u53D6\u3063\u305F\
    \u7B87\u6240\u3060\u3051\n            # \u30D3\u30C3\u30C8\u3092\u7ACB\u3066\u308C\
    \u3070\u3001\u30BD\u30FC\u30C8\u6E08\u307F\u306E\u5217\u3092\u6B8B\u3059\u306E\
    \u306F\u6839\u3060\u3051\u3067\u3088\u3044\u3002\n            bits = [u64(0)]\
    \ * ((n >> 6) + 1)\n            for base in range(0, n, width * 2):\n        \
    \        mid = min(base + width, n)\n                end = min(base + 2 * width,\
    \ n)\n                a, b = base, mid\n                for i in range(base, end):\n\
    \                    if b == end or (a < mid and not src[b] < src[a]):\n     \
    \                   dst[i] = src[a]\n                        bits[i >> 6] |= u64(1)\
    \ << u64(i & 63)\n                        a += 1\n                    else:\n\
    \                        dst[i] = src[b]\n                        b += 1\n   \
    \         blocks = List[tuple[u64, int]](len(bits))\n            total = 0\n \
    \           for word in bits:\n                blocks.append((word, total))\n\
    \                total += word.popcnt()\n            self.levels.append(_MergeLevel(width,\
    \ blocks))\n            src, dst = dst, src\n            width <<= 1\n       \
    \ self.levels.reverse()\n        self.values = src\n\n    def _prefix(s, pos,\
    \ lo, hi):\n        # \u6839\u306E [lo, hi) \u306E\u3046\u3061\u3001\u5143\u306E\
    \u6DFB\u5B57\u304C pos \u672A\u6E80\u306E\u8981\u7D20\u3092\u6570\u3048\u308B\u3002\
    \n        if pos >= s.n:\n            return hi - lo\n        if hi - lo == s.n:\n\
    \            return pos\n        base = count = 0\n        for level in s.levels:\n\
    \            if pos == base or lo == hi:\n                break\n            #\
    \ base \u3088\u308A\u524D\u306E\u30CE\u30FC\u30C9\u306F\u3059\u3079\u3066\u5B8C\
    \u5168\u3067\u3001\u534A\u6570\u304C\u5DE6\u306E\u5B50\u306B\u5C5E\u3059\u308B\
    \u3002\n            a = level.rank(base + lo) - (base >> 1)\n            b = level.rank(base\
    \ + hi) - (base >> 1)\n            if pos & level.width:\n                count\
    \ += b - a\n                lo -= a\n                hi -= b\n               \
    \ base += level.width\n            else:\n                lo, hi = a, b\n    \
    \    return count\n\n    # \u533A\u9593 [l, r) \u3067\u5024\u304C x \u4EE5\u4E0B\
    \u306E\u8981\u7D20\u6570\u3092\u6C42\u3081\u308B\n    def query_leq(s, l, r, x):\n\
    \        if l >= r:\n            return 0\n        hi = bisect_right(s.values,\
    \ x)\n        return s._prefix(r, 0, hi) - s._prefix(l, 0, hi)\n\n    # \u533A\
    \u9593 [l, r) \u3067\u5024\u304C a \u4EE5\u4E0A b \u672A\u6E80\u306E\u8981\u7D20\
    \u6570\u3092\u6C42\u3081\u308B\n    def query_range(s, l, r, a, b):\n        if\
    \ l >= r:\n            return 0\n        lo = bisect_left(s.values, a)\n     \
    \   if lo == s.n or not s.values[lo] < b:\n            return 0\n        hi =\
    \ bisect_left(s.values, b, lo + 1)\n        return s._prefix(r, lo, hi) - s._prefix(l,\
    \ lo, hi)\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/MargeSortTree.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/MargeSortTree.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/MargeSortTree.py
- /library/algorithm_library/codon/data_structure/MargeSortTree.py.html
title: algorithm_library/codon/data_structure/MargeSortTree.py
---
