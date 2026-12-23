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
    \ bisect_left, bisect_right\nfrom collections import defaultdict\n\n\n# \u9759\
    \u7684\u306A\u914D\u5217 A \u306E\u533A\u9593 [l, r) \u306B\u3001\u5024 x \u304C\
    \u4F55\u56DE\u51FA\u73FE\u3059\u308B\u304B\u3092\u7B54\u3048\u308B\u95A2\u6570\
    \ count \u3092\u8FD4\u3059\n# count = range_frequency(data) \u3067\u524D\u51E6\
    \u7406\uFF08\u671F\u5F85 O(n)\uFF09\u3002\n# count(l, r, x) \u306F\u534A\u958B\
    \u533A\u9593 [l, r) \u5185\u306E x \u306E\u500B\u6570\u3092\u8FD4\u3059\u3002\n\
    def range_frequency(data):\n    pos = defaultdict(list[int])\n    for i, x in\
    \ enumerate(data):\n        pos[x].append(i)\n    empty: list[int] = []\n\n  \
    \  def count(l, r, x):\n        indices = pos.get(x, empty)\n        if not indices:\n\
    \            return 0\n        return bisect_left(indices, r) - bisect_left(indices,\
    \ l)\n\n    return count\n\n\nclass MergeSortTree:\n    \"\"\"\u69CB\u7BC9 O(n\
    \ log n)\u3001\u533A\u9593\u5185\u306E\u500B\u6570\u30AF\u30A8\u30EA O(log n)\u3002\
    \"\"\"\n    def __init__(self, data):\n        self.n = len(data)\n        self.size\
    \ = size = 1 << bit_length(max(0, self.n - 1))\n        self.tree = tree = [data[:0]\
    \ for _ in range(2 * size)]\n        self.link = links = [list[int]() for _ in\
    \ range(size)]\n\n        for i, x in enumerate(data):\n            tree[size\
    \ + i] = [x]\n        # \u5B50\u30CE\u30FC\u30C9\u306E\u30BD\u30FC\u30C8\u6E08\
    \u307F\u5217\u3092\u7DDA\u5F62\u30DE\u30FC\u30B8\u3057\u3064\u3064\u3001\u5DE6\
    \u306E\u5B50\u3078\u306E\u9077\u79FB\u8868\u3092\u540C\u6642\u306B\u4F5C\u308B\
    \u3002\n        for i in range(size - 1, 0, -1):\n            left = tree[2 *\
    \ i]\n            right = tree[2 * i + 1]\n            ln, rn = len(left), len(right)\n\
    \            tot = ln + rn\n            values = List(Array(tot), tot)\n     \
    \       prefix = List(Array[int](tot + 1), tot + 1)\n            prefix[0] = 0\n\
    \            a = b = k = 0\n            while a < ln and b < rn:\n           \
    \     if not right[b] < left[a]:\n                    values[k] = left[a]\n  \
    \                  a += 1\n                else:\n                    values[k]\
    \ = right[b]\n                    b += 1\n                k += 1\n           \
    \     prefix[k] = a\n            while a < ln:\n                values[k] = left[a]\n\
    \                a += 1\n                k += 1\n                prefix[k] = a\n\
    \            while b < rn:\n                values[k] = right[b]\n           \
    \     b += 1\n                k += 1\n                prefix[k] = a\n        \
    \    tree[i] = values\n            links[i] = prefix\n\n    def _count(s, l, r,\
    \ lo, hi, node, height):\n        links = s.link\n        width = 1 << height\n\
    \        mask = width - 1\n        # \u4E21\u7AEF\u306E\u7D2F\u7A4D\u500B\u6570\
    \u3092\u540C\u3058\u30EB\u30FC\u30D7\u3067\u6C42\u3081\u3001\u305D\u306E\u5DEE\
    \u3092\u53D6\u308B\u3002\n        res = hi - lo if r & mask == 0 else 0\n    \
    \    for pos, sign in ((l & mask, -1), (r & mask, 1)):\n            v, a, b, bit\
    \ = node, lo, hi, width\n            count = 0\n            while pos and a !=\
    \ b:\n                bit >>= 1\n                link = links[v]\n           \
    \     x, y = link[a], link[b]\n                v <<= 1\n                if pos\
    \ & bit:\n                    count += y - x\n                    a -= x\n   \
    \                 b -= y\n                    v += 1\n                    pos\
    \ -= bit\n                else:\n                    a, b = x, y\n           \
    \ res += sign * count\n        return res\n\n    # \u533A\u9593 [l, r) \u3067\u5024\
    \u304C x \u4EE5\u4E0B\u306E\u8981\u7D20\u6570\u3092\u6C42\u3081\u308B\n    def\
    \ query_leq(s, l, r, x):\n        if l >= r:\n            return 0\n        #\
    \ \u4E21\u7AEF\u306E\u8449\u3092\u542B\u3080\u6700\u5C0F\u30CE\u30FC\u30C9\u3067\
    \u3060\u3051\u4E8C\u5206\u63A2\u7D22\u3059\u308B\u3002\n        height = bit_length(l\
    \ ^ (r - 1))\n        node = (l + s.size) >> height\n        values = s.tree[node]\n\
    \        hi = bisect_right(values, x)\n        if hi == len(values):\n       \
    \     return r - l\n        return s._count(l, r, 0, hi, node, height)\n\n   \
    \ # \u533A\u9593[l, r) \u3067\u5024\u304C a \u4EE5\u4E0A b \u672A\u6E80\u306E\u8981\
    \u7D20\u6570\u3092\u6C42\u3081\u308B\n    def query_range(s, l, r, a, b):\n  \
    \      if l >= r:\n            return 0\n        height = bit_length(l ^ (r -\
    \ 1))\n        node = (l + s.size) >> height\n        values = s.tree[node]\n\
    \        lo = bisect_left(values, a)\n        hi = bisect_left(values, b)\n  \
    \      if not lo and hi == len(values):\n            return r - l\n        return\
    \ s._count(l, r, lo, hi, node, height)\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/MargeSortTree.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/MargeSortTree.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/MargeSortTree.py
- /library/algorithm_library/codon/data_structure/MargeSortTree.py.html
title: algorithm_library/codon/data_structure/MargeSortTree.py
---
