---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/graph/TopologicalSort.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\nvector<int> TopologicalSort(int\
    \ N, const vector<vector<int>>& G) {\n    vector<int> sortedVertices, indegree(N\
    \ + 1, 0);\n    for (int v = 1; v <= N; v++)\n        for (int v2 : G[v])\n  \
    \          indegree[v2]++;\n    for (int v = 1; v <= N; v++)\n        if (indegree[v]\
    \ == 0) sortedVertices.push_back(v);\n    for (int i = 0; i < (int)sortedVertices.size();\
    \ ++i) {\n        for (int u : G[sortedVertices[i]])\n            if (--indegree[u]\
    \ == 0) sortedVertices.push_back(u);\n    }\n    if ((int)sortedVertices.size()\
    \ != N) return {};\n    return sortedVertices;\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\nvector<int> TopologicalSort(int\
    \ N, const vector<vector<int>>& G) {\n    vector<int> sortedVertices, indegree(N\
    \ + 1, 0);\n    for (int v = 1; v <= N; v++)\n        for (int v2 : G[v])\n  \
    \          indegree[v2]++;\n    for (int v = 1; v <= N; v++)\n        if (indegree[v]\
    \ == 0) sortedVertices.push_back(v);\n    for (int i = 0; i < (int)sortedVertices.size();\
    \ ++i) {\n        for (int u : G[sortedVertices[i]])\n            if (--indegree[u]\
    \ == 0) sortedVertices.push_back(u);\n    }\n    if ((int)sortedVertices.size()\
    \ != N) return {};\n    return sortedVertices;\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/TopologicalSort.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/TopologicalSort.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/TopologicalSort.cpp
- /library/algorithm_library/cpp-from-py/graph/TopologicalSort.cpp.html
title: algorithm_library/cpp-from-py/graph/TopologicalSort.cpp
---
