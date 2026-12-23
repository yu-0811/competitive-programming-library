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
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/techniques/2Dimos.cpp\"\n\
    #include <bits/stdc++.h>\nusing namespace std;\n\n// \u53F3\u4E0B\u3092\u542B\u3080\
    \u9589\u533A\u9593\u306B\u52A0\u7B97\u3059\u308B\u3002\nstruct imos {\n    vector<vector<long\
    \ long>> grid;\n    imos(int h, int w) : grid(h, vector<long long>(w)) {}\n  \
    \  void add(int i, int j, int u, int v, long long x) {\n        int h = grid.size(),\
    \ w = grid[0].size();\n        assert(0 <= i && i <= u && u < h && 0 <= j && j\
    \ <= v && v < w);\n        grid[i][j] += x;\n        if (++u < h) grid[u][j] -=\
    \ x;\n        if (++v < w) grid[i][v] -= x;\n        if (u < h && v < w) grid[u][v]\
    \ += x;\n    }\n    const vector<vector<long long>>& cross_accumulate() {\n  \
    \      for (int i = 0; i < (int)grid.size(); ++i) {\n            long long total\
    \ = 0;\n            for (int j = 0; j < (int)grid[i].size(); ++j) {\n        \
    \        total += grid[i][j];\n                grid[i][j] = total + (i ? grid[i\
    \ - 1][j] : 0);\n            }\n        }\n        return grid;\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u53F3\u4E0B\u3092\u542B\
    \u3080\u9589\u533A\u9593\u306B\u52A0\u7B97\u3059\u308B\u3002\nstruct imos {\n\
    \    vector<vector<long long>> grid;\n    imos(int h, int w) : grid(h, vector<long\
    \ long>(w)) {}\n    void add(int i, int j, int u, int v, long long x) {\n    \
    \    int h = grid.size(), w = grid[0].size();\n        assert(0 <= i && i <= u\
    \ && u < h && 0 <= j && j <= v && v < w);\n        grid[i][j] += x;\n        if\
    \ (++u < h) grid[u][j] -= x;\n        if (++v < w) grid[i][v] -= x;\n        if\
    \ (u < h && v < w) grid[u][v] += x;\n    }\n    const vector<vector<long long>>&\
    \ cross_accumulate() {\n        for (int i = 0; i < (int)grid.size(); ++i) {\n\
    \            long long total = 0;\n            for (int j = 0; j < (int)grid[i].size();\
    \ ++j) {\n                total += grid[i][j];\n                grid[i][j] = total\
    \ + (i ? grid[i - 1][j] : 0);\n            }\n        }\n        return grid;\n\
    \    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/techniques/2Dimos.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/techniques/2Dimos.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/techniques/2Dimos.cpp
- /library/algorithm_library/cpp-from-py/techniques/2Dimos.cpp.html
title: algorithm_library/cpp-from-py/techniques/2Dimos.cpp
---
