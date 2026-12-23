---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/graph/assignment.cpp
    title: library-checker-submitcode/cpp-from-py/graph/assignment.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/graph/hungarian.cpp\"\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\n// \u6B63\u65B9\u8CBB\u7528\u884C\u5217\
    \u306B\u5BFE\u3057\u6700\u5C0F\u8CBB\u7528\u3068\u5404\u884C\u306B\u5272\u308A\
    \u5F53\u3066\u305F\u5217\u756A\u53F7\u3092\u8FD4\u3059\u3002O(n^3)\u3002\npair<long\
    \ long, vector<int>> hungarian(const vector<vector<long long>>& a) {\n    int\
    \ n = a.size();\n    vector<__int128_t> v(n), dist(n);\n    vector<int> p(n, -1),\
    \ prev(n), ans(n);\n    for (int j = 0; j < n; j++) {\n        v[j] = a[0][j];\n\
    \        for (auto& row : a)\n            v[j] = min<__int128_t>(v[j], row[j]);\n\
    \    }\n    for (int s = 0; s < n; s++) {\n        vector<bool> used(n);\n   \
    \     fill(prev.begin(), prev.end(), -1);\n        for (int j = 0; j < n; j++)\n\
    \            dist[j] = a[s][j] - v[j];\n        int j = min_element(dist.begin(),\
    \ dist.end()) - dist.begin();\n        while (p[j] >= 0) {\n            used[j]\
    \ = true;\n            auto& row = a[p[j]];\n            auto shift = dist[j]\
    \ - row[j] + v[j];\n            int next = -1;\n            for (int k = 0; k\
    \ < n; k++)\n                if (!used[k]) {\n                    auto x = row[k]\
    \ - v[k] + shift;\n                    if (x < dist[k]) {\n                  \
    \      dist[k] = x;\n                        prev[k] = j;\n                  \
    \  }\n                    if (next < 0 || dist[k] < dist[next] || (dist[k] ==\
    \ dist[next] && p[k] < 0))\n                        next = k;\n              \
    \  }\n            j = next;\n        }\n        for (int k = 0; k < n; k++)\n\
    \            if (dist[k] < dist[j]) v[k] += dist[k] - dist[j];\n        while\
    \ (prev[j] >= 0) {\n            p[j] = p[prev[j]];\n            j = prev[j];\n\
    \        }\n        p[j] = s;\n    }\n    long long cost = 0;\n    for (int j\
    \ = 0; j < n; j++) {\n        ans[p[j]] = j;\n        cost += a[p[j]][j];\n  \
    \  }\n    return {cost, move(ans)};\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u6B63\u65B9\u8CBB\u7528\
    \u884C\u5217\u306B\u5BFE\u3057\u6700\u5C0F\u8CBB\u7528\u3068\u5404\u884C\u306B\
    \u5272\u308A\u5F53\u3066\u305F\u5217\u756A\u53F7\u3092\u8FD4\u3059\u3002O(n^3)\u3002\
    \npair<long long, vector<int>> hungarian(const vector<vector<long long>>& a) {\n\
    \    int n = a.size();\n    vector<__int128_t> v(n), dist(n);\n    vector<int>\
    \ p(n, -1), prev(n), ans(n);\n    for (int j = 0; j < n; j++) {\n        v[j]\
    \ = a[0][j];\n        for (auto& row : a)\n            v[j] = min<__int128_t>(v[j],\
    \ row[j]);\n    }\n    for (int s = 0; s < n; s++) {\n        vector<bool> used(n);\n\
    \        fill(prev.begin(), prev.end(), -1);\n        for (int j = 0; j < n; j++)\n\
    \            dist[j] = a[s][j] - v[j];\n        int j = min_element(dist.begin(),\
    \ dist.end()) - dist.begin();\n        while (p[j] >= 0) {\n            used[j]\
    \ = true;\n            auto& row = a[p[j]];\n            auto shift = dist[j]\
    \ - row[j] + v[j];\n            int next = -1;\n            for (int k = 0; k\
    \ < n; k++)\n                if (!used[k]) {\n                    auto x = row[k]\
    \ - v[k] + shift;\n                    if (x < dist[k]) {\n                  \
    \      dist[k] = x;\n                        prev[k] = j;\n                  \
    \  }\n                    if (next < 0 || dist[k] < dist[next] || (dist[k] ==\
    \ dist[next] && p[k] < 0))\n                        next = k;\n              \
    \  }\n            j = next;\n        }\n        for (int k = 0; k < n; k++)\n\
    \            if (dist[k] < dist[j]) v[k] += dist[k] - dist[j];\n        while\
    \ (prev[j] >= 0) {\n            p[j] = p[prev[j]];\n            j = prev[j];\n\
    \        }\n        p[j] = s;\n    }\n    long long cost = 0;\n    for (int j\
    \ = 0; j < n; j++) {\n        ans[p[j]] = j;\n        cost += a[p[j]][j];\n  \
    \  }\n    return {cost, move(ans)};\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/graph/hungarian.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/graph/assignment.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/graph/hungarian.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/graph/hungarian.cpp
- /library/algorithm_library/cpp-from-py/graph/hungarian.cpp.html
title: algorithm_library/cpp-from-py/graph/hungarian.cpp
---
