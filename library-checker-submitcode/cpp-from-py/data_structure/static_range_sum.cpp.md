---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp
    title: algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/static_range_sum
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/static_range_sum.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/static_range_sum\n#line 1 \"algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp\"\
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
    \ ^ r)];\n        return op(row[l], row[r]);\n    }\n};\n#line 3 \"library-checker-submitcode/cpp-from-py/data_structure/static_range_sum.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, Q;\n    cin >> N >> Q;\n    vector<long long> a(N);\n    for (int\
    \ i = 0; i < N; i++) cin >> a[i];\n    auto add = [](long long a, long long b)\
    \ { return a + b; };\n    DisjointSparseTable<long long, decltype(add)> table(a,\
    \ add);\n    for (int i = 0; i < Q; i++) {\n        int l, r;\n        cin >>\
    \ l >> r;\n        cout << (l < r ? table.query(l, r) : 0LL) << '\\n';\n    }\n\
    \    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/static_range_sum\n#include \"\
    algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp\"\n\nint\
    \ main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n    int\
    \ N, Q;\n    cin >> N >> Q;\n    vector<long long> a(N);\n    for (int i = 0;\
    \ i < N; i++) cin >> a[i];\n    auto add = [](long long a, long long b) { return\
    \ a + b; };\n    DisjointSparseTable<long long, decltype(add)> table(a, add);\n\
    \    for (int i = 0; i < Q; i++) {\n        int l, r;\n        cin >> l >> r;\n\
    \        cout << (l < r ? table.query(l, r) : 0LL) << '\\n';\n    }\n    return\
    \ 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/DisjointSparseTable.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/static_range_sum.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/static_range_sum.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/static_range_sum.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/static_range_sum.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/static_range_sum.cpp
---
