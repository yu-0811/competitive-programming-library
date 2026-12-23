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
    - https://github.com/tatyam-prime/SortedSet/blob/main/SortedSet.py
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# \u53C2\u8003: https://github.com/tatyam-prime/SortedSet/blob/main/SortedSet.py\n\
    from math import ceil as _sortedset_ceil, sqrt as _sortedset_sqrt\nfrom bisect\
    \ import bisect_left, bisect_right\nimport internal.gc as _sortedset_gc\n\n\n\
    def _sortedset_insert(a: list[T], idx: int, x: T, T: type):\n    n = a.len\n \
    \   if n == a.arr.len:\n        a._resize_if_full()\n    if idx < n:\n       \
    \ str.memmove(\n            (a.arr.ptr + idx + 1).as_byte(),\n            (a.arr.ptr\
    \ + idx).as_byte(),\n            (n - idx) * _sortedset_gc.sizeof(T),\n      \
    \  )\n    a.arr.ptr[idx] = x\n    a.len = n + 1\n\n\ndef _sortedset_pop(a: list[T],\
    \ idx: int, T: type) -> T:\n    n = a.len\n    x = a.arr.ptr[idx]\n    if idx\
    \ + 1 < n:\n        str.memmove(\n            (a.arr.ptr + idx).as_byte(),\n \
    \           (a.arr.ptr + idx + 1).as_byte(),\n            (n - idx - 1) * _sortedset_gc.sizeof(T),\n\
    \        )\n    a.len = n - 1\n    return x\n\n\nclass SortedSet:\n\n    def __init__(self,\
    \ a: list[int] = []):\n        \"\u30BD\u30FC\u30C8\u3057\u3066\u91CD\u8907\u3092\
    \u9664\u304F\u3002 / O(N log N)\"\n        a = sorted(a)\n        size = 0\n \
    \       for x in a:\n            if not size or x != a[size - 1]:\n          \
    \      a[size] = x\n                size += 1\n        a.len = size\n        n\
    \ = self.size = len(a)\n        k = _sortedset_ceil(_sortedset_sqrt(n))\n    \
    \    self.a = [a[n * i // k : n * (i + 1) // k] for i in range(k)]\n\n       \
    \ # \u30D0\u30B1\u30C3\u30C8\u3092\u63A2\u3059\u3068\u304D\u306F\u6700\u5927\u5024\
    \u3092\u307E\u3068\u3081\u305F\u914D\u5217\u3060\u3051\u3092\u4E8C\u5206\u63A2\
    \u7D22\u3059\u308B\u3002\n        self.maxima = [bucket[-1] for bucket in self.a]\n\
    \        # \u9806\u4F4D\u304C\u5FC5\u8981\u306B\u306A\u3063\u305F\u6642\u3060\u3051\
    \u30D0\u30B1\u30C3\u30C8\u9577\u306E Fenwick Tree \u3092\u4F5C\u308B\u3002\n \
    \       self.bit: list[int] = []\n\n    def _sizes(s):\n        if not s.bit:\n\
    \            tree = s.bit = [len(a) for a in s.a]\n            for i in range(len(tree)):\n\
    \                j = i | (i + 1)\n                if j < len(tree):\n        \
    \            tree[j] += tree[i]\n        return s.bit\n\n    def _update_size(s,\
    \ b, delta):\n        while b < len(s.bit):\n            s.bit[b] += delta\n \
    \           b |= b + 1\n\n    def __iter__(s):\n        for a in s.a: yield from\
    \ a\n\n    def _position(s, x, right=False):\n        \"\u633F\u5165\u5148\u306E\
    \u30D0\u30B1\u30C3\u30C8\u3001\u30D0\u30B1\u30C3\u30C8\u756A\u53F7\u3001\u633F\
    \u5165\u4F4D\u7F6E\u3092\u8FD4\u3059\u3002right=True \u306A\u3089\u540C\u5024\u306E\
    \u672B\u5C3E\u3002\"\n        b = bisect_right(s.maxima, x) if right else bisect_left(s.maxima,\
    \ x)\n        if b == len(s.a):\n            b -= 1\n            return s.a[b],\
    \ b, len(s.a[b])\n        a = s.a[b]\n        return a, b, bisect_right(a, x)\
    \ if right else bisect_left(a, x)\n\n    def __contains__(s, x):\n        if s.size\
    \ == 0: return False\n        a, _, i = s._position(x)\n        return i != len(a)\
    \ and a[i] == x\n\n    def add(s, x):\n        \"x \u3092\u8FFD\u52A0\u3057\u3001\
    \u8FFD\u52A0\u3067\u304D\u305F\u3089 True \u3092\u8FD4\u3059\u3002 / O(\u221A\
    N)\"\n        if s.size == 0:\n            s.a = [[x]]\n            s.maxima =\
    \ [x]\n            s.size = 1\n            return True\n        a, b, i = s._position(x)\n\
    \        if i != len(a) and a[i] == x: return False\n        _sortedset_insert(a,\
    \ i, x)\n        s.size += 1\n        if len(a) > 2 * len(s.a):\n            mid\
    \ = len(a) >> 1\n            right = a[mid:]\n            a.len = mid\n      \
    \      _sortedset_insert(s.a, b + 1, right)\n            s.maxima[b] = a[-1]\n\
    \            _sortedset_insert(s.maxima, b + 1, right[-1])\n            s.bit.clear()\n\
    \        else:\n            if i == len(a) - 1:\n                s.maxima[b] =\
    \ x\n            s._update_size(b, 1)\n        return True\n\n    def _pop(s,\
    \ a, b, i):\n        ans = _sortedset_pop(a, i)\n        s.size -= 1\n       \
    \ if not a:\n            _sortedset_pop(s.a, b)\n            _sortedset_pop(s.maxima,\
    \ b)\n            s.bit.clear()\n        else:\n            if i == len(a):\n\
    \                s.maxima[b] = a[-1]\n            s._update_size(b, -1)\n    \
    \    return ans\n\n    def discard(s, x):\n        \"x \u3092\u524A\u9664\u3057\
    \u3001\u524A\u9664\u3067\u304D\u305F\u3089 True \u3092\u8FD4\u3059\u3002 / O(\u221A\
    N)\"\n        if s.size == 0: return False\n        a, b, i = s._position(x)\n\
    \        if i == len(a) or a[i] != x: return False\n        s._pop(a, b, i)\n\
    \        return True\n\n    def lt(s, x: int) -> Optional[int]:\n        \"x \u672A\
    \u6E80\u306E\u6700\u5927\u306E\u8981\u7D20\u3092\u8FD4\u3059\u3002\u5B58\u5728\
    \u3057\u306A\u3051\u308C\u3070 None \u3092\u8FD4\u3059\u3002\"\n        if not\
    \ s.size or s.a[0][0] >= x:\n            return None\n        a, b, i = s._position(x)\n\
    \        return a[i - 1] if i else s.a[b - 1][-1]\n\n    def le(s, x: int) ->\
    \ Optional[int]:\n        \"x \u4EE5\u4E0B\u306E\u6700\u5927\u306E\u8981\u7D20\
    \u3092\u8FD4\u3059\u3002\u5B58\u5728\u3057\u306A\u3051\u308C\u3070 None \u3092\
    \u8FD4\u3059\u3002\"\n        if not s.size or s.a[0][0] > x:\n            return\
    \ None\n        a, b, i = s._position(x, True)\n        return a[i - 1] if i else\
    \ s.a[b - 1][-1]\n\n    def gt(s, x: int) -> Optional[int]:\n        \"x \u3088\
    \u308A\u5927\u304D\u3044\u6700\u5C0F\u306E\u8981\u7D20\u3092\u8FD4\u3059\u3002\
    \u5B58\u5728\u3057\u306A\u3051\u308C\u3070 None \u3092\u8FD4\u3059\u3002\"\n \
    \       if not s.size or s.a[-1][-1] <= x:\n            return None\n        a,\
    \ _, i = s._position(x, True)\n        return a[i]\n\n    def ge(s, x: int) ->\
    \ Optional[int]:\n        \"x \u4EE5\u4E0A\u306E\u6700\u5C0F\u306E\u8981\u7D20\
    \u3092\u8FD4\u3059\u3002\u5B58\u5728\u3057\u306A\u3051\u308C\u3070 None \u3092\
    \u8FD4\u3059\u3002\"\n        if not s.size or s.a[-1][-1] < x:\n            return\
    \ None\n        a, _, i = s._position(x)\n        return a[i]\n\n    def _locate(s,\
    \ i):\n        if i < 0:\n            i += s.size\n        if not 0 <= i < s.size:\n\
    \            raise IndexError()\n        if i < len(s.a[0]):\n            return\
    \ 0, i\n        if i >= s.size - len(s.a[-1]):\n            return len(s.a) -\
    \ 1, i - s.size + len(s.a[-1])\n        # \u5148\u982D\u304B\u3089\u4F55\u30D0\
    \u30B1\u30C3\u30C8\u98DB\u3070\u305B\u308B\u304B\u3092\u4E0A\u4F4D\u30D3\u30C3\
    \u30C8\u304B\u3089\u6C7A\u3081\u308B\u3002\n        tree = s._sizes()\n      \
    \  b = 0\n        step = 1 << (63 - len(tree).__ctlz__())\n        while step:\n\
    \            j = b + step\n            if j <= len(tree) and tree[j - 1] <= i:\n\
    \                i -= tree[j - 1]\n                b = j\n            step >>=\
    \ 1\n        return b, i\n\n    def __getitem__(s, i):\n        \"i \u756A\u76EE\
    \u306E\u8981\u7D20\u3092\u8FD4\u3059\u3002\"\n        b, j = s._locate(i)\n  \
    \      return s.a[b][j]\n\n    def pop(s, i=-1):\n        \"i \u756A\u76EE\u306E\
    \u8981\u7D20\u3092\u524A\u9664\u3057\u3066\u8FD4\u3059\u3002\"\n        b, j =\
    \ s._locate(i)\n        return s._pop(s.a[b], b, j)\n\n    def _index(s, x, right):\n\
    \        if not s.size:\n            return 0\n        _, b, ans = s._position(x,\
    \ right)\n        tree = s._sizes()\n        while b:\n            ans += tree[b\
    \ - 1]\n            b &= b - 1\n        return ans\n\n    def index(s, x):\n \
    \       \"x \u672A\u6E80\u306E\u8981\u7D20\u6570\u3092\u8FD4\u3059\u3002\"\n \
    \       return s._index(x, False)\n\n    def index_right(s, x):\n        \"x \u4EE5\
    \u4E0B\u306E\u8981\u7D20\u6570\u3092\u8FD4\u3059\u3002\"\n        return s._index(x,\
    \ True)\n\n    def __len__(s):\n        return s.size\n\n    def __str__(s):\n\
    \        return \"{\" + str(list(s))[1:-1] + \"}\"\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/SortedSet.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/SortedSet.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/SortedSet.py
- /library/algorithm_library/codon/data_structure/SortedSet.py.html
title: algorithm_library/codon/data_structure/SortedSet.py
---
