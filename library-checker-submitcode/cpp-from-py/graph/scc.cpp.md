---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/CSR.cpp
    title: algorithm_library/cpp-from-py/graph/CSR.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/SCC.cpp
    title: algorithm_library/cpp-from-py/graph/SCC.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/scc
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/scc.cpp\"\n\
    // problem: https://judge.yosupo.jp/problem/scc\n#line 1 \"algorithm_library/cpp-from-py/graph/CSR.cpp\"\
    \n\n\n#include <bits/stdc++.h>\nusing namespace std;\n\npair<vector<int>, vector<int>>\
    \ csr(int N, const vector<pair<int, int>>& graphEdges) {\n    vector<int> start(N\
    \ + 1, 0), endList(graphEdges.size());\n    for (auto [u, v] : graphEdges)\n \
    \       start[u + 1]++;\n    for (int i = 1; i <= N; i++)\n        start[i] +=\
    \ start[i - 1];\n    vector<int> pointer = start;\n    for (auto [u, v] : graphEdges)\n\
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
    \ move(dag)};\n}\n#endif\n#line 3 \"library-checker-submitcode/cpp-from-py/graph/scc.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, M;\n    cin >> N >> M;\n    vector<pair<int, int>> edges(M);\n   \
    \ for (int i = 0; i < M; i++) {\n        cin >> edges[i].first >> edges[i].second;\n\
    \    }\n    auto [groups, dag] = scc_dag(N, edges);\n    cout << groups.size()\
    \ << '\\n';\n    for (const auto& group : groups) {\n        cout << group.size();\n\
    \        for (int v : group) {\n            cout << ' ' << v;\n        }\n   \
    \     cout << '\\n';\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/scc\n#include \"algorithm_library/cpp-from-py/graph/SCC.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, M;\n    cin >> N >> M;\n    vector<pair<int, int>> edges(M);\n   \
    \ for (int i = 0; i < M; i++) {\n        cin >> edges[i].first >> edges[i].second;\n\
    \    }\n    auto [groups, dag] = scc_dag(N, edges);\n    cout << groups.size()\
    \ << '\\n';\n    for (const auto& group : groups) {\n        cout << group.size();\n\
    \        for (int v : group) {\n            cout << ' ' << v;\n        }\n   \
    \     cout << '\\n';\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/SCC.cpp
  - algorithm_library/cpp-from-py/graph/CSR.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/scc.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/scc.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/scc.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/scc.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/scc.cpp
---
