---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/string/Z_algo.cpp
    title: algorithm_library/cpp-from-py/string/Z_algo.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/zalgorithm
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/string/zalgorithm.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/zalgorithm\n#line 1 \"algorithm_library/cpp-from-py/string/Z_algo.cpp\"\
    \n#include <bits/stdc++.h>\n#ifndef CPP_FROM_PY_Z_ALGO\n#define CPP_FROM_PY_Z_ALGO\n\
    using namespace std;\n// z[i] \u306F S \u3068 S[i:] \u306E\u6700\u9577\u5171\u901A\
    \u63A5\u982D\u8F9E\u306E\u9577\u3055\u3002\ntemplate <class T> vector<int> z_algo(const\
    \ T& s) {\n    int n = s.size();\n    vector<int> z(n, n);\n    for (int i = 1,\
    \ l = 0, r = 0; i < n; i++) {\n        if (i < r && z[i - l] < r - i) {\n    \
    \        z[i] = z[i - l];\n            continue;\n        }\n        l = i;\n\
    \        r = max(i, r);\n        while (r < n && s[r - l] == s[r])\n         \
    \   ++r;\n        z[i] = r - l;\n    }\n    return z;\n}\n#endif\n#line 3 \"library-checker-submitcode/cpp-from-py/string/zalgorithm.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    string S;\n    cin >> S;\n    auto res = z_algo(S);\n    for (int i = 0;\
    \ i < (int)res.size(); i++) {\n        if (i) cout << ' ';\n        cout << res[i];\n\
    \    }\n    cout << '\\n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/zalgorithm\n#include \"algorithm_library/cpp-from-py/string/Z_algo.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    string S;\n    cin >> S;\n    auto res = z_algo(S);\n    for (int i = 0;\
    \ i < (int)res.size(); i++) {\n        if (i) cout << ' ';\n        cout << res[i];\n\
    \    }\n    cout << '\\n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/string/Z_algo.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/string/zalgorithm.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/string/zalgorithm.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/string/zalgorithm.cpp
- /library/library-checker-submitcode/cpp-from-py/string/zalgorithm.cpp.html
title: library-checker-submitcode/cpp-from-py/string/zalgorithm.cpp
---
