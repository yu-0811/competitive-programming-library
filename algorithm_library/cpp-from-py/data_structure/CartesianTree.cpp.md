---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/cartesian_tree.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/cartesian_tree.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> struct\
    \ CartesianTree {\n    int root = -1;\n    vector<int> left, right, parent;\n\
    \    explicit CartesianTree(const vector<T>& a) : left(a.size(), -1), right(left),\
    \ parent(left) {\n        for (int i = 0; i < (int)a.size(); i++) {\n        \
    \    int p = i - 1;\n            while (p >= 0 && a[p] > a[i]) {\n           \
    \     left[i] = p;\n                p = parent[p];\n            }\n          \
    \  if (left[i] >= 0) parent[left[i]] = i;\n            if (p >= 0) {\n       \
    \         right[p] = i;\n                parent[i] = p;\n            } else\n\
    \                root = i;\n        }\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> struct\
    \ CartesianTree {\n    int root = -1;\n    vector<int> left, right, parent;\n\
    \    explicit CartesianTree(const vector<T>& a) : left(a.size(), -1), right(left),\
    \ parent(left) {\n        for (int i = 0; i < (int)a.size(); i++) {\n        \
    \    int p = i - 1;\n            while (p >= 0 && a[p] > a[i]) {\n           \
    \     left[i] = p;\n                p = parent[p];\n            }\n          \
    \  if (left[i] >= 0) parent[left[i]] = i;\n            if (p >= 0) {\n       \
    \         right[p] = i;\n                parent[i] = p;\n            } else\n\
    \                root = i;\n        }\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/data_structure/cartesian_tree.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp
- /library/algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp.html
title: algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp
---
