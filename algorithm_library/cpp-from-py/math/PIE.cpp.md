---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/gcd_convolution.cpp
    title: library-checker-submitcode/cpp-from-py/math/gcd_convolution.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/lcm_convolution.cpp
    title: library-checker-submitcode/cpp-from-py/math/lcm_convolution.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/math/PIE.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\n// \u7DDA\u5F62\u7BE9\u3002min_factor \u306F\u6700\u5C0F\
    \u7D20\u56E0\u6570\u3001mebius \u306F\u30E1\u30D3\u30A6\u30B9\u95A2\u6570\u3002\
    \nstruct PIE {\n    int MAX;\n    vector<bool> isprime;\n    vector<int> mebius,\
    \ min_factor;\n    explicit PIE(int n) : MAX(n), isprime(n + 1), mebius(n + 1),\
    \ min_factor(n + 1) {\n        if (n) min_factor[1] = mebius[1] = 1;\n       \
    \ vector<int> primes;\n        for (int i = 2; i <= n; i++) {\n            if\
    \ (!min_factor[i]) {\n                isprime[i] = true;\n                min_factor[i]\
    \ = i;\n                mebius[i] = -1;\n                primes.push_back(i);\n\
    \            }\n            for (int p : primes) {\n                if (1LL *\
    \ i * p > n) break;\n                min_factor[i * p] = p;\n                if\
    \ (p == min_factor[i]) break;\n                mebius[i * p] = -mebius[i];\n \
    \           }\n        }\n    }\n    vector<pair<int, int>> prime_factors(int\
    \ n) const {\n        vector<pair<int, int>> res;\n        while (n > 1) {\n \
    \           int p = min_factor[n], e = 0;\n            while (min_factor[n] ==\
    \ p) {\n                ++e;\n                n /= p;\n            }\n       \
    \     res.emplace_back(p, e);\n        }\n        return res;\n    }\n    vector<int>\
    \ divisors(int n) const {\n        vector<int> res{1};\n        for (auto [p,\
    \ e] : prime_factors(n)) {\n            int m = res.size() * e;\n            for\
    \ (int i = 0; i < m; i++)\n                res.push_back(res[i] * p);\n      \
    \  }\n        return res;\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u7DDA\u5F62\u7BE9\u3002\
    min_factor \u306F\u6700\u5C0F\u7D20\u56E0\u6570\u3001mebius \u306F\u30E1\u30D3\
    \u30A6\u30B9\u95A2\u6570\u3002\nstruct PIE {\n    int MAX;\n    vector<bool> isprime;\n\
    \    vector<int> mebius, min_factor;\n    explicit PIE(int n) : MAX(n), isprime(n\
    \ + 1), mebius(n + 1), min_factor(n + 1) {\n        if (n) min_factor[1] = mebius[1]\
    \ = 1;\n        vector<int> primes;\n        for (int i = 2; i <= n; i++) {\n\
    \            if (!min_factor[i]) {\n                isprime[i] = true;\n     \
    \           min_factor[i] = i;\n                mebius[i] = -1;\n            \
    \    primes.push_back(i);\n            }\n            for (int p : primes) {\n\
    \                if (1LL * i * p > n) break;\n                min_factor[i * p]\
    \ = p;\n                if (p == min_factor[i]) break;\n                mebius[i\
    \ * p] = -mebius[i];\n            }\n        }\n    }\n    vector<pair<int, int>>\
    \ prime_factors(int n) const {\n        vector<pair<int, int>> res;\n        while\
    \ (n > 1) {\n            int p = min_factor[n], e = 0;\n            while (min_factor[n]\
    \ == p) {\n                ++e;\n                n /= p;\n            }\n    \
    \        res.emplace_back(p, e);\n        }\n        return res;\n    }\n    vector<int>\
    \ divisors(int n) const {\n        vector<int> res{1};\n        for (auto [p,\
    \ e] : prime_factors(n)) {\n            int m = res.size() * e;\n            for\
    \ (int i = 0; i < m; i++)\n                res.push_back(res[i] * p);\n      \
    \  }\n        return res;\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/math/PIE.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/math/gcd_convolution.cpp
  - library-checker-submitcode/cpp-from-py/math/lcm_convolution.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/math/PIE.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/math/PIE.cpp
- /library/algorithm_library/cpp-from-py/math/PIE.cpp.html
title: algorithm_library/cpp-from-py/math/PIE.cpp
---
