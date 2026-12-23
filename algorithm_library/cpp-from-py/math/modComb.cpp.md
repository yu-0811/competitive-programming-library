---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/math/Barrett.cpp
    title: algorithm_library/cpp-from-py/math/Barrett.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/math/extGCD.cpp
    title: algorithm_library/cpp-from-py/math/extGCD.cpp
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod.cpp
    title: library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod_small_k.cpp
    title: library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod_small_k.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/math/modComb.cpp\"\n\n\n#line\
    \ 1 \"algorithm_library/cpp-from-py/math/extGCD.cpp\"\n\n\n#include <bits/stdc++.h>\n\
    using namespace std;\n\ntuple<long long, long long, long long> extGCD(long long\
    \ a, long long b) {\n    if (b == 0) return {abs(a), a < 0 ? -1 : 1, 0};\n   \
    \ auto [g, s, t] = extGCD(b, a % b);\n    long long x = t;\n    long long y =\
    \ s - a / b * t;\n    return {g, x, y};\n}\n\nlong long modinv(long long a, long\
    \ long m) {\n    auto [g, x, y] = extGCD(a, m);\n    assert(g == 1);\n    x %=\
    \ m;\n    if (x < 0) x += m;\n    return x;\n}\n\noptional<long long> modlin(long\
    \ long a, long long b, long long m) {\n    auto [g, x, y] = extGCD(a, m);\n  \
    \  if (b % g != 0) return nullopt;\n    b /= g;\n    m /= g;\n    long long v\
    \ = __int128_t(x) * b % m;\n    return v < 0 ? v + m : v;\n}\n\npair<optional<long\
    \ long>, optional<long long>> chineseRem(const vector<long long>& B,\n       \
    \                                                   const vector<long long>& M)\
    \ {\n    assert(B.size() == M.size());\n    long long r = 0, m = 1;\n    for (int\
    \ i = 0; i < (int)B.size(); i++) {\n        auto [d, p, q] = extGCD(m, M[i]);\n\
    \        __int128_t diff = __int128_t(B[i]) - r;\n        if (diff % d != 0) return\
    \ {nullopt, nullopt};\n        long long tmp = (diff / d * p) % (M[i] / d);\n\
    \        r += m * tmp;\n        m *= M[i] / d;\n        r %= m;\n        if (r\
    \ < 0) r += m;\n    }\n    return {r, m};\n}\n\n\n#line 1 \"algorithm_library/cpp-from-py/math/Barrett.cpp\"\
    \n\n\n#line 4 \"algorithm_library/cpp-from-py/math/Barrett.cpp\"\n\n// \u540C\u3058\
    \u6B63\u306E\u6CD5\u3067\u7E70\u308A\u8FD4\u3057 64 \u30D3\u30C3\u30C8\u306E\u975E\
    \u8CA0\u6574\u6570\u306E\u5270\u4F59\u3092\u53D6\u308B\u3002\nstruct Barrett {\n\
    \    uint64_t mod, reciprocal;\n    explicit Barrett(uint64_t mod) : mod(mod),\
    \ reciprocal(UINT64_MAX / mod) {}\n    uint64_t reduce(uint64_t x) const {\n \
    \       // 2^64 / mod \u3092\u9AD8\u3005 1 \u3060\u3051\u5C0F\u3055\u304F\u8FD1\
    \u4F3C\u3059\u308B\u306E\u3067\u3001\u5546\u306E\u4E0D\u8DB3\u306F 1 \u4EE5\u4E0B\
    \u3002\n        uint64_t q = (__uint128_t(x) * reciprocal) >> 64;\n        uint64_t\
    \ r = x - q * mod;\n        return r >= mod ? r - mod : r;\n    }\n};\n\n#line\
    \ 5 \"algorithm_library/cpp-from-py/math/modComb.cpp\"\n// n! \u304C mod \u3068\
    \u4E92\u3044\u306B\u7D20\u3067\u3042\u308B\u3053\u3068\u3002C \u306F O(1)\u3001\
    nCk \u306F n \u304C\u4E0A\u9650\u3092\u8D85\u3048\u3066\u3082 min(k,n-k)\n// \u304C\
    \u4E0A\u9650\u5185\u306A\u3089\u4F7F\u3048\u308B\u3002\nstruct Comb {\n    long\
    \ long mod;\n    Barrett barrett;\n    vector<long long> fact, inv;\n    long\
    \ long mul(long long a, long long b) const {\n        if (mod <= UINT32_MAX) return\
    \ barrett.reduce(uint64_t(a) * b);\n        return __int128_t(a) * b % mod;\n\
    \    }\n    Comb(int n, long long mod) : mod(mod), barrett(mod), fact(n + 1, 1),\
    \ inv(n + 1, 1) {\n        for (int i = 2; i <= n; i++)\n            fact[i] =\
    \ mul(fact[i - 1], i);\n        inv[n] = modinv(fact[n], mod);\n        for (int\
    \ i = n; i > 0; i--)\n            inv[i - 1] = mul(inv[i], i);\n    }\n    long\
    \ long C(int n, int k) const {\n        if (k < 0 || k > n) return 0;\n      \
    \  assert(n < (int)fact.size());\n        return mul(mul(fact[n], inv[k]), inv[n\
    \ - k]);\n    }\n    long long H(int n, int r) const { return n ? C(n + r - 1,\
    \ r) : r == 0; }\n    long long nCk(long long n, long long k) const {\n      \
    \  if (k < 0 || k > n) return 0;\n        k = min(k, n - k);\n        assert(k\
    \ < (long long)inv.size());\n        n %= mod;\n        if (n < k) return 0;\n\
    \        long long res = inv[k];\n        for (int i = 0; i < k; i++)\n      \
    \      res = mul(res, n - i);\n        return res;\n    }\n};\nusing CombAll =\
    \ Comb;\n\nstruct PascalsTriangle {\n    long long mod;\n    vector<vector<long\
    \ long>> binom;\n\n    PascalsTriangle(int N, long long mod_) : mod(mod_), binom(N\
    \ + 1, vector<long long>(N + 1, 0)) {\n        for (int i = 0; i <= N; i++) {\n\
    \            binom[i][0] = 1;\n            for (int j = 1; j <= i; j++)\n    \
    \            binom[i][j] = (binom[i - 1][j - 1] + binom[i - 1][j]) % mod;\n  \
    \      }\n    }\n\n    long long C(int n, int k) const {\n        assert(0 <=\
    \ k && k <= n);\n        return binom[n][k];\n    }\n\n    long long H(int n,\
    \ int k) const {\n        assert(n >= 0 && k >= 0);\n        return n ? C(n +\
    \ k - 1, k) : k == 0;\n    }\n};\n\n"
  code: "#ifndef CPP_FROM_PY_COMB\n#define CPP_FROM_PY_COMB\n#include \"extGCD.cpp\"\
    \n#include \"Barrett.cpp\"\n// n! \u304C mod \u3068\u4E92\u3044\u306B\u7D20\u3067\
    \u3042\u308B\u3053\u3068\u3002C \u306F O(1)\u3001nCk \u306F n \u304C\u4E0A\u9650\
    \u3092\u8D85\u3048\u3066\u3082 min(k,n-k)\n// \u304C\u4E0A\u9650\u5185\u306A\u3089\
    \u4F7F\u3048\u308B\u3002\nstruct Comb {\n    long long mod;\n    Barrett barrett;\n\
    \    vector<long long> fact, inv;\n    long long mul(long long a, long long b)\
    \ const {\n        if (mod <= UINT32_MAX) return barrett.reduce(uint64_t(a) *\
    \ b);\n        return __int128_t(a) * b % mod;\n    }\n    Comb(int n, long long\
    \ mod) : mod(mod), barrett(mod), fact(n + 1, 1), inv(n + 1, 1) {\n        for\
    \ (int i = 2; i <= n; i++)\n            fact[i] = mul(fact[i - 1], i);\n     \
    \   inv[n] = modinv(fact[n], mod);\n        for (int i = n; i > 0; i--)\n    \
    \        inv[i - 1] = mul(inv[i], i);\n    }\n    long long C(int n, int k) const\
    \ {\n        if (k < 0 || k > n) return 0;\n        assert(n < (int)fact.size());\n\
    \        return mul(mul(fact[n], inv[k]), inv[n - k]);\n    }\n    long long H(int\
    \ n, int r) const { return n ? C(n + r - 1, r) : r == 0; }\n    long long nCk(long\
    \ long n, long long k) const {\n        if (k < 0 || k > n) return 0;\n      \
    \  k = min(k, n - k);\n        assert(k < (long long)inv.size());\n        n %=\
    \ mod;\n        if (n < k) return 0;\n        long long res = inv[k];\n      \
    \  for (int i = 0; i < k; i++)\n            res = mul(res, n - i);\n        return\
    \ res;\n    }\n};\nusing CombAll = Comb;\n\nstruct PascalsTriangle {\n    long\
    \ long mod;\n    vector<vector<long long>> binom;\n\n    PascalsTriangle(int N,\
    \ long long mod_) : mod(mod_), binom(N + 1, vector<long long>(N + 1, 0)) {\n \
    \       for (int i = 0; i <= N; i++) {\n            binom[i][0] = 1;\n       \
    \     for (int j = 1; j <= i; j++)\n                binom[i][j] = (binom[i - 1][j\
    \ - 1] + binom[i - 1][j]) % mod;\n        }\n    }\n\n    long long C(int n, int\
    \ k) const {\n        assert(0 <= k && k <= n);\n        return binom[n][k];\n\
    \    }\n\n    long long H(int n, int k) const {\n        assert(n >= 0 && k >=\
    \ 0);\n        return n ? C(n + k - 1, k) : k == 0;\n    }\n};\n#endif\n"
  dependsOn:
  - algorithm_library/cpp-from-py/math/extGCD.cpp
  - algorithm_library/cpp-from-py/math/Barrett.cpp
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/math/modComb.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod_small_k.cpp
  - library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod.cpp
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/math/modComb.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/math/modComb.cpp
- /library/algorithm_library/cpp-from-py/math/modComb.cpp.html
title: algorithm_library/cpp-from-py/math/modComb.cpp
---
