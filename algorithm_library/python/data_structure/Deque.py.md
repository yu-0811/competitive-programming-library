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
  code: "# \u4E21\u7AEF\u3078\u306E\u8FFD\u52A0\u306F\u511F\u5374 O(1)\u3001\u4E21\
    \u7AEF\u304B\u3089\u306E\u524A\u9664\u30FB\u6DFB\u5B57\u3067\u306E\u8AAD\u307F\
    \u66F8\u304D\u306F O(1)\u3002\n# q = Deque([1, 2, 3])  # \u6700\u5927\u8981\u7D20\
    \u6570\u304C\u5206\u304B\u308B\u5834\u5408\u306F Deque(capacity=Q) \u3067\u4E8B\
    \u524D\u78BA\u4FDD\n# q.appendleft(0); q.append(4); q[-1] = q[2]; q.popleft();\
    \ q.pop()\n# \u7BC4\u56F2\u5916\u306E\u6DFB\u5B57\u3068\u7A7A\u306E pop / popleft\
    \ \u306F IndexError\u3002\n\n\nclass Deque:\n    def __init__(s, values=(), capacity=0):\n\
    \        a = list(values)\n        s.size = len(a)\n        s.head = 0\n     \
    \   n = 1 << (max(8, capacity, s.size) - 1).bit_length()\n        s.mask = n -\
    \ 1\n        # \u6574\u6570\u3060\u3051\u3092\u5165\u308C\u308B\u5834\u5408\u306B\
    \ PyPy \u304C\u6574\u6570\u5C02\u7528\u306E\u30EA\u30B9\u30C8\u3092\u4F7F\u3048\
    \u308B\u3088\u3046\u7A7A\u304D\u306F 0 \u306B\u3059\u308B\u3002\n        a.extend([0]\
    \ * (n - s.size))\n        s.a = a\n\n    def __len__(s):\n        return s.size\n\
    \n    def __iter__(s):\n        a, head, mask = s.a, s.head, s.mask\n        for\
    \ i in range(s.size):\n            yield a[(head + i) & mask]\n\n    def _index(s,\
    \ i):\n        if i < 0:\n            i += s.size\n        if not 0 <= i < s.size:\n\
    \            raise IndexError\n        return (s.head + i) & s.mask\n\n    def\
    \ __getitem__(s, i):\n        return s.a[s._index(i)]\n\n    def __setitem__(s,\
    \ i, x):\n        s.a[s._index(i)] = x\n\n    def _grow(s):\n        # \u6E80\u676F\
    \u306E\u3068\u304D\u3060\u3051\u3001\u5148\u982D\u304B\u3089\u9806\u306B\u4E26\
    \u3079\u76F4\u3057\u3066\u5BB9\u91CF\u3092\u500D\u306B\u3059\u308B\u3002\n   \
    \     a, h = s.a, s.head\n        s.a = a[h:] + a[:h] + [0] * len(a)\n       \
    \ s.head = 0\n        s.mask = len(s.a) - 1\n\n    def append(s, x):\n       \
    \ if s.size == len(s.a):\n            s._grow()\n        s.a[(s.head + s.size)\
    \ & s.mask] = x\n        s.size += 1\n\n    def appendleft(s, x):\n        if\
    \ s.size == len(s.a):\n            s._grow()\n        s.head = (s.head - 1) &\
    \ s.mask\n        s.a[s.head] = x\n        s.size += 1\n\n    def pop(s):\n  \
    \      if not s.size:\n            raise IndexError\n        s.size -= 1\n   \
    \     i = (s.head + s.size) & s.mask\n        x = s.a[i]\n        s.a[i] = 0\n\
    \        return x\n\n    def popleft(s):\n        if not s.size:\n           \
    \ raise IndexError\n        i = s.head\n        x = s.a[i]\n        s.a[i] = 0\n\
    \        s.head = (i + 1) & s.mask\n        s.size -= 1\n        return x\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/data_structure/Deque.py
  requiredBy: []
  timestamp: '2026-12-19 00:30:08+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/data_structure/Deque.py
layout: document
redirect_from:
- /library/algorithm_library/python/data_structure/Deque.py
- /library/algorithm_library/python/data_structure/Deque.py.html
title: algorithm_library/python/data_structure/Deque.py
---
