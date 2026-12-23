---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/math/factorization.cpp
    title: algorithm_library/cpp-from-py/math/factorization.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/enumerate_primes
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/math/enumerate_primes_eratosthenes.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/enumerate_primes\n#line 1 \"algorithm_library/cpp-from-py/math/factorization.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\nbool is_prime(long long n)\
    \ {\n    if (n < 2 || n % 2 == 0) return n == 2;\n    for (long long i = 3; i\
    \ <= n / i; i += 2)\n        if (n % i == 0) return false;\n    return true;\n\
    }\n// 64 \u30D3\u30C3\u30C8\u6574\u6570\u306E\u6C7A\u5B9A\u7684 Miller\u2013Rabin\
    \ \u7D20\u6570\u5224\u5B9A\u3002\nbool is_prime64(uint64_t n) {\n    if (n < 2)\
    \ return false;\n    for (int p : {2, 3, 5, 7})\n        if (n % p == 0) return\
    \ n == uint64_t(p);\n    int r = __builtin_ctzll(n - 1);\n    auto mul = [n](uint64_t\
    \ a, uint64_t b) { return uint64_t(__uint128_t(a) * b % n); };\n    for (uint64_t\
    \ a : {2, 325, 9375, 28178, 450775, 9780504, 1795265022}) {\n        a %= n;\n\
    \        if (!a) continue;\n        uint64_t x = 1;\n        for (uint64_t k =\
    \ (n - 1) >> r; k; k >>= 1) {\n            if (k & 1) x = mul(x, a);\n       \
    \     a = mul(a, a);\n        }\n        if (x == 1) continue;\n        for (int\
    \ i = 1; i < r && x != n - 1; i++)\n            x = mul(x, x);\n        if (x\
    \ != n - 1) return false;\n    }\n    return true;\n}\nvector<int> init_factorization(int\
    \ n) {\n    vector<int> d(n + 1);\n    iota(d.begin(), d.end(), 0);\n    for (int\
    \ p = 2; 1LL * p * p <= n; ++p)\n        if (d[p] == p)\n            for (int\
    \ j = p * p; j <= n; j += p)\n                if (d[j] == j) d[j] = p;\n    return\
    \ d;\n}\ninline vector<int> D;\nmap<int, int> factorization(int x, const vector<int>&\
    \ d = D) {\n    assert(x >= 1 && x < (int)d.size());\n    map<int, int> res;\n\
    \    while (x > 1) {\n        ++res[d[x]];\n        x /= d[x];\n    }\n    return\
    \ res;\n}\npair<vector<int>, vector<bool>> eratosthenes(int n) {\n    vector<bool>\
    \ flag(n + 1, true);\n    flag[0] = false;\n    if (n) flag[1] = false;\n    vector<int>\
    \ primes;\n    for (int i = 2; i <= n; i++)\n        if (flag[i]) {\n        \
    \    primes.push_back(i);\n            for (long long j = 1LL * i * i; j <= n;\
    \ j += i)\n                flag[j] = false;\n        }\n    return {move(primes),\
    \ move(flag)};\n}\n// \u5947\u6570\u3060\u3051\u3092\u30D6\u30ED\u30C3\u30AF\u5358\
    \u4F4D\u3067\u7BE9\u306B\u304B\u3051\u308B\u3002\nvector<int> res_primeList(int\
    \ m) {\n    if (m < 2) return {};\n    auto small = eratosthenes(int(sqrt(m))).first;\n\
    \    vector<int> res{2};\n    constexpr int width = 1 << 18;\n    int end = m\
    \ / 2 + m % 2;\n    for (int lo = 1; lo < end; lo += width) {\n        int n =\
    \ min(end - lo, width);\n        vector<char> flag(n, true);\n        for (int\
    \ p : small)\n            if (p > 2) {\n                int j = p * p / 2 - lo;\n\
    \                if (j >= n) break;\n                if (j < 0) j = (j % p + p)\
    \ % p;\n                for (; j < n; j += p)\n                    flag[j] = false;\n\
    \            }\n        for (int i = 0; i < n; i++)\n            if (flag[i])\
    \ res.push_back(2 * (lo + i) + 1);\n    }\n    return res;\n}\n#line 3 \"library-checker-submitcode/cpp-from-py/math/enumerate_primes_eratosthenes.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, A, B;\n    cin >> N >> A >> B;\n    vector<int> primes;\n    int count\
    \ = 0;\n    // bool \u306E\u8868\u3092\u8FD4\u3059\u7248\u306F\u5C0F\u3055\u3044\
    \u30B1\u30FC\u30B9\u3001\u5947\u6570\u3060\u3051\u306E\u7BE9\u306F\u5927\u304D\
    \u3044\u30B1\u30FC\u30B9\u306B\u4F7F\u3046\u3002\n    if (N <= 1000000) {\n  \
    \      auto [p, isprime] = eratosthenes(N);\n        primes = move(p);\n     \
    \   for (bool flag : isprime) {\n            if (flag) count++;\n        }\n \
    \   } else {\n        primes = res_primeList(N);\n        count = (int)primes.size();\n\
    \    }\n    vector<int> selected;\n    for (int i = B; i < (int)primes.size();\
    \ i += A) {\n        selected.push_back(primes[i]);\n    }\n    cout << count\
    \ << ' ' << selected.size() << '\\n';\n    for (int i = 0; i < (int)selected.size();\
    \ i++) {\n        if (i) cout << ' ';\n        cout << selected[i];\n    }\n \
    \   cout << '\\n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/enumerate_primes\n#include \"\
    algorithm_library/cpp-from-py/math/factorization.cpp\"\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N, A, B;\n    cin >> N >> A >> B;\n    vector<int>\
    \ primes;\n    int count = 0;\n    // bool \u306E\u8868\u3092\u8FD4\u3059\u7248\
    \u306F\u5C0F\u3055\u3044\u30B1\u30FC\u30B9\u3001\u5947\u6570\u3060\u3051\u306E\
    \u7BE9\u306F\u5927\u304D\u3044\u30B1\u30FC\u30B9\u306B\u4F7F\u3046\u3002\n   \
    \ if (N <= 1000000) {\n        auto [p, isprime] = eratosthenes(N);\n        primes\
    \ = move(p);\n        for (bool flag : isprime) {\n            if (flag) count++;\n\
    \        }\n    } else {\n        primes = res_primeList(N);\n        count =\
    \ (int)primes.size();\n    }\n    vector<int> selected;\n    for (int i = B; i\
    \ < (int)primes.size(); i += A) {\n        selected.push_back(primes[i]);\n  \
    \  }\n    cout << count << ' ' << selected.size() << '\\n';\n    for (int i =\
    \ 0; i < (int)selected.size(); i++) {\n        if (i) cout << ' ';\n        cout\
    \ << selected[i];\n    }\n    cout << '\\n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/math/factorization.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/math/enumerate_primes_eratosthenes.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/math/enumerate_primes_eratosthenes.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/math/enumerate_primes_eratosthenes.cpp
- /library/library-checker-submitcode/cpp-from-py/math/enumerate_primes_eratosthenes.cpp.html
title: library-checker-submitcode/cpp-from-py/math/enumerate_primes_eratosthenes.cpp
---
