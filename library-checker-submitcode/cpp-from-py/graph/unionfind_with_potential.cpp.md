---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/PotentialUnionFind.cpp
    title: algorithm_library/cpp-from-py/graph/PotentialUnionFind.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/unionfind_with_potential
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/unionfind_with_potential.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/unionfind_with_potential\n#line\
    \ 1 \"algorithm_library/cpp-from-py/graph/PotentialUnionFind.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\nstruct PotentialUnionFind {\n    int N;\n    vector<int>\
    \ parents;\n    vector<long long> potential;\n    vector<bool> inconsistent;\n\
    \    const long long inf = (long long)1e18;\n\n    PotentialUnionFind(int N_)\n\
    \        : N(N_), parents(N + 1, -1), potential(N + 1, 0), inconsistent(N + 1,\
    \ false) {}\n\n    int root(int x) {\n        int r = x;\n        long long total\
    \ = 0;\n        while (parents[r] >= 0) {\n            total += potential[r];\n\
    \            r = parents[r];\n        }\n        while (x != r) {\n          \
    \  int next = parents[x];\n            parents[x] = r;\n            auto old =\
    \ potential[x];\n            potential[x] = total;\n            total -= old;\n\
    \            x = next;\n        }\n        return r;\n    }\n\n    long long dist(int\
    \ x, int y) {\n        int rx = root(x), ry = root(y);\n        if (rx == ry)\
    \ return potential[y] - potential[x];\n        return inf;\n    }\n\n    bool\
    \ union_(int x, int y, long long w) {\n        int rx = root(x), ry = root(y);\n\
    \        if (rx == ry) {\n            if (potential[y] - potential[x] != w) inconsistent[rx]\
    \ = true;\n            return potential[y] - potential[x] == w;\n        }\n \
    \       inconsistent[rx] = inconsistent[ry] = inconsistent[rx] || inconsistent[ry];\n\
    \        if (parents[ry] > parents[rx]) {\n            parents[rx] += parents[ry];\n\
    \            potential[ry] = potential[x] + w - potential[y];\n            parents[ry]\
    \ = rx;\n        } else {\n            parents[ry] += parents[rx];\n         \
    \   potential[rx] = potential[y] - w - potential[x];\n            parents[rx]\
    \ = ry;\n        }\n        return true;\n    }\n\n    int size(int x) { return\
    \ -parents[root(x)]; }\n    bool isSame(int x, int y) { return root(x) == root(y);\
    \ }\n    vector<int> members(int x) {\n        int r = root(x);\n        vector<int>\
    \ res;\n        for (int i = 1; i <= N; i++)\n            if (root(i) == r) res.push_back(i);\n\
    \        return res;\n    }\n    vector<int> roots() {\n        vector<int> res;\n\
    \        for (int i = 0; i <= N; i++)\n            if (parents[i] < 0) res.push_back(i);\n\
    \        return res;\n    }\n    int group_count() { return (int)roots().size();\
    \ }\n};\n#line 3 \"library-checker-submitcode/cpp-from-py/graph/unionfind_with_potential.cpp\"\
    \n\nconstexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N, Q;\n    cin >> N >> Q;\n    PotentialUnionFind\
    \ uf(N);\n    for (int i = 0; i < Q; i++) {\n        int t, u, v;\n        cin\
    \ >> t >> u >> v;\n        // Library Checker asks for a[u] - a[v]; dist(x, y)\
    \ returns a[y] - a[x].\n        long long distance = uf.dist(v, u);\n        if\
    \ (t == 0) {\n            long long x;\n            cin >> x;\n            if\
    \ (distance == uf.inf) {\n                uf.union_(v, u, x);\n              \
    \  cout << 1 << '\\n';\n            } else {\n                long long d = distance\
    \ % MOD;\n                if (d < 0) d += MOD;\n                cout << (d ==\
    \ x ? 1 : 0) << '\\n';\n            }\n        } else {\n            if (distance\
    \ == uf.inf) {\n                cout << -1 << '\\n';\n            } else {\n \
    \               long long d = distance % MOD;\n                if (d < 0) d +=\
    \ MOD;\n                cout << d << '\\n';\n            }\n        }\n    }\n\
    \    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/unionfind_with_potential\n#include\
    \ \"algorithm_library/cpp-from-py/graph/PotentialUnionFind.cpp\"\n\nconstexpr\
    \ long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N, Q;\n    cin >> N >> Q;\n    PotentialUnionFind\
    \ uf(N);\n    for (int i = 0; i < Q; i++) {\n        int t, u, v;\n        cin\
    \ >> t >> u >> v;\n        // Library Checker asks for a[u] - a[v]; dist(x, y)\
    \ returns a[y] - a[x].\n        long long distance = uf.dist(v, u);\n        if\
    \ (t == 0) {\n            long long x;\n            cin >> x;\n            if\
    \ (distance == uf.inf) {\n                uf.union_(v, u, x);\n              \
    \  cout << 1 << '\\n';\n            } else {\n                long long d = distance\
    \ % MOD;\n                if (d < 0) d += MOD;\n                cout << (d ==\
    \ x ? 1 : 0) << '\\n';\n            }\n        } else {\n            if (distance\
    \ == uf.inf) {\n                cout << -1 << '\\n';\n            } else {\n \
    \               long long d = distance % MOD;\n                if (d < 0) d +=\
    \ MOD;\n                cout << d << '\\n';\n            }\n        }\n    }\n\
    \    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/PotentialUnionFind.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/unionfind_with_potential.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/unionfind_with_potential.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/unionfind_with_potential.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/unionfind_with_potential.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/unionfind_with_potential.cpp
---
