---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/math/extGCD.cpp
    title: algorithm_library/cpp-from-py/math/extGCD.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/math/extGCD.cpp\"\n\n\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\ntuple<long long, long long, long long>\
    \ extGCD(long long a, long long b) {\n    if (b == 0) return {abs(a), a < 0 ?\
    \ -1 : 1, 0};\n    auto [g, s, t] = extGCD(b, a % b);\n    long long x = t;\n\
    \    long long y = s - a / b * t;\n    return {g, x, y};\n}\n\nlong long modinv(long\
    \ long a, long long m) {\n    auto [g, x, y] = extGCD(a, m);\n    assert(g ==\
    \ 1);\n    x %= m;\n    if (x < 0) x += m;\n    return x;\n}\n\noptional<long\
    \ long> modlin(long long a, long long b, long long m) {\n    auto [g, x, y] =\
    \ extGCD(a, m);\n    if (b % g != 0) return nullopt;\n    b /= g;\n    m /= g;\n\
    \    long long v = __int128_t(x) * b % m;\n    return v < 0 ? v + m : v;\n}\n\n\
    pair<optional<long long>, optional<long long>> chineseRem(const vector<long long>&\
    \ B,\n                                                          const vector<long\
    \ long>& M) {\n    assert(B.size() == M.size());\n    long long r = 0, m = 1;\n\
    \    for (int i = 0; i < (int)B.size(); i++) {\n        auto [d, p, q] = extGCD(m,\
    \ M[i]);\n        __int128_t diff = __int128_t(B[i]) - r;\n        if (diff %\
    \ d != 0) return {nullopt, nullopt};\n        long long tmp = (diff / d * p) %\
    \ (M[i] / d);\n        r += m * tmp;\n        m *= M[i] / d;\n        r %= m;\n\
    \        if (r < 0) r += m;\n    }\n    return {r, m};\n}\n\n\n#line 2 \"algorithm_library/cpp-from-py/math/modDiv.cpp\"\
    \nlong long modDiv(long long p, long long q, long long mod) {\n    auto x = __int128_t(p)\
    \ * modinv(q, mod) % mod;\n    return x < 0 ? x + mod : x;\n}\nlong long max_leq_congruent(long\
    \ long r, long long residue, long long m) {\n    assert(m > 0);\n    return r\
    \ - ((__int128_t(r) - residue) % m + m) % m;\n}\nlong long min_geq_congruent(long\
    \ long l, long long residue, long long m) {\n    assert(m > 0);\n    return l\
    \ + ((__int128_t(residue) - l) % m + m) % m;\n}\n"
  code: "#include \"extGCD.cpp\"\nlong long modDiv(long long p, long long q, long\
    \ long mod) {\n    auto x = __int128_t(p) * modinv(q, mod) % mod;\n    return\
    \ x < 0 ? x + mod : x;\n}\nlong long max_leq_congruent(long long r, long long\
    \ residue, long long m) {\n    assert(m > 0);\n    return r - ((__int128_t(r)\
    \ - residue) % m + m) % m;\n}\nlong long min_geq_congruent(long long l, long long\
    \ residue, long long m) {\n    assert(m > 0);\n    return l + ((__int128_t(residue)\
    \ - l) % m + m) % m;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/math/extGCD.cpp
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/math/modDiv.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/math/modDiv.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/math/modDiv.cpp
- /library/algorithm_library/cpp-from-py/math/modDiv.cpp.html
title: algorithm_library/cpp-from-py/math/modDiv.cpp
---
