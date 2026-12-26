---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/UnionFind.cpp
    title: algorithm_library/cpp-from-py/graph/UnionFind.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/unionfind
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/unionfind.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/unionfind\n#line 1 \"algorithm_library/cpp-from-py/graph/UnionFind.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\nstruct UnionFind {\n    int\
    \ n;\n    int component_count;\n    vector<int> p;\n\n    UnionFind(int n_) :\
    \ n(n_), component_count(n), p(n, -1) {}\n\n    int root(int x) {\n        int\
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
    \    }\n};\n#line 3 \"library-checker-submitcode/cpp-from-py/graph/unionfind.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, Q;\n    cin >> N >> Q;\n    UnionFind uf(N);\n    for (int i = 0;\
    \ i < Q; i++) {\n        int t, u, v;\n        cin >> t >> u >> v;\n        if\
    \ (t == 0) {\n            uf.union_(u, v);\n        } else {\n            cout\
    \ << (uf.isSame(u, v) ? 1 : 0) << '\\n';\n        }\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/unionfind\n#include \"algorithm_library/cpp-from-py/graph/UnionFind.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, Q;\n    cin >> N >> Q;\n    UnionFind uf(N);\n    for (int i = 0;\
    \ i < Q; i++) {\n        int t, u, v;\n        cin >> t >> u >> v;\n        if\
    \ (t == 0) {\n            uf.union_(u, v);\n        } else {\n            cout\
    \ << (uf.isSame(u, v) ? 1 : 0) << '\\n';\n        }\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/UnionFind.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/unionfind.cpp
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/unionfind.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/unionfind.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/unionfind.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/unionfind.cpp
---
