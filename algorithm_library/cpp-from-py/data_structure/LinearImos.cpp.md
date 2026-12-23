---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/LinearImos.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\nstruct LinearImos {\n    int\
    \ n;\n    long long mod;\n    vector<__int128_t> delta;\n    explicit LinearImos(int\
    \ n, long long mod = 0) : n(n), mod(mod), delta(n + 2) {}\n    void add_arithmetic(int\
    \ l, int r, __int128_t start, __int128_t diff) {\n        if (l >= r) return;\n\
    \        auto stop = start + (r - l) * diff;\n        delta[l] += start;\n   \
    \     delta[l + 1] += diff - start;\n        delta[r] -= stop;\n        delta[r\
    \ + 1] += stop - diff;\n    }\n    void add_linear(int l, int r, long long a,\
    \ long long b) {\n        add_arithmetic(l, r, (__int128_t)a * l + b, a);\n  \
    \  }\n    vector<long long> build() const {\n        vector<long long> res(n);\n\
    \        __int128_t slope = 0, value = 0;\n        for (int i = 0; i < n; i++)\
    \ {\n            slope += delta[i];\n            value += slope;\n           \
    \ res[i] = mod ? (value % mod + mod) % mod : value;\n        }\n        return\
    \ res;\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\nstruct LinearImos {\n \
    \   int n;\n    long long mod;\n    vector<__int128_t> delta;\n    explicit LinearImos(int\
    \ n, long long mod = 0) : n(n), mod(mod), delta(n + 2) {}\n    void add_arithmetic(int\
    \ l, int r, __int128_t start, __int128_t diff) {\n        if (l >= r) return;\n\
    \        auto stop = start + (r - l) * diff;\n        delta[l] += start;\n   \
    \     delta[l + 1] += diff - start;\n        delta[r] -= stop;\n        delta[r\
    \ + 1] += stop - diff;\n    }\n    void add_linear(int l, int r, long long a,\
    \ long long b) {\n        add_arithmetic(l, r, (__int128_t)a * l + b, a);\n  \
    \  }\n    vector<long long> build() const {\n        vector<long long> res(n);\n\
    \        __int128_t slope = 0, value = 0;\n        for (int i = 0; i < n; i++)\
    \ {\n            slope += delta[i];\n            value += slope;\n           \
    \ res[i] = mod ? (value % mod + mod) % mod : value;\n        }\n        return\
    \ res;\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/LinearImos.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/LinearImos.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/LinearImos.cpp
- /library/algorithm_library/cpp-from-py/data_structure/LinearImos.cpp.html
title: algorithm_library/cpp-from-py/data_structure/LinearImos.cpp
---
