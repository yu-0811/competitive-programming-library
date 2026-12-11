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
  code: "# ax + by = gcd(a, b) \u3092\u6E80\u305F\u3059 gcd(a, b), x, y\u3002\ndef\
    \ extGCD(a: int, b: int) -> tuple[int, int, int]:\n    if b == 0:\n        return\
    \ abs(a), -1 if a < 0 else 1, 0\n    g, s, t = extGCD(b, a % b)\n    return g,\
    \ t, s - a // b * t\n\n\ndef modinv(a: int, m: int) -> int:\n    g, x, _ = extGCD(a,\
    \ m)\n    assert g == 1\n    x %= m\n    return x + m if x < 0 else x\n\n\ndef\
    \ modlin(a: int, b: int, m: int) -> Optional[int]:\n    g, x, _ = extGCD(a, m)\n\
    \    if b % g:\n        return None\n    modulus = m // g\n    residue = int(Int[128](x)\
    \ * Int[128](b // g) % Int[128](modulus))\n    return residue + modulus if residue\
    \ < 0 else residue\n\n\n# m \u304C 64 \u30D3\u30C3\u30C8\u7B26\u53F7\u4ED8\u304D\
    \u6574\u6570\u306B\u53CE\u307E\u308B\u5834\u5408\u306E\u4E2D\u56FD\u5270\u4F59\
    \u5B9A\u7406\u3002\n# \u89E3\u306F (r, m)\u3001\u5B58\u5728\u3057\u306A\u3051\u308C\
    \u3070 None\u3002\ndef chineseRem(B: list[int], M: list[int]) -> Optional[tuple[int,\
    \ int]]:\n    r, m = 0, 1\n    for b, modulus in zip(B, M):\n        g, x, _ =\
    \ extGCD(m, modulus)\n        diff = Int[128](b) - Int[128](r)\n        if diff\
    \ % Int[128](g):\n            return None\n        q = modulus // g\n        k\
    \ = int(diff // Int[128](g) * Int[128](x) % Int[128](q))\n        r += m * (k\
    \ + q if k < 0 else k)\n        m *= q\n    return r, m\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/math/extGCD.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/math/extGCD.py
layout: document
redirect_from:
- /library/algorithm_library/codon/math/extGCD.py
- /library/algorithm_library/codon/math/extGCD.py.html
title: algorithm_library/codon/math/extGCD.py
---
