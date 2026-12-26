---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/minimum_spanning_tree.cpp
    title: library-checker-submitcode/cpp-from-py/graph/minimum_spanning_tree.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/unionfind.cpp
    title: library-checker-submitcode/cpp-from-py/graph/unionfind.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/graph/UnionFind.cpp\"\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\nstruct UnionFind {\n    int n;\n  \
    \  int component_count;\n    vector<int> p;\n\n    UnionFind(int n_) : n(n_),\
    \ component_count(n), p(n, -1) {}\n\n    int root(int x) {\n        int r = x;\n\
    \        while (p[r] >= 0)\n            r = p[r];\n        while (x != r) {\n\
    \            int next = p[x];\n            p[x] = r;\n            x = next;\n\
    \        }\n        return r;\n    }\n\n    int union_(int x, int y) {\n     \
    \   x = root(x);\n        y = root(y);\n        if (x == y) return x;\n      \
    \  if (p[x] > p[y]) swap(x, y);\n        p[x] += p[y];\n        p[y] = x;\n  \
    \      --component_count;\n        return x;\n    }\n\n    int size(int x) { return\
    \ -p[root(x)]; }\n    bool isSame(int x, int y) { return root(x) == root(y); }\n\
    \    vector<int> members(int x) {\n        int r = root(x);\n        vector<int>\
    \ res;\n        for (int i = 0; i < n; i++)\n            if (root(i) == r) res.push_back(i);\n\
    \        return res;\n    }\n    vector<int> roots() const {\n        vector<int>\
    \ res;\n        for (int i = 0; i < n; i++)\n            if (p[i] < 0) res.push_back(i);\n\
    \        return res;\n    }\n    int group_count() const { return component_count;\
    \ }\n    vector<vector<int>> all_group_members() {\n        vector<int> index(n,\
    \ -1);\n        vector<vector<int>> res;\n        for (int i = 0; i < n; i++)\
    \ {\n            int r = root(i);\n            if (index[r] < 0) {\n         \
    \       index[r] = res.size();\n                res.emplace_back();\n        \
    \    }\n            res[index[r]].push_back(i);\n        }\n        return res;\n\
    \    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\nstruct UnionFind {\n  \
    \  int n;\n    int component_count;\n    vector<int> p;\n\n    UnionFind(int n_)\
    \ : n(n_), component_count(n), p(n, -1) {}\n\n    int root(int x) {\n        int\
    \ r = x;\n        while (p[r] >= 0)\n            r = p[r];\n        while (x !=\
    \ r) {\n            int next = p[x];\n            p[x] = r;\n            x = next;\n\
    \        }\n        return r;\n    }\n\n    int union_(int x, int y) {\n     \
    \   x = root(x);\n        y = root(y);\n        if (x == y) return x;\n      \
    \  if (p[x] > p[y]) swap(x, y);\n        p[x] += p[y];\n        p[y] = x;\n  \
    \      --component_count;\n        return x;\n    }\n\n    int size(int x) { return\
    \ -p[root(x)]; }\n    bool isSame(int x, int y) { return root(x) == root(y); }\n\
    \    vector<int> members(int x) {\n        int r = root(x);\n        vector<int>\
    \ res;\n        for (int i = 0; i < n; i++)\n            if (root(i) == r) res.push_back(i);\n\
    \        return res;\n    }\n    vector<int> roots() const {\n        vector<int>\
    \ res;\n        for (int i = 0; i < n; i++)\n            if (p[i] < 0) res.push_back(i);\n\
    \        return res;\n    }\n    int group_count() const { return component_count;\
    \ }\n    vector<vector<int>> all_group_members() {\n        vector<int> index(n,\
    \ -1);\n        vector<vector<int>> res;\n        for (int i = 0; i < n; i++)\
    \ {\n            int r = root(i);\n            if (index[r] < 0) {\n         \
    \       index[r] = res.size();\n                res.emplace_back();\n        \
    \    }\n            res[index[r]].push_back(i);\n        }\n        return res;\n\
    \    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/UnionFind.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/graph/unionfind.cpp
  - library-checker-submitcode/cpp-from-py/graph/minimum_spanning_tree.cpp
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/UnionFind.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/UnionFind.cpp
- /library/algorithm_library/cpp-from-py/graph/UnionFind.cpp.html
title: algorithm_library/cpp-from-py/graph/UnionFind.cpp
---
