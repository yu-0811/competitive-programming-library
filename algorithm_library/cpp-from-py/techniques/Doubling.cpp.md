---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
    title: library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/techniques/Doubling.cpp\"\n\
    #include <bits/stdc++.h>\nusing namespace std;\n\nvector<vector<int>> doubling(const\
    \ vector<int>& nxt, unsigned long long max_steps) {\n    vector<vector<int>> dp{nxt};\n\
    \    for (max_steps >>= 1; max_steps; max_steps >>= 1) {\n        const auto&\
    \ prev = dp.back();\n        vector<int> row;\n        row.reserve(nxt.size());\n\
    \        for (int u : prev)\n            row.push_back(prev[u]);\n        dp.push_back(move(row));\n\
    \    }\n    return dp;\n}\nint query(const vector<vector<int>>& dp, int j, unsigned\
    \ long long k) {\n    for (; k; k &= k - 1)\n        j = dp[__builtin_ctzll(k)][j];\n\
    \    return j;\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\nvector<vector<int>> doubling(const\
    \ vector<int>& nxt, unsigned long long max_steps) {\n    vector<vector<int>> dp{nxt};\n\
    \    for (max_steps >>= 1; max_steps; max_steps >>= 1) {\n        const auto&\
    \ prev = dp.back();\n        vector<int> row;\n        row.reserve(nxt.size());\n\
    \        for (int u : prev)\n            row.push_back(prev[u]);\n        dp.push_back(move(row));\n\
    \    }\n    return dp;\n}\nint query(const vector<vector<int>>& dp, int j, unsigned\
    \ long long k) {\n    for (; k; k &= k - 1)\n        j = dp[__builtin_ctzll(k)][j];\n\
    \    return j;\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/techniques/Doubling.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/graph/jump_on_tree.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/techniques/Doubling.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/techniques/Doubling.cpp
- /library/algorithm_library/cpp-from-py/techniques/Doubling.cpp.html
title: algorithm_library/cpp-from-py/techniques/Doubling.cpp
---
