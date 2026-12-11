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
  code: "# extGCD.py \u306E modinv \u3092\u4F7F\u3046\u3002\ndef modDiv(P: int, Q:\
    \ int, mod: int) -> int:\n    x = int(Int[128](P) * Int[128](modinv(Q, mod)) %\
    \ Int[128](mod))\n    return x + mod if x < 0 else x\n\n\ndef max_leq_congruent(R:\
    \ int, r: int, m: int) -> int:\n    d = int((Int[128](R) - Int[128](r)) % Int[128](m))\n\
    \    return R - (d + m if d < 0 else d)\n\n\ndef min_geq_congruent(L: int, r:\
    \ int, m: int) -> int:\n    d = int((Int[128](r) - Int[128](L)) % Int[128](m))\n\
    \    return L + (d + m if d < 0 else d)\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/math/modDiv.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/math/modDiv.py
layout: document
redirect_from:
- /library/algorithm_library/codon/math/modDiv.py
- /library/algorithm_library/codon/math/modDiv.py.html
title: algorithm_library/codon/math/modDiv.py
---
