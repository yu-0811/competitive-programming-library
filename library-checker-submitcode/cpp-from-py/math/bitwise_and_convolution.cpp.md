---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/math/mobius.cpp
    title: algorithm_library/cpp-from-py/math/mobius.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/bitwise_and_convolution
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/math/bitwise_and_convolution.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/bitwise_and_convolution\n#line 1\
    \ \"algorithm_library/cpp-from-py/math/mobius.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\ntemplate <class T> vector<T>& mobius(vector<T>& A) {\n\
    \    int n = 0;\n    while ((1 << n) < (int)A.size())\n        n++;\n    assert((int)A.size()\
    \ == (1 << n));\n    for (int i = 0; i < n; i++) {\n        int bit = 1 << i;\n\
    \        for (int start = 0; start < (1 << n); start += 2 * bit) {\n         \
    \   for (int i = start; i < start + bit; i++)\n                A[i] -= A[i + bit];\n\
    \        }\n    }\n    return A;\n}\n#line 3 \"library-checker-submitcode/cpp-from-py/math/bitwise_and_convolution.cpp\"\
    \n\nconstexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N;\n    cin >> N;\n    int size = 1 << N;\n\
    \    vector<long long> a(size), b(size);\n    for (int i = 0; i < size; i++) cin\
    \ >> a[i];\n    for (int i = 0; i < size; i++) cin >> b[i];\n    for (int i =\
    \ 0; i < N; i++) {\n        int bit = 1 << i;\n        for (int start = 0; start\
    \ < size; start += 2 * bit) {\n            for (int mask = start; mask < start\
    \ + bit; mask++) {\n                a[mask] += a[mask + bit];\n              \
    \  b[mask] += b[mask + bit];\n            }\n        }\n    }\n    vector<long\
    \ long> result(size);\n    for (int i = 0; i < size; i++) {\n        result[i]\
    \ = (a[i] % MOD) * (b[i] % MOD) % MOD;\n    }\n    mobius(result);\n    for (int\
    \ i = 0; i < size; i++) {\n        if (i) cout << ' ';\n        long long x =\
    \ result[i] % MOD;\n        if (x < 0) x += MOD;\n        cout << x;\n    }\n\
    \    cout << '\\n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/bitwise_and_convolution\n#include\
    \ \"algorithm_library/cpp-from-py/math/mobius.cpp\"\n\nconstexpr long long MOD\
    \ = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\
    \n    int N;\n    cin >> N;\n    int size = 1 << N;\n    vector<long long> a(size),\
    \ b(size);\n    for (int i = 0; i < size; i++) cin >> a[i];\n    for (int i =\
    \ 0; i < size; i++) cin >> b[i];\n    for (int i = 0; i < N; i++) {\n        int\
    \ bit = 1 << i;\n        for (int start = 0; start < size; start += 2 * bit) {\n\
    \            for (int mask = start; mask < start + bit; mask++) {\n          \
    \      a[mask] += a[mask + bit];\n                b[mask] += b[mask + bit];\n\
    \            }\n        }\n    }\n    vector<long long> result(size);\n    for\
    \ (int i = 0; i < size; i++) {\n        result[i] = (a[i] % MOD) * (b[i] % MOD)\
    \ % MOD;\n    }\n    mobius(result);\n    for (int i = 0; i < size; i++) {\n \
    \       if (i) cout << ' ';\n        long long x = result[i] % MOD;\n        if\
    \ (x < 0) x += MOD;\n        cout << x;\n    }\n    cout << '\\n';\n    return\
    \ 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/math/mobius.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/math/bitwise_and_convolution.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/math/bitwise_and_convolution.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/math/bitwise_and_convolution.cpp
- /library/library-checker-submitcode/cpp-from-py/math/bitwise_and_convolution.cpp.html
title: library-checker-submitcode/cpp-from-py/math/bitwise_and_convolution.cpp
---
