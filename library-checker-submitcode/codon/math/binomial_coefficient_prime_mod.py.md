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
    - https://judge.yosupo.jp/problem/binomial_coefficient_prime_mod
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/binomial_coefficient_prime_mod\n\
    # include: algorithm_library/codon/math/modComb.py\n\n\ndef main():\n    tm =\
    \ ms()\n    T, m = tm[0], tm[1]\n    queries: list[tuple[int, int]] = []\n   \
    \ max_n = 0\n    for _ in range(T):\n        nk = ms()\n        n, k = nk[0],\
    \ nk[1]\n        queries.append((n, k))\n        if n > max_n:\n            max_n\
    \ = n\n    comb = Comb(max_n, m)\n    ans = [str(comb.C(n, k)) for n, k in queries]\n\
    \    if ans:\n        sys.stdout.write(\"\\n\".join(ans) + \"\\n\")\n\n\nif __name__\
    \ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/math/binomial_coefficient_prime_mod.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/math/binomial_coefficient_prime_mod.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/math/binomial_coefficient_prime_mod.py
- /library/library-checker-submitcode/codon/math/binomial_coefficient_prime_mod.py.html
title: library-checker-submitcode/codon/math/binomial_coefficient_prime_mod.py
---
