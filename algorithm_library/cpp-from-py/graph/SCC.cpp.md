---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/CSR.cpp
    title: algorithm_library/cpp-from-py/graph/CSR.cpp
  _extendedRequiredBy:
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
    };\n\n\n#line 2 \"algorithm_library/cpp-from-py/graph/SCC.cpp\"\n#ifndef CPP_FROM_PY_SCC\n\
    #define CPP_FROM_PY_SCC\n// \u53CD\u5FA9 DFS\u3002pos \u306F\u63A2\u7D22\u4E2D\
    \u306A\u3089 active \u3067\u306E\u4F4D\u7F6E\u3001\u78BA\u5B9A\u3057\u305F\u3089\
    \ n \u4EE5\u4E0A\u306E\u6210\u5206\u756A\u53F7\u3002\npair<vector<vector<int>>,\
    \ vector<vector<int>>> scc_dag(int n, const vector<pair<int, int>>& edges) {\n\
    \    auto [start, to] = csr(n, edges);\n    vector<int> pos(n, -1), active, roots,\
    \ st;\n    vector<vector<int>> groups;\n    for (int r = 0; r < n; r++) {\n  \
    \      if (pos[r] != -1) continue;\n        st.push_back(r);\n        while (!st.empty())\
    \ {\n            int v = st.back();\n            st.pop_back();\n            if\
    \ (v < 0) {\n                v = ~v;\n                if (roots.back() != pos[v])\
    \ continue;\n                int i = roots.back();\n                roots.pop_back();\n\
    \                groups.emplace_back(active.begin() + i, active.end());\n    \
    \            active.resize(i);\n                for (int u : groups.back())\n\
    \                    pos[u] = n + groups.size() - 1;\n            } else if (pos[v]\
    \ < 0) {\n                pos[v] = active.size();\n                active.push_back(v);\n\
    \                roots.push_back(pos[v]);\n                st.push_back(~v);\n\
    \                st.insert(st.end(), to.begin() + start[v], to.begin() + start[v\
    \ + 1]);\n            } else {\n                while (roots.back() > pos[v])\n\
    \                    roots.pop_back();\n            }\n        }\n    }\n    reverse(groups.begin(),\
    \ groups.end());\n    vector<vector<int>> dag(groups.size());\n    int last =\
    \ n + int(groups.size()) - 1;\n    for (auto [u, v] : edges)\n        if (pos[u]\
    \ != pos[v]) dag[last - pos[u]].push_back(last - pos[v]);\n    return {move(groups),\
    \ move(dag)};\n}\n#endif\n"
  code: "#include \"CSR.cpp\"\n#ifndef CPP_FROM_PY_SCC\n#define CPP_FROM_PY_SCC\n\
    // \u53CD\u5FA9 DFS\u3002pos \u306F\u63A2\u7D22\u4E2D\u306A\u3089 active \u3067\
    \u306E\u4F4D\u7F6E\u3001\u78BA\u5B9A\u3057\u305F\u3089 n \u4EE5\u4E0A\u306E\u6210\
    \u5206\u756A\u53F7\u3002\npair<vector<vector<int>>, vector<vector<int>>> scc_dag(int\
    \ n, const vector<pair<int, int>>& edges) {\n    auto [start, to] = csr(n, edges);\n\
    \    vector<int> pos(n, -1), active, roots, st;\n    vector<vector<int>> groups;\n\
    \    for (int r = 0; r < n; r++) {\n        if (pos[r] != -1) continue;\n    \
    \    st.push_back(r);\n        while (!st.empty()) {\n            int v = st.back();\n\
    \            st.pop_back();\n            if (v < 0) {\n                v = ~v;\n\
    \                if (roots.back() != pos[v]) continue;\n                int i\
    \ = roots.back();\n                roots.pop_back();\n                groups.emplace_back(active.begin()\
    \ + i, active.end());\n                active.resize(i);\n                for\
    \ (int u : groups.back())\n                    pos[u] = n + groups.size() - 1;\n\
    \            } else if (pos[v] < 0) {\n                pos[v] = active.size();\n\
    \                active.push_back(v);\n                roots.push_back(pos[v]);\n\
    \                st.push_back(~v);\n                st.insert(st.end(), to.begin()\
    \ + start[v], to.begin() + start[v + 1]);\n            } else {\n            \
    \    while (roots.back() > pos[v])\n                    roots.pop_back();\n  \
    \          }\n        }\n    }\n    reverse(groups.begin(), groups.end());\n \
    \   vector<vector<int>> dag(groups.size());\n    int last = n + int(groups.size())\
    \ - 1;\n    for (auto [u, v] : edges)\n        if (pos[u] != pos[v]) dag[last\
    \ - pos[u]].push_back(last - pos[v]);\n    return {move(groups), move(dag)};\n\
    }\n#endif\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/CSR.cpp
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/SCC.cpp
  requiredBy:
  - algorithm_library/cpp-from-py/techniques/2-SAT.cpp
  - library-checker-submitcode/cpp-from-py/techniques/two_sat.cpp
  - library-checker-submitcode/cpp-from-py/graph/scc.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/SCC.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/SCC.cpp
- /library/algorithm_library/cpp-from-py/graph/SCC.cpp.html
title: algorithm_library/cpp-from-py/graph/SCC.cpp
---
