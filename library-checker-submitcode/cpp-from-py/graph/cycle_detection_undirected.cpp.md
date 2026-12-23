---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/cycle_detect.cpp
    title: algorithm_library/cpp-from-py/graph/cycle_detect.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/cycle_detection_undirected
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/cycle_detection_undirected.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/cycle_detection_undirected\n#line\
    \ 1 \"algorithm_library/cpp-from-py/graph/cycle_detect.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\n// \u7121\u5411\u30B0\u30E9\u30D5\u306E\u9589\u8DEF\u3092\
    \u9802\u70B9\u5217\u30FB\u8FBA ID \u5217\u3067\u8FD4\u3059\u3002\u81EA\u5DF1\u30EB\
    \u30FC\u30D7\u3001\u591A\u91CD\u8FBA\u306B\u5BFE\u5FDC\u3002\npair<vector<int>,\
    \ vector<int>> cycle_detect(int n, const vector<pair<int, int>>& edges) {\n  \
    \  vector<vector<pair<int, int>>> g(n);\n    for (int i = 0; i < (int)edges.size();\
    \ i++) {\n        auto [u, v] = edges[i];\n        g[u].emplace_back(v, i);\n\
    \        g[v].emplace_back(u, i);\n    }\n    vector<int> pos(n, -1);\n    for\
    \ (int r = 0; r < n; r++) {\n        if (pos[r] != -1) continue;\n        vector<int>\
    \ vs{r}, es{-1};\n        pos[r] = 0;\n        while (!vs.empty()) {\n       \
    \     int v = vs.back();\n            if (g[v].empty()) {\n                pos[v]\
    \ = -2;\n                vs.pop_back();\n                es.pop_back();\n    \
    \            continue;\n            }\n            auto [u, i] = g[v].back();\n\
    \            g[v].pop_back();\n            if (i == es.back()) continue;\n   \
    \         if (pos[u] >= 0) {\n                es.push_back(i);\n             \
    \   return {vector<int>(vs.begin() + pos[u], vs.end()),\n                    \
    \    vector<int>(es.begin() + pos[u] + 1, es.end())};\n            }\n       \
    \     if (pos[u] == -1) {\n                pos[u] = vs.size();\n             \
    \   vs.push_back(u);\n                es.push_back(i);\n            }\n      \
    \  }\n    }\n    return {};\n}\n#line 3 \"library-checker-submitcode/cpp-from-py/graph/cycle_detection_undirected.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, M;\n    cin >> N >> M;\n    vector<pair<int, int>> edges(M);\n   \
    \ for (int i = 0; i < M; i++) {\n        cin >> edges[i].first >> edges[i].second;\n\
    \    }\n    auto [vertices, edge_ids] = cycle_detect(N, edges);\n    if (vertices.empty())\
    \ {\n        cout << -1 << '\\n';\n        return 0;\n    }\n    cout << vertices.size()\
    \ << '\\n';\n    for (int i = 0; i < (int)vertices.size(); i++) {\n        if\
    \ (i) cout << ' ';\n        cout << vertices[i];\n    }\n    cout << '\\n';\n\
    \    for (int i = 0; i < (int)edge_ids.size(); i++) {\n        if (i) cout <<\
    \ ' ';\n        cout << edge_ids[i];\n    }\n    cout << '\\n';\n    return 0;\n\
    }\n"
  code: "// problem: https://judge.yosupo.jp/problem/cycle_detection_undirected\n\
    #include \"algorithm_library/cpp-from-py/graph/cycle_detect.cpp\"\n\nint main()\
    \ {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n    int N, M;\n\
    \    cin >> N >> M;\n    vector<pair<int, int>> edges(M);\n    for (int i = 0;\
    \ i < M; i++) {\n        cin >> edges[i].first >> edges[i].second;\n    }\n  \
    \  auto [vertices, edge_ids] = cycle_detect(N, edges);\n    if (vertices.empty())\
    \ {\n        cout << -1 << '\\n';\n        return 0;\n    }\n    cout << vertices.size()\
    \ << '\\n';\n    for (int i = 0; i < (int)vertices.size(); i++) {\n        if\
    \ (i) cout << ' ';\n        cout << vertices[i];\n    }\n    cout << '\\n';\n\
    \    for (int i = 0; i < (int)edge_ids.size(); i++) {\n        if (i) cout <<\
    \ ' ';\n        cout << edge_ids[i];\n    }\n    cout << '\\n';\n    return 0;\n\
    }\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/cycle_detect.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/cycle_detection_undirected.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/cycle_detection_undirected.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/cycle_detection_undirected.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/cycle_detection_undirected.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/cycle_detection_undirected.cpp
---
