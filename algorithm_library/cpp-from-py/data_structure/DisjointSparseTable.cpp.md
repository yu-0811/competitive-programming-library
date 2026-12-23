---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/static_range_sum.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/static_range_sum.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u7D50\u5408\u5247\u3060\
    \u3051\u3092\u4EEE\u5B9A\u3059\u308B\u3002\u534A\u958B\u533A\u9593 [l, r)\u3002\
    \ntemplate <class T, class Op> struct DisjointSparseTable {\n    Op op;\n    vector<vector<T>>\
    \ table;\n    DisjointSparseTable(const vector<T>& a, Op op) : op(op) {\n    \
    \    int n = a.size();\n        for (int w = 1; w <= n; w *= 2) {\n          \
    \  auto& row = table.emplace_back(a);\n            for (int m = w; m < n; m +=\
    \ 2 * w) {\n                for (int i = m - 2; i >= m - w; --i)\n           \
    \         row[i] = op(a[i], row[i + 1]);\n                for (int i = m + 1;\
    \ i < min(m + w, n); ++i)\n                    row[i] = op(row[i - 1], a[i]);\n\
    \            }\n        }\n    }\n    T query(int l, int r) const {\n        assert(0\
    \ <= l && l < r && !table.empty() && r <= (int)table[0].size());\n        if (l\
    \ == --r) return table[0][l];\n        const auto& row = table[31 - __builtin_clz(l\
    \ ^ r)];\n        return op(row[l], row[r]);\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u7D50\u5408\u5247\u3060\
    \u3051\u3092\u4EEE\u5B9A\u3059\u308B\u3002\u534A\u958B\u533A\u9593 [l, r)\u3002\
    \ntemplate <class T, class Op> struct DisjointSparseTable {\n    Op op;\n    vector<vector<T>>\
    \ table;\n    DisjointSparseTable(const vector<T>& a, Op op) : op(op) {\n    \
    \    int n = a.size();\n        for (int w = 1; w <= n; w *= 2) {\n          \
    \  auto& row = table.emplace_back(a);\n            for (int m = w; m < n; m +=\
    \ 2 * w) {\n                for (int i = m - 2; i >= m - w; --i)\n           \
    \         row[i] = op(a[i], row[i + 1]);\n                for (int i = m + 1;\
    \ i < min(m + w, n); ++i)\n                    row[i] = op(row[i - 1], a[i]);\n\
    \            }\n        }\n    }\n    T query(int l, int r) const {\n        assert(0\
    \ <= l && l < r && !table.empty() && r <= (int)table[0].size());\n        if (l\
    \ == --r) return table[0][l];\n        const auto& row = table[31 - __builtin_clz(l\
    \ ^ r)];\n        return op(row[l], row[r]);\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/data_structure/static_range_sum.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp
- /library/algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp.html
title: algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp
---
