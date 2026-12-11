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
  code: "from heapq import heapify, heappop, heappush\n\n\nclass PackedTupleHeap:\n\
    \    # \u5024\u306F list[int]\u3002bits \u306F\u7B2C2\u6210\u5206\u4EE5\u964D\u306E\
    \u30D3\u30C3\u30C8\u5E45\u3002\n    # \u5F8C\u7D9A\u6210\u5206\u306F\u975E\u8CA0\
    \u3067\u5404\u30D3\u30C3\u30C8\u5E45\u5185\u306B\u53CE\u3081\u3001\u7DCF\u30D3\
    \u30C3\u30C8\u5E45\u306F 64 \u4EE5\u4E0B\u306B\u3059\u308B\u3002\n    def __init__(self,\
    \ bits: list[int], values: list[list[int]] = []):\n        self.bits = bits\n\
    \        self.q = [self._pack(x) for x in values]\n        heapify(self.q)\n\n\
    \    def __len__(s):\n        return len(s.q)\n\n    def __bool__(s):\n      \
    \  return bool(s.q)\n\n    def _pack(s, x: list[int]) -> Int[128]:\n        v\
    \ = Int[128](x[0])\n        for a, b in zip(x[1:], s.bits):\n            v = (v\
    \ << Int[128](b)) | Int[128](a)\n        return v\n\n    def _unpack(s, v: Int[128])\
    \ -> list[int]:\n        x = []\n        for b in reversed(s.bits):\n        \
    \    bits = Int[128](b)\n            x.append(int(v & ((Int[128](1) << bits) -\
    \ Int[128](1))))\n            v >>= bits\n        x.append(int(v))\n        x.reverse()\n\
    \        return x\n\n    def top(s):\n        return s._unpack(s.q[0])\n\n   \
    \ def push(s, x):\n        heappush(s.q, s._pack(x))\n\n    def pop(s):\n    \
    \    return s._unpack(heappop(s.q))\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/PackedTupleHeap.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/PackedTupleHeap.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/PackedTupleHeap.py
- /library/algorithm_library/codon/data_structure/PackedTupleHeap.py.html
title: algorithm_library/codon/data_structure/PackedTupleHeap.py
---
