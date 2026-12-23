---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/cycle_detection_undirected.cpp
    title: library-checker-submitcode/cpp-from-py/graph/cycle_detection_undirected.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/graph/cycle_detect.cpp\"\n\
    #include <bits/stdc++.h>\nusing namespace std;\n\n// \u7121\u5411\u30B0\u30E9\u30D5\
    \u306E\u9589\u8DEF\u3092\u9802\u70B9\u5217\u30FB\u8FBA ID \u5217\u3067\u8FD4\u3059\
    \u3002\u81EA\u5DF1\u30EB\u30FC\u30D7\u3001\u591A\u91CD\u8FBA\u306B\u5BFE\u5FDC\
    \u3002\npair<vector<int>, vector<int>> cycle_detect(int n, const vector<pair<int,\
    \ int>>& edges) {\n    vector<vector<pair<int, int>>> g(n);\n    for (int i =\
    \ 0; i < (int)edges.size(); i++) {\n        auto [u, v] = edges[i];\n        g[u].emplace_back(v,\
    \ i);\n        g[v].emplace_back(u, i);\n    }\n    vector<int> pos(n, -1);\n\
    \    for (int r = 0; r < n; r++) {\n        if (pos[r] != -1) continue;\n    \
    \    vector<int> vs{r}, es{-1};\n        pos[r] = 0;\n        while (!vs.empty())\
    \ {\n            int v = vs.back();\n            if (g[v].empty()) {\n       \
    \         pos[v] = -2;\n                vs.pop_back();\n                es.pop_back();\n\
    \                continue;\n            }\n            auto [u, i] = g[v].back();\n\
    \            g[v].pop_back();\n            if (i == es.back()) continue;\n   \
    \         if (pos[u] >= 0) {\n                es.push_back(i);\n             \
    \   return {vector<int>(vs.begin() + pos[u], vs.end()),\n                    \
    \    vector<int>(es.begin() + pos[u] + 1, es.end())};\n            }\n       \
    \     if (pos[u] == -1) {\n                pos[u] = vs.size();\n             \
    \   vs.push_back(u);\n                es.push_back(i);\n            }\n      \
    \  }\n    }\n    return {};\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u7121\u5411\u30B0\u30E9\
    \u30D5\u306E\u9589\u8DEF\u3092\u9802\u70B9\u5217\u30FB\u8FBA ID \u5217\u3067\u8FD4\
    \u3059\u3002\u81EA\u5DF1\u30EB\u30FC\u30D7\u3001\u591A\u91CD\u8FBA\u306B\u5BFE\
    \u5FDC\u3002\npair<vector<int>, vector<int>> cycle_detect(int n, const vector<pair<int,\
    \ int>>& edges) {\n    vector<vector<pair<int, int>>> g(n);\n    for (int i =\
    \ 0; i < (int)edges.size(); i++) {\n        auto [u, v] = edges[i];\n        g[u].emplace_back(v,\
    \ i);\n        g[v].emplace_back(u, i);\n    }\n    vector<int> pos(n, -1);\n\
    \    for (int r = 0; r < n; r++) {\n        if (pos[r] != -1) continue;\n    \
    \    vector<int> vs{r}, es{-1};\n        pos[r] = 0;\n        while (!vs.empty())\
    \ {\n            int v = vs.back();\n            if (g[v].empty()) {\n       \
    \         pos[v] = -2;\n                vs.pop_back();\n                es.pop_back();\n\
    \                continue;\n            }\n            auto [u, i] = g[v].back();\n\
    \            g[v].pop_back();\n            if (i == es.back()) continue;\n   \
    \         if (pos[u] >= 0) {\n                es.push_back(i);\n             \
    \   return {vector<int>(vs.begin() + pos[u], vs.end()),\n                    \
    \    vector<int>(es.begin() + pos[u] + 1, es.end())};\n            }\n       \
    \     if (pos[u] == -1) {\n                pos[u] = vs.size();\n             \
    \   vs.push_back(u);\n                es.push_back(i);\n            }\n      \
    \  }\n    }\n    return {};\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/cycle_detect.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/graph/cycle_detection_undirected.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/cycle_detect.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/cycle_detect.cpp
- /library/algorithm_library/cpp-from-py/graph/cycle_detect.cpp.html
title: algorithm_library/cpp-from-py/graph/cycle_detect.cpp
---
