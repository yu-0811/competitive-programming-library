---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/string/sort_by_concat.cpp
    title: algorithm_library/cpp-from-py/string/sort_by_concat.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/string/zalgorithm.cpp
    title: library-checker-submitcode/cpp-from-py/string/zalgorithm.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/string/Z_algo.cpp\"\n#include\
    \ <bits/stdc++.h>\n#ifndef CPP_FROM_PY_Z_ALGO\n#define CPP_FROM_PY_Z_ALGO\nusing\
    \ namespace std;\n// z[i] \u306F S \u3068 S[i:] \u306E\u6700\u9577\u5171\u901A\
    \u63A5\u982D\u8F9E\u306E\u9577\u3055\u3002\ntemplate <class T> vector<int> z_algo(const\
    \ T& s) {\n    int n = s.size();\n    vector<int> z(n, n);\n    for (int i = 1,\
    \ l = 0, r = 0; i < n; i++) {\n        if (i < r && z[i - l] < r - i) {\n    \
    \        z[i] = z[i - l];\n            continue;\n        }\n        l = i;\n\
    \        r = max(i, r);\n        while (r < n && s[r - l] == s[r])\n         \
    \   ++r;\n        z[i] = r - l;\n    }\n    return z;\n}\n#endif\n"
  code: "#include <bits/stdc++.h>\n#ifndef CPP_FROM_PY_Z_ALGO\n#define CPP_FROM_PY_Z_ALGO\n\
    using namespace std;\n// z[i] \u306F S \u3068 S[i:] \u306E\u6700\u9577\u5171\u901A\
    \u63A5\u982D\u8F9E\u306E\u9577\u3055\u3002\ntemplate <class T> vector<int> z_algo(const\
    \ T& s) {\n    int n = s.size();\n    vector<int> z(n, n);\n    for (int i = 1,\
    \ l = 0, r = 0; i < n; i++) {\n        if (i < r && z[i - l] < r - i) {\n    \
    \        z[i] = z[i - l];\n            continue;\n        }\n        l = i;\n\
    \        r = max(i, r);\n        while (r < n && s[r - l] == s[r])\n         \
    \   ++r;\n        z[i] = r - l;\n    }\n    return z;\n}\n#endif\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/string/Z_algo.cpp
  requiredBy:
  - algorithm_library/cpp-from-py/string/sort_by_concat.cpp
  - library-checker-submitcode/cpp-from-py/string/zalgorithm.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/string/Z_algo.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/string/Z_algo.cpp
- /library/algorithm_library/cpp-from-py/string/Z_algo.cpp.html
title: algorithm_library/cpp-from-py/string/Z_algo.cpp
---
