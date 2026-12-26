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
    - https://judge.yosupo.jp/problem/gcd_convolution
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/gcd_convolution\n# include: algorithm_library/codon/math/PIE.py\n\
    \n\ndef main():\n    n = ii()\n    a = [0] + ms()\n    b = [0] + ms()\n    sieve\
    \ = PIE(n)\n    sieve.multiple_zeta(a)\n    sieve.multiple_zeta(b)\n    for i\
    \ in range(1, n + 1):\n        a[i] = (a[i] % mod) * (b[i] % mod) % mod\n    sieve.multiple_mobius(a)\n\
    \    sys.stdout.write(\n        \" \".join(str((a[i] % mod + mod) % mod) for i\
    \ in range(1, n + 1)) + \"\\n\"\n    )\n\n\nif __name__ == \"__main__\":\n   \
    \ main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/math/gcd_convolution.py
  requiredBy: []
  timestamp: '2026-12-26 10:05:07+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/math/gcd_convolution.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/math/gcd_convolution.py
- /library/library-checker-submitcode/codon/math/gcd_convolution.py.html
title: library-checker-submitcode/codon/math/gcd_convolution.py
---
