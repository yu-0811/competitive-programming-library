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
  code: "from random import randint\n\n\nclass MultisetHash:\n    def __init__(self,\
    \ a: list[T], b: list[T], T: type):\n        self.mod = (1 << 61) - 1\n      \
    \  values: dict[T, int] = {}\n        self.hashA = [0]\n        self.hashB = [0]\n\
    \        for data, prefix in ((a, self.hashA), (b, self.hashB)):\n           \
    \ for x in data:\n                if x not in values:\n                    values[x]\
    \ = randint(1, self.mod - 1)\n                prefix.append((prefix[-1] + values[x])\
    \ % self.mod)\n\n    def isEqual(s, al: int, ar: int, bl: int, br: int) -> bool:\n\
    \        diff = s.hashA[ar] - s.hashA[al] - s.hashB[br] + s.hashB[bl]\n      \
    \  return diff % s.mod == 0\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/hash/MultisetHash.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/hash/MultisetHash.py
layout: document
redirect_from:
- /library/algorithm_library/codon/hash/MultisetHash.py
- /library/algorithm_library/codon/hash/MultisetHash.py.html
title: algorithm_library/codon/hash/MultisetHash.py
---
