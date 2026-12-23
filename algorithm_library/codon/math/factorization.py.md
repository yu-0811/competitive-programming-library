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
    - https://atcoder.jp/contests/abc177/editorial/82
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "from math import log, sqrt\n\n\ndef isqrt(n: int) -> int:\n    r = int(sqrt(float(n)))\n\
    \    if r and r > n // r:\n        return r - 1\n    return r + 1 if r + 1 <=\
    \ n // (r + 1) else r\n\n\ndef _prime_mul(a: UInt[64], b: UInt[64], n: UInt[64])\
    \ -> UInt[64]:\n    return UInt[64](UInt[128](a) * UInt[128](b) % UInt[128](n))\n\
    \n\ndef _prime_pow(a: UInt[64], d: UInt[64], n: UInt[64]) -> UInt[64]:\n    one\
    \ = UInt[64](1)\n    value = one\n    while d:\n        if d & one:\n        \
    \    value = _prime_mul(value, a, n)\n        d >>= one\n        if d:\n     \
    \       a = _prime_mul(a, a, n)\n    return value\n\n\n# \u5C0F\u3055\u3044\u6574\
    \u6570\u7528\u306E\u8A66\u3057\u5272\u308A O(\u221An)\ndef is_prime(n):\n    if\
    \ n < 2 or n % 2 == 0:\n        return n == 2\n    for d in range(3, isqrt(n)\
    \ + 1, 2):\n        if n % d == 0:\n            return False\n    return True\n\
    \n\n# 64 \u30D3\u30C3\u30C8\u6574\u6570\u7528\u306E\u6C7A\u5B9A\u7684 Miller\u2013\
    Rabin\u3002\n# \u5224\u5B9A 1 \u56DE\u306B\u3064\u304D O(k log n) \u56DE\u306E\
    \u5270\u4F59\u4E57\u7B97\uFF08k \u306F\u57FA\u6570\u306E\u500B\u6570\u3001\u6700\
    \u5927 7\uFF09\u3002\ndef is_prime64(n: int) -> bool:\n    return n >= 2 and is_prime_u64(UInt[64](n))\n\
    \n\ndef is_prime_u64(n: UInt[64]) -> bool:\n    one = UInt[64](1)\n    if n <=\
    \ one:\n        return False\n    for p in (2, 3, 5, 7):\n        if n % UInt[64](p)\
    \ == UInt[64](0):\n            return n == UInt[64](p)\n    d = n - one\n    r\
    \ = int(d).__cttz__()\n    d >>= UInt[64](r)\n    for base in (2, 325, 9375, 28178,\
    \ 450775, 9780504, 1795265022):\n        a = UInt[64](base) % n\n        if not\
    \ a:\n            continue\n        x = _prime_pow(a, d, n)\n        if x == one:\n\
    \            continue\n        for _ in range(r):\n            if x == n - one:\n\
    \                break\n            x = _prime_mul(x, x, n)\n        else:\n \
    \           return False\n    return True\n\n\n# \u6700\u5C0F\u7D20\u56E0\u6570\
    \u8868\u306E\u524D\u8A08\u7B97\u3002\u6642\u9593 O(N log log N)\u3001\u7A7A\u9593\
    \ O(N)\u3002\n# \u53C2\u8003 https://atcoder.jp/contests/abc177/editorial/82\n\
    def init_factorization(N: int) -> list[int]:\n    # N \u4EE5\u4E0B\u306E\u6574\
    \u6570\u306B\u5BFE\u3057\u3066\u6700\u5C0F\u306E\u7D20\u56E0\u6570\u3092\u6C42\
    \u3081\u308B\n    # D[i] = i \u306E\u6700\u5C0F\u306E\u7D20\u56E0\u6570\n    D\
    \ = list(range(N + 1))\n    for i in range(2, isqrt(N) + 1):\n        if D[i]\
    \ == i:\n            for j in range(i * i, N + 1, i):\n                if D[j]\
    \ == j:\n                    D[j] = i\n    return D\n\n\n# 1 <= x <= N \u3092\u7D20\
    \u56E0\u6570\u5206\u89E3\u3059\u308B\u30021 \u56DE\u3042\u305F\u308A\u6700\u60AA\
    \ O(log x)\u3002\n# \u30EB\u30FC\u30D7\u56DE\u6570\u306F\u91CD\u8907\u3092\u542B\
    \u3080\u7D20\u56E0\u6570\u306E\u500B\u6570\u3002\ndef factorization(x: int, D:\
    \ list[int]) -> dict[int, int]:\n    res: dict[int, int] = {}\n    while x !=\
    \ 1:\n        res[D[x]] = res.get(D[x], 0) + 1\n        x //= D[x]\n    return\
    \ res\n\n\n# \u30A8\u30E9\u30C8\u30B9\u30C6\u30CD\u30B9\u306E\u7BE9\n# O (N log\
    \ log N)\ndef eratosthenes(N: int):\n    # \u7D20\u6570\n    isprime = [i >= 2\
    \ for i in range(N + 1)]\n    for p in range(2, isqrt(N) + 1):\n        if isprime[p]:\n\
    \            for j in range(p * p, N + 1, p):\n                isprime[j] = False\n\
    \    return [p for p in range(2, N + 1) if isprime[p]], isprime\n\n\n# M \u4EE5\
    \u4E0B\u306E\u7D20\u6570\u30EA\u30B9\u30C8\u3092\u8FD4\u3059\n# O(M log log M)\n\
    def res_primeList(M: int) -> list[int]:\n    if M < 2:\n        return []\n  \
    \  if M < 30:\n        return [p for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)\
    \ if p <= M]\n    root = isqrt(M)\n    small = res_primeList(root)[4:]  # 11 \u4EE5\
    \u4E0A \u221AM \u4EE5\u4E0B\u306E\u5947\u7D20\u6570\n    limit = (M + 1) // 2\n\
    \    width = 1 << 15  # L1 \u30AD\u30E3\u30C3\u30B7\u30E5\u306B\u53CE\u307E\u308B\
    \u533A\u9593\u5E45\n    # 3, 5, 7 \u306E\u500D\u6570\u306F\u5468\u671F 105 \u306E\
    \u521D\u671F\u30D1\u30BF\u30FC\u30F3\u3067\u4E00\u62EC\u6D88\u53BB\u3059\u308B\
    \u3002\n    pat = [byte(1)] * 105\n    for p in (3, 5, 7):\n        for i in range(p\
    \ // 2, 105, p):\n            pat[i] = byte(0)\n    pat_buf = [byte(0)] * (width\
    \ + 105)\n    for i in range(width + 105):\n        pat_buf[i] = pat[i % 105]\n\
    \    flags = [byte(0)] * width\n    next_idx = [p * p // 2 for p in small]\n \
    \   est = int(float(M) / max(1.0, log(float(M)) - 1.15)) + 64\n    res = List[int](est)\n\
    \    res.append(2)\n    res.append(3)\n    res.append(5)\n    res.append(7)\n\
    \    flags_ptr = flags.arr.ptr\n    pat_ptr = pat_buf.arr.ptr\n    nsmall = len(small)\n\
    \    for lo in range(1, limit, width):\n        n = min(width, limit - lo)\n \
    \       str.memcpy(flags_ptr, pat_ptr + (lo % 105), n)\n        hi = lo + n\n\
    \        for idx in range(nsmall):\n            p = small[idx]\n            j\
    \ = next_idx[idx]\n            if j >= hi:\n                if p * p // 2 >= hi:\n\
    \                    break\n                continue\n            j -= lo\n  \
    \          while j < n:\n                flags_ptr[j] = byte(0)\n            \
    \    j += p\n            next_idx[idx] = j + lo\n        base = 2 * lo + 1\n \
    \       for i in range(n):\n            if flags_ptr[i] != byte(0):\n        \
    \        res.append(base + 2 * i)\n    return res\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/math/factorization.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/math/factorization.py
layout: document
redirect_from:
- /library/algorithm_library/codon/math/factorization.py
- /library/algorithm_library/codon/math/factorization.py.html
title: algorithm_library/codon/math/factorization.py
---
