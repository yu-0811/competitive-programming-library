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
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/graph/functional_graph.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u51FA\u6B21\u6570\u304C\
    \u3059\u3079\u3066 1 \u306E\u6709\u5411\u30B0\u30E9\u30D5\u306E\u9589\u8DEF\u3092\
    \ O(n) \u3067\u5217\u6319\u3002\u59CB\u70B9\u306F\u672B\u5C3E\u306B\u91CD\u306D\
    \u306A\u3044\u3002\nvector<vector<int>> functional_graph_cycles(const vector<vector<int>>&\
    \ g) {\n    vector<int> seen(g.size(), -1);\n    vector<vector<int>> cycles;\n\
    \    for (int s = 0; s < (int)g.size(); s++) {\n        if (seen[s] >= 0) continue;\n\
    \        int v = s;\n        while (seen[v] < 0) {\n            seen[v] = s;\n\
    \            v = g[v][0];\n        }\n        if (seen[v] != s) continue;\n  \
    \      auto& cycle = cycles.emplace_back();\n        int u = v;\n        do {\n\
    \            cycle.push_back(u);\n            u = g[u][0];\n        } while (u\
    \ != v);\n    }\n    return cycles;\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u51FA\u6B21\u6570\u304C\
    \u3059\u3079\u3066 1 \u306E\u6709\u5411\u30B0\u30E9\u30D5\u306E\u9589\u8DEF\u3092\
    \ O(n) \u3067\u5217\u6319\u3002\u59CB\u70B9\u306F\u672B\u5C3E\u306B\u91CD\u306D\
    \u306A\u3044\u3002\nvector<vector<int>> functional_graph_cycles(const vector<vector<int>>&\
    \ g) {\n    vector<int> seen(g.size(), -1);\n    vector<vector<int>> cycles;\n\
    \    for (int s = 0; s < (int)g.size(); s++) {\n        if (seen[s] >= 0) continue;\n\
    \        int v = s;\n        while (seen[v] < 0) {\n            seen[v] = s;\n\
    \            v = g[v][0];\n        }\n        if (seen[v] != s) continue;\n  \
    \      auto& cycle = cycles.emplace_back();\n        int u = v;\n        do {\n\
    \            cycle.push_back(u);\n            u = g[u][0];\n        } while (u\
    \ != v);\n    }\n    return cycles;\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/functional_graph.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/functional_graph.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/functional_graph.cpp
- /library/algorithm_library/cpp-from-py/graph/functional_graph.cpp.html
title: algorithm_library/cpp-from-py/graph/functional_graph.cpp
---
