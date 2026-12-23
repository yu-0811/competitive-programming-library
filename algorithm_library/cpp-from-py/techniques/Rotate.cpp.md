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
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/techniques/Rotate.cpp\"\n\
    #include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> vector<vector<T>>\
    \ tention(const vector<vector<T>>& a) {\n    if (a.empty()) return {};\n    vector<vector<T>>\
    \ b(a[0].size(), vector<T>(a.size()));\n    for (size_t i = 0; i < a.size(); ++i)\n\
    \        for (size_t j = 0; j < b.size(); ++j)\n            b[j][i] = a[i][j];\n\
    \    return b;\n}\ntemplate <class T> vector<vector<T>> two_dimension_list_rotate_R90(const\
    \ vector<vector<T>>& a) {\n    auto b = tention(a);\n    for (auto& row : b)\n\
    \        reverse(row.begin(), row.end());\n    return b;\n}\ntemplate <class T>\
    \ vector<vector<T>> two_dimension_list_rotate_L90(const vector<vector<T>>& a)\
    \ {\n    auto b = tention(a);\n    reverse(b.begin(), b.end());\n    return b;\n\
    }\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> vector<vector<T>>\
    \ tention(const vector<vector<T>>& a) {\n    if (a.empty()) return {};\n    vector<vector<T>>\
    \ b(a[0].size(), vector<T>(a.size()));\n    for (size_t i = 0; i < a.size(); ++i)\n\
    \        for (size_t j = 0; j < b.size(); ++j)\n            b[j][i] = a[i][j];\n\
    \    return b;\n}\ntemplate <class T> vector<vector<T>> two_dimension_list_rotate_R90(const\
    \ vector<vector<T>>& a) {\n    auto b = tention(a);\n    for (auto& row : b)\n\
    \        reverse(row.begin(), row.end());\n    return b;\n}\ntemplate <class T>\
    \ vector<vector<T>> two_dimension_list_rotate_L90(const vector<vector<T>>& a)\
    \ {\n    auto b = tention(a);\n    reverse(b.begin(), b.end());\n    return b;\n\
    }\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/techniques/Rotate.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/techniques/Rotate.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/techniques/Rotate.cpp
- /library/algorithm_library/cpp-from-py/techniques/Rotate.cpp.html
title: algorithm_library/cpp-from-py/techniques/Rotate.cpp
---
