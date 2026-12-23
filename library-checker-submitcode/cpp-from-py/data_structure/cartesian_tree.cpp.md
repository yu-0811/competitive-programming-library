---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp
    title: algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/cartesian_tree
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/cartesian_tree.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/cartesian_tree\n#line 1 \"algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> struct\
    \ CartesianTree {\n    int root = -1;\n    vector<int> left, right, parent;\n\
    \    explicit CartesianTree(const vector<T>& a) : left(a.size(), -1), right(left),\
    \ parent(left) {\n        for (int i = 0; i < (int)a.size(); i++) {\n        \
    \    int p = i - 1;\n            while (p >= 0 && a[p] > a[i]) {\n           \
    \     left[i] = p;\n                p = parent[p];\n            }\n          \
    \  if (left[i] >= 0) parent[left[i]] = i;\n            if (p >= 0) {\n       \
    \         right[p] = i;\n                parent[i] = p;\n            } else\n\
    \                root = i;\n        }\n    }\n};\n#line 3 \"library-checker-submitcode/cpp-from-py/data_structure/cartesian_tree.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N;\n    cin >> N;\n    vector<long long> a(N);\n    for (int i = 0; i\
    \ < N; i++) cin >> a[i];\n    CartesianTree<long long> tree(a);\n    vector<int>\
    \ parents = tree.parent;\n    parents[tree.root] = tree.root;\n    for (int i\
    \ = 0; i < N; i++) {\n        if (i) cout << ' ';\n        cout << parents[i];\n\
    \    }\n    cout << '\\n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/cartesian_tree\n#include \"algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N;\n    cin >> N;\n    vector<long long> a(N);\n    for (int i = 0; i\
    \ < N; i++) cin >> a[i];\n    CartesianTree<long long> tree(a);\n    vector<int>\
    \ parents = tree.parent;\n    parents[tree.root] = tree.root;\n    for (int i\
    \ = 0; i < N; i++) {\n        if (i) cout << ' ';\n        cout << parents[i];\n\
    \    }\n    cout << '\\n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/cartesian_tree.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/cartesian_tree.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/cartesian_tree.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/cartesian_tree.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/cartesian_tree.cpp
---
