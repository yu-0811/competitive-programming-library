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
  code: "_ROLLING_HASH_MOD = (1 << 61) - 1\n\n\ndef _rolling_hash_mul_add(a: int,\
    \ b: int, c: int) -> int:\n    product = UInt[128](a) * UInt[128](b) + UInt[128](c)\n\
    \    # 2^61 \u2261 1 (mod 2^61 - 1)\n    folded = int((product >> UInt[128](61))\
    \ + (product & UInt[128](_ROLLING_HASH_MOD)))\n    return folded - _ROLLING_HASH_MOD\
    \ if folded >= _ROLLING_HASH_MOD else folded\n\n\nclass RollingHash:\n    # \u6CD5\
    \u306F 2^61 - 1\u3002\u6BD4\u8F03\u3059\u308B\u6587\u5B57\u5217\u306B\u306F\u540C\
    \u3058\u5E95 2 <= base < 2^61 - 1 \u3092\u4F7F\u3046\u3002\n    def __init__(self,\
    \ s: str, base: int = 1237):\n        self.base = base\n        self.hashes =\
    \ [0]\n        self.powers = [1]\n        self.reset(s)\n\n    # \u540C\u3058\u5E95\
    \u306E\u6B21\u306E\u6587\u5B57\u5217\u306B\u5207\u308A\u66FF\u3048\u308B\u3002\
    \u8A08\u7B97\u6E08\u307F\u306E\u5E95\u306E\u7D2F\u4E57\u3092\u518D\u5229\u7528\
    \u3059\u308B\u3002\n    def reset(self, s: str):\n        n = len(s)\n       \
    \ hashes = self.hashes = [0] * (n + 1)\n        powers, base = self.powers, self.base\n\
    \        while len(powers) <= n:\n            powers.append(_rolling_hash_mul_add(powers[-1],\
    \ base, 0))\n        for i, c in enumerate(s):\n            hashes[i + 1] = _rolling_hash_mul_add(hashes[i],\
    \ base, ord(c) + 1)\n\n    def get_hash(self, l: int, r: int) -> int:  # [l, r)\n\
    \        value = self.hashes[r] - _rolling_hash_mul_add(self.hashes[l], self.powers[r\
    \ - l], 0)\n        return value + _ROLLING_HASH_MOD if value < 0 else value\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/string/RollingHash.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/string/RollingHash.py
layout: document
redirect_from:
- /library/algorithm_library/codon/string/RollingHash.py
- /library/algorithm_library/codon/string/RollingHash.py.html
title: algorithm_library/codon/string/RollingHash.py
---
