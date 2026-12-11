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
  code: "class LinearImos:\n    def __init__(self, n: int, mod: Optional[int] = None):\n\
    \        self.n = n\n        self.mod = mod\n        self.delta = [0] * (n + 2)\n\
    \n    # \u534A\u958B\u533A\u9593 [l, r) \u306E\u5404 i \u306B a*i + b \u3092\u52A0\
    \u7B97\n    def add_linear(self, l, r, a, b):\n        self.add_arithmetic(l,\
    \ r, a * l + b, a)\n\n    # \u534A\u958B\u533A\u9593 [l, r) \u306B\u521D\u9805\
    \ start\u3001\u516C\u5DEE diff \u306E\u7B49\u5DEE\u6570\u5217\u3092\u52A0\u7B97\
    \n    def add_arithmetic(self, l, r, start, diff):\n        if l >= r:\n     \
    \       return\n        delta = self.delta\n        stop = start + (r - l) * diff\n\
    \        delta[l] += start\n        delta[l + 1] += diff - start\n        delta[r]\
    \ -= stop\n        delta[r + 1] += stop - diff\n\n    def build(self):\n     \
    \   res = [0] * self.n\n        delta = self.delta\n        slope = value = 0\n\
    \        for i in range(self.n):\n            slope += delta[i]\n            value\
    \ += slope\n            res[i] = value\n        modulus = self.mod\n        if\
    \ modulus is not None:\n            mod = unwrap(modulus)\n            for i in\
    \ range(self.n):\n                r = res[i] % mod\n                res[i] = r\
    \ + mod if r < 0 else r\n        return res\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/LinearImos.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/LinearImos.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/LinearImos.py
- /library/algorithm_library/codon/data_structure/LinearImos.py.html
title: algorithm_library/codon/data_structure/LinearImos.py
---
