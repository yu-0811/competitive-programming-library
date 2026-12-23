---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: py
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://github.com/tatyam-prime/SortedSet/blob/main/SortedMultiset.py
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# \u53C2\u8003: https://github.com/tatyam-prime/SortedSet/blob/main/SortedMultiset.py\n\
    from math import ceil as _sortedmultiset_ceil, sqrt as _sortedmultiset_sqrt\n\
    from bisect import bisect_left, bisect_right\nimport internal.gc as _sortedmultiset_gc\n\
    \n\ndef _sortedmultiset_insert(a: list[T], idx: int, x: T, T: type):\n    n =\
    \ a.len\n    if n == a.arr.len:\n        a._resize_if_full()\n    if idx < n:\n\
    \        str.memmove(\n            (a.arr.ptr + idx + 1).as_byte(),\n        \
    \    (a.arr.ptr + idx).as_byte(),\n            (n - idx) * _sortedmultiset_gc.sizeof(T),\n\
    \        )\n    a.arr.ptr[idx] = x\n    a.len = n + 1\n\n\ndef _sortedmultiset_pop(a:\
    \ list[T], idx: int, T: type) -> T:\n    n = a.len\n    x = a.arr.ptr[idx]\n \
    \   if idx + 1 < n:\n        str.memmove(\n            (a.arr.ptr + idx).as_byte(),\n\
    \            (a.arr.ptr + idx + 1).as_byte(),\n            (n - idx - 1) * _sortedmultiset_gc.sizeof(T),\n\
    \        )\n    a.len = n - 1\n    return x\n\nclass SortedMultiset:\n\n    def\
    \ __init__(self, a: list[int] = []):\n        \"\u30BD\u30FC\u30C8\u6E08\u307F\
    \u306A\u3089 O(N)\u3001\u305D\u308C\u4EE5\u5916\u306F O(N log N)\"\n        a\
    \ = sorted(a)\n        n = self.size = len(a)\n        k = _sortedmultiset_ceil(_sortedmultiset_sqrt(n\
    \ / 16))\n        self.a = [a[n * i // k : n * (i + 1) // k] for i in range(k)]\n\
    \n    def __iter__(s):\n        for a in s.a: yield from a\n\n    def _position(s,\
    \ x):\n        \"x \u3092\u633F\u5165\u3059\u308B\u30D0\u30B1\u30C3\u30C8\u3001\
    \u305D\u306E\u6DFB\u5B57\u3001\u30D0\u30B1\u30C3\u30C8\u5185\u306E\u633F\u5165\
    \u4F4D\u7F6E\u3092\u8FD4\u3059\u3002s \u306F\u7A7A\u3067\u306A\u3044\u3053\u3068\
    \u3002\"\n        l, r = 0, len(s.a) - 1\n        while l < r:\n            m\
    \ = (l + r) // 2\n            if x <= s.a[m][-1]:\n                r = m\n   \
    \         else:\n                l = m + 1\n        a = s.a[l]\n        return\
    \ (a, l, bisect_left(a, x))\n\n    def __contains__(s, x):\n        if s.size\
    \ == 0: return False\n        a, _, i = s._position(x)\n        return i != len(a)\
    \ and a[i] == x\n\n    def count(s, x):\n        \"x \u306E\u51FA\u73FE\u56DE\u6570\
    \u3092\u8FD4\u3059\u3002\"\n        return s.index_right(x) - s.index(x)\n\n \
    \   def add(s, x):\n        \"x \u3092 1 \u500B\u8FFD\u52A0\u3059\u308B\u3002\
    \ / O(\u221AN)\"\n        if s.size == 0:\n            s.a = [[x]]\n         \
    \   s.size = 1\n            return\n        a, b, i = s._position(x)\n       \
    \ _sortedmultiset_insert(a, i, x)\n        s.size += 1\n        if len(a) > len(s.a)\
    \ * 24:\n            mid = len(a) >> 1\n            right = a[mid:]\n        \
    \    a.len = mid\n            _sortedmultiset_insert(s.a, b + 1, right)\n\n  \
    \  def _pop(s, a, b, i):\n        ans = _sortedmultiset_pop(a, i)\n        s.size\
    \ -= 1\n        if not a:\n            _sortedmultiset_pop(s.a, b)\n        return\
    \ ans\n\n    def discard(s, x):\n        \"x \u3092 1 \u500B\u524A\u9664\u3057\
    \u3001\u524A\u9664\u3067\u304D\u305F\u3089 True \u3092\u8FD4\u3059\u3002 / O(\u221A\
    N)\"\n        if s.size == 0: return False\n        a, b, i = s._position(x)\n\
    \        if i == len(a) or a[i] != x: return False\n        s._pop(a, b, i)\n\
    \        return True\n\n    # lt\u30FBgt\u30FBindex_right \u306F\u6574\u6570\u7528\
    \u3002\u5C0F\u6570\u3067\u306F le\u30FBge\u30FBindex \u3092\u8907\u88FD\u3057\u3001\
    \u4EE5\u4E0B\u306E\u30B3\u30E1\u30F3\u30C8\u306B\u5F93\u3063\u3066\u5909\u66F4\
    \u3059\u308B\u3002\n    def lt(s, x: int) -> Optional[int]:\n        \"x \u672A\
    \u6E80\u306E\u6700\u5927\u306E\u8981\u7D20\u3092\u8FD4\u3059\u3002\u5B58\u5728\
    \u3057\u306A\u3051\u308C\u3070 None \u3092\u8FD4\u3059\u3002\"\n        if s.size\
    \ == 0 or s.a[0][0] >= x:\n            return None\n        l, r = 0, len(s.a)\
    \ - 1\n        while l < r:\n            m = (l + r + 1) >> 1\n            if\
    \ s.a[m][0] < x:\n                l = m\n            else:\n                r\
    \ = m - 1\n        a = s.a[l]\n        return a[bisect_left(a, x) - 1]\n\n   \
    \ def le(s, x: int) -> Optional[int]:\n        \"x \u4EE5\u4E0B\u306E\u6700\u5927\
    \u306E\u8981\u7D20\u3092\u8FD4\u3059\u3002\u5B58\u5728\u3057\u306A\u3051\u308C\
    \u3070 None \u3092\u8FD4\u3059\u3002\"\n        if s.size == 0 or s.a[0][0] >\
    \ x:\n            return None\n        l, r = 0, len(s.a) - 1\n        while l\
    \ < r:\n            m = (l + r + 1) >> 1\n            if s.a[m][0] <= x:\n   \
    \             l = m\n            else:\n                r = m - 1\n        a =\
    \ s.a[l]\n        return a[bisect_right(a, x) - 1]\n\n    def gt(s, x: int) ->\
    \ Optional[int]:\n        \"x \u3088\u308A\u5927\u304D\u3044\u6700\u5C0F\u306E\
    \u8981\u7D20\u3092\u8FD4\u3059\u3002\u5B58\u5728\u3057\u306A\u3051\u308C\u3070\
    \ None \u3092\u8FD4\u3059\u3002\"\n        if s.size == 0 or s.a[-1][-1] <= x:\n\
    \            return None\n        l, r = 0, len(s.a) - 1\n        while l < r:\n\
    \            m = (l + r) >> 1\n            if s.a[m][-1] > x:\n              \
    \  r = m\n            else:\n                l = m + 1\n        a = s.a[l]\n \
    \       return a[bisect_right(a, x)]\n\n    def ge(s, x: int) -> Optional[int]:\n\
    \        \"x \u4EE5\u4E0A\u306E\u6700\u5C0F\u306E\u8981\u7D20\u3092\u8FD4\u3059\
    \u3002\u5B58\u5728\u3057\u306A\u3051\u308C\u3070 None \u3092\u8FD4\u3059\u3002\
    \"\n        if s.size == 0 or s.a[-1][-1] < x:\n            return None\n    \
    \    l, r = 0, len(s.a) - 1\n        while l < r:\n            m = (l + r) >>\
    \ 1\n            if s.a[m][-1] >= x:\n                r = m\n            else:\n\
    \                l = m + 1\n        a = s.a[l]\n        return a[bisect_left(a,\
    \ x)]\n\n    def __getitem__(s, i):\n        \"i \u756A\u76EE\u306E\u8981\u7D20\
    \u3092\u8FD4\u3059\u3002\"\n        if i < 0:\n            for b in range(len(s.a)\
    \ - 1, -1, -1):\n                a = s.a[b]\n                i += len(a)\n   \
    \             if i >= 0: return a[i]\n        else:\n            for a in s.a:\n\
    \                if i < len(a): return a[i]\n                i -= len(a)\n   \
    \     raise IndexError()\n\n    def pop(s, i=-1):\n        \"i \u756A\u76EE\u306E\
    \u8981\u7D20\u3092\u524A\u9664\u3057\u3066\u8FD4\u3059\u3002\"\n        if i <\
    \ 0:\n            for b in range(len(s.a) - 1, -1, -1):\n                a = s.a[b]\n\
    \                i += len(a)\n                if i >= 0: return s._pop(a, b, i)\n\
    \        else:\n            for b, a in enumerate(s.a):\n                if i\
    \ < len(a): return s._pop(a, b, i)\n                i -= len(a)\n        raise\
    \ IndexError()\n\n    def index(s, x):\n        \"x \u672A\u6E80\u306E\u8981\u7D20\
    \u6570\u3092\u8FD4\u3059\u3002\"\n        ans = 0\n        for a in s.a:\n   \
    \         if a[-1] >= x:  # index_right \u306A\u3089 >\n                return\
    \ ans + bisect_left(a, x)  # index_right \u306A\u3089 bisect_right\n         \
    \   ans += len(a)\n        return ans\n\n    def index_right(s, x):\n        \"\
    x \u4EE5\u4E0B\u306E\u8981\u7D20\u6570\u3092\u8FD4\u3059\u3002\"\n        ans\
    \ = 0\n        for a in s.a:\n            if a[-1] > x:\n                return\
    \ ans + bisect_right(a, x)\n            ans += len(a)\n        return ans\n\n\
    \    def __len__(s):\n        return s.size\n\n    def __str__(s):\n        return\
    \ \"{\" + str(list(s))[1:-1] + \"}\"\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/SortedMultiset.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/SortedMultiset.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/SortedMultiset.py
- /library/algorithm_library/codon/data_structure/SortedMultiset.py.html
title: algorithm_library/codon/data_structure/SortedMultiset.py
---
