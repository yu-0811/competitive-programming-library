---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_euler_tour.cpp
    title: library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_euler_tour.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u90E8\u5206\u6728 v \u306F\
    \u884C\u304D\u304C\u3051\u9806\u306E [tin[v],tout[v])\u3002\ntuple<vector<int>,\
    \ vector<int>, vector<int>> euler_tour(const vector<vector<int>>& g, int r = 0)\
    \ {\n    vector<int> tin(g.size(), -1), tout(g.size(), -1), ord, st{r};\n    while\
    \ (!st.empty()) {\n        int v = st.back();\n        st.pop_back();\n      \
    \  if (v < 0) {\n            tout[~v] = ord.size();\n            continue;\n \
    \       }\n        tin[v] = ord.size();\n        ord.push_back(v);\n        st.push_back(~v);\n\
    \        for (int u : g[v])\n            if (tin[u] < 0) st.push_back(u);\n  \
    \  }\n    return {move(tin), move(tout), move(ord)};\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u90E8\u5206\u6728 v\
    \ \u306F\u884C\u304D\u304C\u3051\u9806\u306E [tin[v],tout[v])\u3002\ntuple<vector<int>,\
    \ vector<int>, vector<int>> euler_tour(const vector<vector<int>>& g, int r = 0)\
    \ {\n    vector<int> tin(g.size(), -1), tout(g.size(), -1), ord, st{r};\n    while\
    \ (!st.empty()) {\n        int v = st.back();\n        st.pop_back();\n      \
    \  if (v < 0) {\n            tout[~v] = ord.size();\n            continue;\n \
    \       }\n        tin[v] = ord.size();\n        ord.push_back(v);\n        st.push_back(~v);\n\
    \        for (int u : g[v])\n            if (tin[u] < 0) st.push_back(u);\n  \
    \  }\n    return {move(tin), move(tout), move(ord)};\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/graph/vertex_add_subtree_sum_euler_tour.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp
- /library/algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp.html
title: algorithm_library/cpp-from-py/graph/EulerTourOrder.cpp
---
