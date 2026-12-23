---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/math/MatrixPower.cpp
    title: algorithm_library/cpp-from-py/math/MatrixPower.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/pow_of_matrix
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/pow_of_matrix\n#line 1 \"algorithm_library/cpp-from-py/math/MatrixPower.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\nusing Matrix = vector<vector<long\
    \ long>>;\n// \u884C\u30D9\u30AF\u30C8\u30EB\u3068\u9577\u65B9\u5F62\u884C\u5217\
    \u306E\u7A4D\u30024 \u884C\u305A\u3064\u307E\u3068\u3081\u3066\u5270\u4F59\u3092\
    \u53D6\u308B\u3002\nvector<long long> vec_mul(const vector<long long>& v, const\
    \ Matrix& m, long long mod) {\n    assert(v.size() == m.size() && mod > 0);\n\
    \    int n = m.empty() ? 0 : m[0].size();\n    vector<long long> ans(n);\n   \
    \ for (int i = 0; i < (int)v.size();) {\n        int end = min<int>(i + (mod <=\
    \ INT_MAX ? 4 : 1), v.size());\n        for (int j = 0; j < n; j++) {\n      \
    \      __int128_t x = ans[j];\n            for (int k = i; k < end; k++)\n   \
    \             x += __int128_t(v[k]) * m[k][j];\n            x %= mod;\n      \
    \      ans[j] = x < 0 ? x + mod : x;\n        }\n        i = end;\n    }\n   \
    \ return ans;\n}\nMatrix mat_mul(const Matrix& a, const Matrix& b, long long mod)\
    \ {\n    Matrix c;\n    c.reserve(a.size());\n    for (auto& row : a)\n      \
    \  c.push_back(vec_mul(row, b, mod));\n    return c;\n}\nMatrix mat_pow(Matrix\
    \ m, unsigned long long k, long long mod) {\n    Matrix res;\n    if (!k) {\n\
    \        res.assign(m.size(), vector<long long>(m.size()));\n        for (size_t\
    \ i = 0; i < m.size(); i++)\n            res[i][i] = 1 % mod;\n        return\
    \ res;\n    }\n    for (auto& row : m)\n        for (auto& x : row) {\n      \
    \      x %= mod;\n            if (x < 0) x += mod;\n        }\n    while (k) {\n\
    \        if (k & 1) res = res.empty() ? m : mat_mul(m, res, mod);\n        k >>=\
    \ 1;\n        if (k) m = mat_mul(m, m, mod);\n    }\n    return res;\n}\n#line\
    \ 3 \"library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp\"\n\n\
    constexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N;\n    unsigned long long K;\n    cin >> N\
    \ >> K;\n    Matrix A(N, vector<long long>(N));\n    for (int i = 0; i < N; i++)\n\
    \        for (int j = 0; j < N; j++) cin >> A[i][j];\n    Matrix result(N, vector<long\
    \ long>(N, 0));\n    for (int i = 0; i < N; i++) result[i][i] = 1;\n    while\
    \ (K) {\n        if (K & 1) {\n            Matrix nxt;\n            nxt.reserve(N);\n\
    \            for (const auto& row : result) nxt.push_back(vec_mul(row, A, MOD));\n\
    \            result = move(nxt);\n        }\n        K >>= 1;\n        if (K)\
    \ {\n            Matrix nxt;\n            nxt.reserve(N);\n            for (const\
    \ auto& row : A) nxt.push_back(vec_mul(row, A, MOD));\n            A = move(nxt);\n\
    \        }\n    }\n    for (const auto& row : result) {\n        for (int j =\
    \ 0; j < (int)row.size(); j++) {\n            if (j) cout << ' ';\n          \
    \  cout << row[j];\n        }\n        cout << '\\n';\n    }\n    return 0;\n\
    }\n"
  code: "// problem: https://judge.yosupo.jp/problem/pow_of_matrix\n#include \"algorithm_library/cpp-from-py/math/MatrixPower.cpp\"\
    \n\nconstexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N;\n    unsigned long long K;\n    cin >> N\
    \ >> K;\n    Matrix A(N, vector<long long>(N));\n    for (int i = 0; i < N; i++)\n\
    \        for (int j = 0; j < N; j++) cin >> A[i][j];\n    Matrix result(N, vector<long\
    \ long>(N, 0));\n    for (int i = 0; i < N; i++) result[i][i] = 1;\n    while\
    \ (K) {\n        if (K & 1) {\n            Matrix nxt;\n            nxt.reserve(N);\n\
    \            for (const auto& row : result) nxt.push_back(vec_mul(row, A, MOD));\n\
    \            result = move(nxt);\n        }\n        K >>= 1;\n        if (K)\
    \ {\n            Matrix nxt;\n            nxt.reserve(N);\n            for (const\
    \ auto& row : A) nxt.push_back(vec_mul(row, A, MOD));\n            A = move(nxt);\n\
    \        }\n    }\n    for (const auto& row : result) {\n        for (int j =\
    \ 0; j < (int)row.size(); j++) {\n            if (j) cout << ' ';\n          \
    \  cout << row[j];\n        }\n        cout << '\\n';\n    }\n    return 0;\n\
    }\n"
  dependsOn:
  - algorithm_library/cpp-from-py/math/MatrixPower.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp
- /library/library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp.html
title: library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp
---
