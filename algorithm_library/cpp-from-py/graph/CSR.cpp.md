---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/SCC.cpp
    title: algorithm_library/cpp-from-py/graph/SCC.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/techniques/2-SAT.cpp
    title: algorithm_library/cpp-from-py/techniques/2-SAT.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/scc.cpp
    title: library-checker-submitcode/cpp-from-py/graph/scc.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/techniques/two_sat.cpp
    title: library-checker-submitcode/cpp-from-py/techniques/two_sat.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/graph/CSR.cpp\"\n\n\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\npair<vector<int>, vector<int>> csr(int\
    \ N, const vector<pair<int, int>>& graphEdges) {\n    vector<int> start(N + 1,\
    \ 0), endList(graphEdges.size());\n    for (auto [u, v] : graphEdges)\n      \
    \  start[u + 1]++;\n    for (int i = 1; i <= N; i++)\n        start[i] += start[i\
    \ - 1];\n    vector<int> pointer = start;\n    for (auto [u, v] : graphEdges)\n\
    \        endList[pointer[u]++] = v;\n    return {start, endList};\n}\n\ntemplate\
    \ <class Cost = long long> struct Graph {\n    int N, M;\n    vector<int> start;\n\
    \    vector<tuple<int, int, optional<Cost>>> buf;\n    vector<pair<int, optional<Cost>>>\
    \ endList;\n\n    Graph(int n, int m) : N(n + 1), M(m), start(N + 1, 0), endList(m)\
    \ {}\n\n    void add_edge(int u, int v, optional<Cost> cost = nullopt) {\n   \
    \     buf.emplace_back(u, v, cost);\n        if ((int)buf.size() == M) build();\n\
    \    }\n\n    void build() {\n        fill(start.begin(), start.end(), 0);\n \
    \       for (auto& e : buf)\n            ++start[get<0>(e)];\n        partial_sum(start.begin(),\
    \ start.end(), start.begin());\n        for (auto [u, v, c] : buf) {\n       \
    \     start[u]--;\n            endList[start[u]] = {v, c};\n        }\n    }\n\
    \n    vector<pair<int, optional<Cost>>> get_edges(int u) const {\n        return\
    \ vector<pair<int, optional<Cost>>>(endList.begin() + start[u],\n            \
    \                                     endList.begin() + start[u + 1]);\n    }\n\
    };\n\n\n"
  code: "#ifndef CPP_FROM_PY_CSR\n#define CPP_FROM_PY_CSR\n#include <bits/stdc++.h>\n\
    using namespace std;\n\npair<vector<int>, vector<int>> csr(int N, const vector<pair<int,\
    \ int>>& graphEdges) {\n    vector<int> start(N + 1, 0), endList(graphEdges.size());\n\
    \    for (auto [u, v] : graphEdges)\n        start[u + 1]++;\n    for (int i =\
    \ 1; i <= N; i++)\n        start[i] += start[i - 1];\n    vector<int> pointer\
    \ = start;\n    for (auto [u, v] : graphEdges)\n        endList[pointer[u]++]\
    \ = v;\n    return {start, endList};\n}\n\ntemplate <class Cost = long long> struct\
    \ Graph {\n    int N, M;\n    vector<int> start;\n    vector<tuple<int, int, optional<Cost>>>\
    \ buf;\n    vector<pair<int, optional<Cost>>> endList;\n\n    Graph(int n, int\
    \ m) : N(n + 1), M(m), start(N + 1, 0), endList(m) {}\n\n    void add_edge(int\
    \ u, int v, optional<Cost> cost = nullopt) {\n        buf.emplace_back(u, v, cost);\n\
    \        if ((int)buf.size() == M) build();\n    }\n\n    void build() {\n   \
    \     fill(start.begin(), start.end(), 0);\n        for (auto& e : buf)\n    \
    \        ++start[get<0>(e)];\n        partial_sum(start.begin(), start.end(),\
    \ start.begin());\n        for (auto [u, v, c] : buf) {\n            start[u]--;\n\
    \            endList[start[u]] = {v, c};\n        }\n    }\n\n    vector<pair<int,\
    \ optional<Cost>>> get_edges(int u) const {\n        return vector<pair<int, optional<Cost>>>(endList.begin()\
    \ + start[u],\n                                                 endList.begin()\
    \ + start[u + 1]);\n    }\n};\n\n#endif\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/CSR.cpp
  requiredBy:
  - algorithm_library/cpp-from-py/techniques/2-SAT.cpp
  - algorithm_library/cpp-from-py/graph/SCC.cpp
  - library-checker-submitcode/cpp-from-py/techniques/two_sat.cpp
  - library-checker-submitcode/cpp-from-py/graph/scc.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/CSR.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/CSR.cpp
- /library/algorithm_library/cpp-from-py/graph/CSR.cpp.html
title: algorithm_library/cpp-from-py/graph/CSR.cpp
---
