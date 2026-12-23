---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/matrix_product.cpp
    title: library-checker-submitcode/cpp-from-py/math/matrix_product.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/pow_of_matrix.cpp
    title: library-checker-submitcode/cpp-from-py/math/pow_of_matrix.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp
    title: library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/math/MatrixPower.cpp\"\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\nusing Matrix = vector<vector<long long>>;\n\
    // \u884C\u30D9\u30AF\u30C8\u30EB\u3068\u9577\u65B9\u5F62\u884C\u5217\u306E\u7A4D\
    \u30024 \u884C\u305A\u3064\u307E\u3068\u3081\u3066\u5270\u4F59\u3092\u53D6\u308B\
    \u3002\nvector<long long> vec_mul(const vector<long long>& v, const Matrix& m,\
    \ long long mod) {\n    assert(v.size() == m.size() && mod > 0);\n    int n =\
    \ m.empty() ? 0 : m[0].size();\n    vector<long long> ans(n);\n    for (int i\
    \ = 0; i < (int)v.size();) {\n        int end = min<int>(i + (mod <= INT_MAX ?\
    \ 4 : 1), v.size());\n        for (int j = 0; j < n; j++) {\n            __int128_t\
    \ x = ans[j];\n            for (int k = i; k < end; k++)\n                x +=\
    \ __int128_t(v[k]) * m[k][j];\n            x %= mod;\n            ans[j] = x <\
    \ 0 ? x + mod : x;\n        }\n        i = end;\n    }\n    return ans;\n}\nMatrix\
    \ mat_mul(const Matrix& a, const Matrix& b, long long mod) {\n    Matrix c;\n\
    \    c.reserve(a.size());\n    for (auto& row : a)\n        c.push_back(vec_mul(row,\
    \ b, mod));\n    return c;\n}\nMatrix mat_pow(Matrix m, unsigned long long k,\
    \ long long mod) {\n    Matrix res;\n    if (!k) {\n        res.assign(m.size(),\
    \ vector<long long>(m.size()));\n        for (size_t i = 0; i < m.size(); i++)\n\
    \            res[i][i] = 1 % mod;\n        return res;\n    }\n    for (auto&\
    \ row : m)\n        for (auto& x : row) {\n            x %= mod;\n           \
    \ if (x < 0) x += mod;\n        }\n    while (k) {\n        if (k & 1) res = res.empty()\
    \ ? m : mat_mul(m, res, mod);\n        k >>= 1;\n        if (k) m = mat_mul(m,\
    \ m, mod);\n    }\n    return res;\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\nusing Matrix = vector<vector<long\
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
    \ 1;\n        if (k) m = mat_mul(m, m, mod);\n    }\n    return res;\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/math/MatrixPower.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/math/pow_of_matrix.cpp
  - library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp
  - library-checker-submitcode/cpp-from-py/math/matrix_product.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/math/MatrixPower.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/math/MatrixPower.cpp
- /library/algorithm_library/cpp-from-py/math/MatrixPower.cpp.html
title: algorithm_library/cpp-from-py/math/MatrixPower.cpp
---
