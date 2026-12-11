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
  code: "# \u968E\u4E57\u306E\u9006\u5143\u3092\u4F7F\u3046\u7248\u3067\u306F\u6CD5\
    \u3092\u7D20\u6570\u3068\u3057\u3001\u524D\u8A08\u7B97\u306E\u4E0A\u9650\u3092\
    \u6CD5\u672A\u6E80\u306B\u3059\u308B\u3002\n\n# \u524D\u8A08\u7B97 O(n + log mod)\n\
    # O(1) \u3067 nCk, nHk \u3092\u8FD4\u3059\nclass Comb:\n    def __init__(self,\
    \ n, mod):\n        self.mod = mod\n        fact = self.fact = [1] * (n + 1)\n\
    \        inv = self.inv = [1] * (n + 1)\n        for i in range(2, n + 1):\n \
    \           fact[i] = fact[i - 1] * i % mod\n        inv[n] = pow(fact[n], mod\
    \ - 2, mod)\n        for i in range(n, 0, -1):\n            inv[i - 1] = inv[i]\
    \ * i % mod\n\n    def C(self, n, k):  # nCk % mod\u3092\u8FD4\u3059\uFF08n <=\
    \ \u524D\u8A08\u7B97\u306E\u4E0A\u9650\uFF09\n        if not 0 <= k <= n:\n  \
    \          return 0\n        mod = self.mod\n        return self.fact[n] * self.inv[k]\
    \ % mod * self.inv[n - k] % mod\n\n    # \u91CD\u8907\u7D44\u5408\u305B nHr %\
    \ mod\u3092\u8FD4\u3059\n    def H(self, n, r):\n        return self.C(n + r -\
    \ 1, r) if n else int(r == 0)\n\n\n# O(k + log mod) \u524D\u8A08\u7B97\n# O(min(k,\
    \ n-k)) \u3067 nCk \u3092\u8A08\u7B97\uFF08n \u304C\u5927\u304D\u3044\u3068\u304D\
    \u3067\u3082\u4F7F\u3048\u308B\uFF09\nclass SmallComb:\n    def __init__(self,\
    \ k, mod):\n        self.mod = mod\n        f = self.inv = [1] * (k + 1)\n   \
    \     for i in range(2, k + 1):\n            f[i] = f[i - 1] * i % mod\n     \
    \   f[k] = pow(f[k], mod - 2, mod)\n        for i in range(k, 0, -1):\n      \
    \      f[i - 1] = f[i] * i % mod\n\n    def nCk(self, n, k):  # min(k, n-k) <=\
    \ \u524D\u8A08\u7B97\u306E\u4E0A\u9650\n        if not 0 <= k <= n:\n        \
    \    return 0\n        k = min(k, n - k)\n        mod = self.mod\n        ans\
    \ = self.inv[k]\n        n %= mod\n        if n < k:\n            return 0\n \
    \       for i in range(k):\n            ans = ans * (n - i) % mod\n        return\
    \ ans\n\n\nclass PascalsTriangle:\n    \"\"\"\n    \u30D1\u30B9\u30AB\u30EB\u306E\
    \u4E09\u89D2\u5F62\u3067 nCk \u3092\u6C42\u3081\u308B O(N^2)\n    mod \u304C\u7D20\
    \u6570\u3067\u306A\u304F\u3066\u3082\u4F7F\u7528\u53EF\u80FD\n    \"\"\"\n   \
    \ def __init__(self, N, mod):\n        self.mod = mod\n        self.binom = [[0]\
    \ * (N + 1) for _ in range(N + 1)]\n        for i in range(N + 1):\n         \
    \   self.binom[i][0] = 1\n            for j in range(1, i + 1):\n            \
    \    self.binom[i][j] = (\n                    self.binom[i - 1][j - 1] + self.binom[i\
    \ - 1][j]\n                ) % mod\n\n    def C(self, n, k):\n        assert 0\
    \ <= k <= n\n        return self.binom[n][k]\n\n    def H(self, n, k):\n     \
    \   assert n >= 0 and k >= 0\n        return self.C(n + k - 1, k)\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/math/modComb.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/math/modComb.py
layout: document
redirect_from:
- /library/algorithm_library/codon/math/modComb.py
- /library/algorithm_library/codon/math/modComb.py.html
title: algorithm_library/codon/math/modComb.py
---
