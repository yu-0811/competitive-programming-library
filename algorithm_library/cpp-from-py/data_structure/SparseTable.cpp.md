---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/staticrmq.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/staticrmq.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/SparseTable.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u7D50\u5408\u7684\u304B\
    \u3064\u51AA\u7B49\u306A\u6F14\u7B97\u3002\u534A\u958B\u533A\u9593 [l, r)\u3002\
    \ntemplate <class T, class Op> struct SparseTable {\n    Op op;\n    vector<vector<T>>\
    \ tab;\n    SparseTable(const vector<T>& a, Op op) : op(op), tab{a} {\n      \
    \  for (int w = 1; 2 * w <= (int)a.size(); w *= 2) {\n            const auto&\
    \ prev = tab.back();\n            vector<T> row;\n            row.reserve(prev.size()\
    \ - w);\n            for (int i = 0; i + w < (int)prev.size(); i++)\n        \
    \        row.push_back(op(prev[i], prev[i + w]));\n            tab.push_back(move(row));\n\
    \        }\n    }\n    T query(int l, int r) const {\n        assert(0 <= l &&\
    \ l < r && r <= (int)tab[0].size());\n        int k = 31 - __builtin_clz(r - l);\n\
    \        return op(tab[k][l], tab[k][r - (1 << k)]);\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u7D50\u5408\u7684\u304B\
    \u3064\u51AA\u7B49\u306A\u6F14\u7B97\u3002\u534A\u958B\u533A\u9593 [l, r)\u3002\
    \ntemplate <class T, class Op> struct SparseTable {\n    Op op;\n    vector<vector<T>>\
    \ tab;\n    SparseTable(const vector<T>& a, Op op) : op(op), tab{a} {\n      \
    \  for (int w = 1; 2 * w <= (int)a.size(); w *= 2) {\n            const auto&\
    \ prev = tab.back();\n            vector<T> row;\n            row.reserve(prev.size()\
    \ - w);\n            for (int i = 0; i + w < (int)prev.size(); i++)\n        \
    \        row.push_back(op(prev[i], prev[i + w]));\n            tab.push_back(move(row));\n\
    \        }\n    }\n    T query(int l, int r) const {\n        assert(0 <= l &&\
    \ l < r && r <= (int)tab[0].size());\n        int k = 31 - __builtin_clz(r - l);\n\
    \        return op(tab[k][l], tab[k][r - (1 << k)]);\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/SparseTable.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/data_structure/staticrmq.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/SparseTable.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/SparseTable.cpp
- /library/algorithm_library/cpp-from-py/data_structure/SparseTable.cpp.html
title: algorithm_library/cpp-from-py/data_structure/SparseTable.cpp
---
