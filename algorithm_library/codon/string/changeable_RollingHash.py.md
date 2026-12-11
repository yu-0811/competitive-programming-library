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
  code: "# RollingHash.py \u3068 Segtree.py \u3092\u4F75\u7528\u3059\u308B\u3002\u6CD5\
    \u306F 2^61 - 1\u3002\ndef _rolling_hash_add(a: int, b: int) -> int:\n    result\
    \ = a + b\n    return result - _ROLLING_HASH_MOD if result >= _ROLLING_HASH_MOD\
    \ else result\n\n\nclass changeable_RollingHash:\n    def __init__(self, text:\
    \ str, base: int = 1237):\n        self.n = n = len(text)\n        self.powers\
    \ = powers = [1] * (n + 1)\n        self.inverse_powers = inverse_powers = [1]\
    \ * (n + 1)\n        exp, factor, inverse = _ROLLING_HASH_MOD - 2, base, 1\n \
    \       while exp:\n            if exp & 1:\n                inverse = _rolling_hash_mul_add(inverse,\
    \ factor, 0)\n            factor = _rolling_hash_mul_add(factor, factor, 0)\n\
    \            exp >>= 1\n        for i in range(n):\n            powers[i + 1]\
    \ = _rolling_hash_mul_add(powers[i], base, 0)\n            inverse_powers[i +\
    \ 1] = _rolling_hash_mul_add(inverse_powers[i], inverse, 0)\n        values =\
    \ [_rolling_hash_mul_add(ord(c) + 1, powers[n - i - 1], 0) for i, c in enumerate(text)]\n\
    \        self.seg = segtree(values, _rolling_hash_add, 0)\n\n    def change(s,\
    \ x: int, c: str):\n        value = _rolling_hash_mul_add(ord(c) + 1, s.powers[s.n\
    \ - x - 1], 0)\n        s.seg.set(x, value)\n\n    def get_hash(s, l: int, r:\
    \ int) -> int:\n        return _rolling_hash_mul_add(s.seg.prod(l, r), s.inverse_powers[s.n\
    \ - r], 0)\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/string/changeable_RollingHash.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/string/changeable_RollingHash.py
layout: document
redirect_from:
- /library/algorithm_library/codon/string/changeable_RollingHash.py
- /library/algorithm_library/codon/string/changeable_RollingHash.py.html
title: algorithm_library/codon/string/changeable_RollingHash.py
---
