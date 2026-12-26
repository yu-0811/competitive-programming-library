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
  code: "# \u7DDA\u5F62\u7BE9\u3068\u7D04\u6570\u30FB\u500D\u6570\u306B\u95A2\u3059\
    \u308B\u5305\u9664\n\n\nclass PIE:\n    def __init__(self, MAX):\n        \"\"\
    \"\n        \u521D\u671F\u5316 : O(MAX)\n        \"\"\"\n        self.MAX = MAX\n\
    \        self.isprime = ip = [False] * (MAX + 1)\n        self.mebius = mu = [0]\
    \ * (MAX + 1)  # \u30E1\u30D3\u30A6\u30B9\u95A2\u6570\n        self.min_factor\
    \ = f = [0] * (MAX + 1)  # \u6700\u5C0F\u306E\u7D20\u56E0\u6570\n        f[1]\
    \ = mu[1] = 1\n        primes = []\n        for i in range(2, MAX + 1):\n    \
    \        if not f[i]:\n                f[i] = i\n                ip[i] = True\n\
    \                mu[i] = -1\n                primes.append(i)\n            p,\
    \ m = f[i], mu[i]\n            for q in primes:\n                j = i * q\n \
    \               if j > MAX:\n                    break\n                f[j] =\
    \ q\n                if q == p:\n                    break\n                mu[j]\
    \ = -m\n        self.primes = primes\n\n    def prime_factors(self, n):\n    \
    \    \"\"\"\n        \u7D20\u56E0\u6570\u5206\u89E3: (\u7D20\u56E0\u6570, \u6307\
    \u6570) \u306E\u30EA\u30B9\u30C8\u3092\u8FD4\u3059\n        O(log n)\n       \
    \ \"\"\"\n        f = self.min_factor\n        res = []\n        while n > 1:\n\
    \            p, e = f[n], 0\n            while f[n] == p:\n                e +=\
    \ 1\n                n //= p\n            res.append((p, e))\n        return res\n\
    \n    def divisors(self, n):\n        \"\"\"\n        \u7D04\u6570\u5217\u6319\
    : n \u306E\u7D04\u6570\u3092\u3059\u3079\u3066\u30EA\u30B9\u30C8\u3067\u8FD4\u3059\
    \n        O(d(n)) (d(n): n \u306E\u7D04\u6570\u306E\u500B\u6570, d(n) < O(n^(1/3)))\n\
    \        \"\"\"\n        f = self.min_factor\n        res = [1]\n        while\
    \ n > 1:\n            p = f[n]\n            e = 0\n            while f[n] == p:\n\
    \                e += 1\n                n //= p\n            for i in range(len(res)\
    \ * e):\n                res.append(res[i] * p)\n        return res\n\n    # \u4EE5\
    \u4E0B\u306E\u5909\u63DB\u306F 1-indexed \u306E\u914D\u5217\u3092\u76F4\u63A5\u66F4\
    \u65B0\u3059\u308B\u3002a[0] \u306F\u4F7F\u308F\u306A\u3044\u3002\n    # n = len(a)\
    \ - 1 \u3068\u3057\u3066 O(n log log n)\u3002\u9014\u4E2D\u306E\u548C\u3084\u5DEE\
    \u304C\u578B\u306B\u53CE\u307E\u308B\u3053\u3068\u3002\n    def multiple_zeta(self,\
    \ a):\n        \"\"\"\u5404 a[i] \u3092 i \u306E\u500D\u6570 j \u306B\u5BFE\u3059\
    \u308B a[j] \u306E\u7DCF\u548C\u306B\u7F6E\u304D\u63DB\u3048\u308B\u3002\"\"\"\
    \n        n = len(a) - 1\n        assert 0 <= n <= self.MAX\n        for p in\
    \ self.primes:\n            if p > n:\n                break\n            # \u964D\
    \u9806\u306B\u8DB3\u3059\u3068 i*p, i*p**2, ... \u306E\u5BC4\u4E0E\u304C\u4E00\
    \u5EA6\u306B\u4F1D\u308F\u308B\u3002\n            for i in range(n // p, 0, -1):\n\
    \                a[i] += a[i * p]\n\n    def multiple_mobius(self, a):\n     \
    \   \"\"\"multiple_zeta \u306E\u9006\u5909\u63DB\u3002\"\"\"\n        n = len(a)\
    \ - 1\n        assert 0 <= n <= self.MAX\n        for p in self.primes:\n    \
    \        if p > n:\n                break\n            for i in range(1, n //\
    \ p + 1):\n                a[i] -= a[i * p]\n\n    def divisor_zeta(self, a):\n\
    \        \"\"\"\u5404 a[i] \u3092 i \u306E\u7D04\u6570 j \u306B\u5BFE\u3059\u308B\
    \ a[j] \u306E\u7DCF\u548C\u306B\u7F6E\u304D\u63DB\u3048\u308B\u3002\"\"\"\n  \
    \      n = len(a) - 1\n        assert 0 <= n <= self.MAX\n        for p in self.primes:\n\
    \            if p > n:\n                break\n            for i in range(1, n\
    \ // p + 1):\n                a[i * p] += a[i]\n\n    def divisor_mobius(self,\
    \ a):\n        \"\"\"divisor_zeta \u306E\u9006\u5909\u63DB\u3002\"\"\"\n     \
    \   n = len(a) - 1\n        assert 0 <= n <= self.MAX\n        for p in self.primes:\n\
    \            if p > n:\n                break\n            for i in range(n //\
    \ p, 0, -1):\n                a[i * p] -= a[i]\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/math/PIE.py
  requiredBy: []
  timestamp: '2026-12-26 10:05:07+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/math/PIE.py
layout: document
redirect_from:
- /library/algorithm_library/codon/math/PIE.py
- /library/algorithm_library/codon/math/PIE.py.html
title: algorithm_library/codon/math/PIE.py
---
