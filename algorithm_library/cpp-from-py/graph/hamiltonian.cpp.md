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
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/graph/hamiltonian.cpp\"\n\
    #include <bits/stdc++.h>\nusing namespace std;\n\n// \u30C8\u30FC\u30CA\u30E1\u30F3\
    \u30C8\u306E\u30CF\u30DF\u30EB\u30C8\u30F3\u8DEF\u3002\u5404\u9802\u70B9\u3092\
    \u51FA\u8FBA\u306E\u5148\u304C\u6700\u521D\u306B\u73FE\u308C\u308B\u4F4D\u7F6E\
    \u306B\u633F\u5165\u3002\nvector<int> hamiltonian_path(const vector<vector<int>>&\
    \ g) {\n    vector<int> path, mark(g.size(), -1);\n    for (int v = 0; v < (int)g.size();\
    \ ++v) {\n        for (int u : g[v])\n            mark[u] = v;\n        auto it\
    \ = find_if(path.begin(), path.end(), [&](int u) { return mark[u] == v; });\n\
    \        path.insert(it, v);\n    }\n    return path;\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u30C8\u30FC\u30CA\u30E1\
    \u30F3\u30C8\u306E\u30CF\u30DF\u30EB\u30C8\u30F3\u8DEF\u3002\u5404\u9802\u70B9\
    \u3092\u51FA\u8FBA\u306E\u5148\u304C\u6700\u521D\u306B\u73FE\u308C\u308B\u4F4D\
    \u7F6E\u306B\u633F\u5165\u3002\nvector<int> hamiltonian_path(const vector<vector<int>>&\
    \ g) {\n    vector<int> path, mark(g.size(), -1);\n    for (int v = 0; v < (int)g.size();\
    \ ++v) {\n        for (int u : g[v])\n            mark[u] = v;\n        auto it\
    \ = find_if(path.begin(), path.end(), [&](int u) { return mark[u] == v; });\n\
    \        path.insert(it, v);\n    }\n    return path;\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/hamiltonian.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/hamiltonian.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/hamiltonian.cpp
- /library/algorithm_library/cpp-from-py/graph/hamiltonian.cpp.html
title: algorithm_library/cpp-from-py/graph/hamiltonian.cpp
---
