---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/math/PIE.cpp
    title: algorithm_library/cpp-from-py/math/PIE.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/lcm_convolution
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/math/lcm_convolution.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/lcm_convolution\n#line 1 \"algorithm_library/cpp-from-py/math/PIE.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u7DDA\u5F62\u7BE9\u3002\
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
    \  }\n        return res;\n    }\n};\n#line 3 \"library-checker-submitcode/cpp-from-py/math/lcm_convolution.cpp\"\
    \n\nconstexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int n;\n    cin >> n;\n    vector<long long> a(n\
    \ + 1), b(n + 1);\n    for (int i = 1; i <= n; i++) cin >> a[i];\n    for (int\
    \ i = 1; i <= n; i++) cin >> b[i];\n    PIE sieve(n);\n\n    vector<long long>\
    \ fa(n + 1), fb(n + 1);\n    for (int d = 1; d <= n; d++) {\n        long long\
    \ ad = a[d], bd = b[d];\n        if (ad) {\n            for (int k = d; k <= n;\
    \ k += d) fa[k] += ad;\n        }\n        if (bd) {\n            for (int k =\
    \ d; k <= n; k += d) fb[k] += bd;\n        }\n    }\n\n    vector<long long> h(n\
    \ + 1);\n    for (int k = 1; k <= n; k++) {\n        h[k] = (fa[k] % MOD) * (fb[k]\
    \ % MOD) % MOD;\n    }\n\n    vector<long long> ans(n + 1);\n    for (int m =\
    \ 1; m <= n; m++) {\n        int mum = sieve.mebius[m];\n        if (!mum) continue;\n\
    \        if (mum == 1) {\n            for (int d = 1, dm = m; dm <= n; d++, dm\
    \ += m) ans[dm] += h[d];\n        } else {\n            for (int d = 1, dm = m;\
    \ dm <= n; d++, dm += m) ans[dm] -= h[d];\n        }\n    }\n\n    for (int i\
    \ = 1; i <= n; i++) {\n        if (i > 1) cout << ' ';\n        long long x =\
    \ ans[i] % MOD;\n        if (x < 0) x += MOD;\n        cout << x;\n    }\n   \
    \ cout << '\\n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/lcm_convolution\n#include \"\
    algorithm_library/cpp-from-py/math/PIE.cpp\"\n\nconstexpr long long MOD = 998244353;\n\
    \nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n  \
    \  int n;\n    cin >> n;\n    vector<long long> a(n + 1), b(n + 1);\n    for (int\
    \ i = 1; i <= n; i++) cin >> a[i];\n    for (int i = 1; i <= n; i++) cin >> b[i];\n\
    \    PIE sieve(n);\n\n    vector<long long> fa(n + 1), fb(n + 1);\n    for (int\
    \ d = 1; d <= n; d++) {\n        long long ad = a[d], bd = b[d];\n        if (ad)\
    \ {\n            for (int k = d; k <= n; k += d) fa[k] += ad;\n        }\n   \
    \     if (bd) {\n            for (int k = d; k <= n; k += d) fb[k] += bd;\n  \
    \      }\n    }\n\n    vector<long long> h(n + 1);\n    for (int k = 1; k <= n;\
    \ k++) {\n        h[k] = (fa[k] % MOD) * (fb[k] % MOD) % MOD;\n    }\n\n    vector<long\
    \ long> ans(n + 1);\n    for (int m = 1; m <= n; m++) {\n        int mum = sieve.mebius[m];\n\
    \        if (!mum) continue;\n        if (mum == 1) {\n            for (int d\
    \ = 1, dm = m; dm <= n; d++, dm += m) ans[dm] += h[d];\n        } else {\n   \
    \         for (int d = 1, dm = m; dm <= n; d++, dm += m) ans[dm] -= h[d];\n  \
    \      }\n    }\n\n    for (int i = 1; i <= n; i++) {\n        if (i > 1) cout\
    \ << ' ';\n        long long x = ans[i] % MOD;\n        if (x < 0) x += MOD;\n\
    \        cout << x;\n    }\n    cout << '\\n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/math/PIE.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/math/lcm_convolution.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/math/lcm_convolution.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/math/lcm_convolution.cpp
- /library/library-checker-submitcode/cpp-from-py/math/lcm_convolution.cpp.html
title: library-checker-submitcode/cpp-from-py/math/lcm_convolution.cpp
---
