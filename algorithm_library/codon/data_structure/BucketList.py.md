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
  code: "# \u4EFB\u610F\u306E\u5834\u6240\u306B\u633F\u5165\u3057\u305F\u308A\u524A\
    \u9664\u3068\u304B\u304C\u3067\u304D\u308B\nfrom math import ceil as _bucketlist_ceil,\
    \ sqrt as _bucketlist_sqrt\nimport internal.gc as _bucketlist_gc\n\n\ndef _bucketlist_insert(a:\
    \ list[T], idx: int, x: T, T: type):\n    n = a.len\n    if n == a.arr.len:\n\
    \        a._resize_if_full()\n    if idx < n:\n        str.memmove(\n        \
    \    (a.arr.ptr + idx + 1).as_byte(),\n            (a.arr.ptr + idx).as_byte(),\n\
    \            (n - idx) * _bucketlist_gc.sizeof(T),\n        )\n    a.arr.ptr[idx]\
    \ = x\n    a.len = n + 1\n\n\ndef _bucketlist_pop(a: list[T], idx: int, T: type)\
    \ -> T:\n    n = a.len\n    x = a.arr.ptr[idx]\n    if idx + 1 < n:\n        str.memmove(\n\
    \            (a.arr.ptr + idx).as_byte(),\n            (a.arr.ptr + idx + 1).as_byte(),\n\
    \            (n - idx - 1) * _bucketlist_gc.sizeof(T),\n        )\n    a.len =\
    \ n - 1\n    return x\n\n\nclass BucketList:\n\n    def __init__(self, values:\
    \ Optional[list[int]] = None):\n        a = list[int]() if values is None else\
    \ list(unwrap(values))\n        n = self.size = len(a)\n        k = _bucketlist_ceil(_bucketlist_sqrt(n\
    \ / 16))\n        self.a = [\n            a[n * i // k : n * (i + 1) // k]\n \
    \           for i in range(k)\n        ]\n\n    def __iter__(s):\n        for\
    \ a in s.a:\n            yield from a\n\n    def __contains__(s, x):\n       \
    \ \"x \u304C\u542B\u307E\u308C\u3066\u3044\u308C\u3070 True \u3092\u8FD4\u3059\
    \u3002 / O(N)\"\n        for y in s:\n            if x == y:\n               \
    \ return True\n        return False\n\n    # i \u756A\u76EE\u306E\u8981\u7D20\u3092\
    \u542B\u3080\u30D0\u30B1\u30C3\u30C8\u3001\u30D0\u30B1\u30C3\u30C8\u756A\u53F7\
    \u3001\u305D\u306E\u4E2D\u3067\u306E\u6DFB\u5B57\n    def _locate(s, i):\n   \
    \     if i < 0:\n            for b in range(len(s.a) - 1, -1, -1):\n         \
    \       a = s.a[b]\n                i += len(a)\n                if i >= 0:\n\
    \                    return a, b, i\n        else:\n            for b, a in enumerate(s.a):\n\
    \                if i < len(a):\n                    return a, b, i\n        \
    \        i -= len(a)\n        raise IndexError()\n\n    def insert(s, i, x):\n\
    \        \"i \u756A\u76EE\u306E\u4F4D\u7F6E\u306B x \u3092\u633F\u5165\u3059\u308B\
    \u3002 / O(\u221AN)\"\n        if i == s.size or (not s.size and i == -1):\n \
    \           if not s.a:\n                s.a.append(list[int]())\n           \
    \ b = len(s.a) - 1\n            a = s.a[b]\n            i = len(a)\n        else:\n\
    \            a, b, i = s._locate(i)\n        _bucketlist_insert(a, i, x)\n   \
    \     s.size += 1\n        if len(a) > len(s.a) * 24:\n            mid = len(a)\
    \ >> 1\n            right = a[mid:]\n            a.len = mid\n            _bucketlist_insert(s.a,\
    \ b + 1, right)\n\n    def append(s, x):\n        \"\u672B\u5C3E\u306B x \u3092\
    \u8FFD\u52A0\u3059\u308B\u3002 / \u511F\u5374 O(1)\"\n        s.insert(s.size,\
    \ x)\n\n    def extend(s, a):\n        for x in a:\n            s.append(x)\n\n\
    \    def __getitem__(s, i):\n        a, _, i = s._locate(i)\n        return a[i]\n\
    \n    def pop(s, i=-1):\n        \"i \u756A\u76EE\u306E\u8981\u7D20\u3092\u524A\
    \u9664\u3057\u3066\u8FD4\u3059\u3002 / O(\u221AN) / i < 0 \u306A\u3089 O(-i)\"\
    \n        a, b, i = s._locate(i)\n        ans = _bucketlist_pop(a, i)\n      \
    \  s.size -= 1\n        if not a:\n            _bucketlist_pop(s.a, b)\n     \
    \   return ans\n\n    def count(s, x):\n        \"x \u306E\u51FA\u73FE\u56DE\u6570\
    \u3092\u8FD4\u3059\u3002 / O(N)\"\n        return sum(1 for y in s if x == y)\n\
    \n    def index(s, x):\n        \"\u6700\u521D\u306B\u73FE\u308C\u308B x \u306E\
    \u6DFB\u5B57\u3092\u8FD4\u3059\u3002\u898B\u3064\u304B\u3089\u306A\u3051\u308C\
    \u3070 ValueError \u3092\u9001\u51FA\u3059\u308B\u3002 / O(N)\"\n        for i,\
    \ y in enumerate(s):\n            if x == y:\n                return i\n     \
    \   raise ValueError()\n\n    def remove(s, x):\n        \"\u6700\u521D\u306B\u73FE\
    \u308C\u308B x \u3092\u524A\u9664\u3059\u308B\u3002\u898B\u3064\u304B\u3089\u306A\
    \u3051\u308C\u3070 ValueError \u3092\u9001\u51FA\u3059\u308B\u3002 / O(N)\"\n\
    \        s.pop(s.index(x))\n\n    def clear(s):\n        s.a = []\n        s.size\
    \ = 0\n\n    def reverse(s):\n        s.a.reverse()\n        for a in s.a:\n \
    \           a.reverse()\n\n    def copy(s):\n        return BucketList(list(s))\n\
    \n    def __len__(s):\n        return s.size\n\n    def __str__(s):\n        return\
    \ str(list(s))\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/BucketList.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/BucketList.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/BucketList.py
- /library/algorithm_library/codon/data_structure/BucketList.py.html
title: algorithm_library/codon/data_structure/BucketList.py
---
