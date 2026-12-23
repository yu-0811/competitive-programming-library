---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/SparseTable.cpp
    title: algorithm_library/cpp-from-py/data_structure/SparseTable.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/staticrmq
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/staticrmq.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/staticrmq\n#line 1 \"algorithm_library/cpp-from-py/data_structure/SparseTable.cpp\"\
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
    \        return op(tab[k][l], tab[k][r - (1 << k)]);\n    }\n};\n#line 3 \"library-checker-submitcode/cpp-from-py/data_structure/staticrmq.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, Q;\n    cin >> N >> Q;\n    vector<int> a(N);\n    for (int i = 0;\
    \ i < N; i++) cin >> a[i];\n    auto op = [](int a, int b) { return min(a, b);\
    \ };\n    SparseTable<int, decltype(op)> table(a, op);\n    for (int i = 0; i\
    \ < Q; i++) {\n        int l, r;\n        cin >> l >> r;\n        cout << table.query(l,\
    \ r) << '\\n';\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/staticrmq\n#include \"algorithm_library/cpp-from-py/data_structure/SparseTable.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, Q;\n    cin >> N >> Q;\n    vector<int> a(N);\n    for (int i = 0;\
    \ i < N; i++) cin >> a[i];\n    auto op = [](int a, int b) { return min(a, b);\
    \ };\n    SparseTable<int, decltype(op)> table(a, op);\n    for (int i = 0; i\
    \ < Q; i++) {\n        int l, r;\n        cin >> l >> r;\n        cout << table.query(l,\
    \ r) << '\\n';\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/SparseTable.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/staticrmq.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/staticrmq.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/staticrmq.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/staticrmq.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/staticrmq.cpp
---
