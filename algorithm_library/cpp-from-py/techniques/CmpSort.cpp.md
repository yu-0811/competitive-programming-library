---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/string/sort_by_concat.cpp
    title: algorithm_library/cpp-from-py/string/sort_by_concat.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/sort_points_by_argument.cpp
    title: library-checker-submitcode/cpp-from-py/math/sort_points_by_argument.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/techniques/CmpSort.cpp\"\n\
    #include <bits/stdc++.h>\n#ifndef CPP_FROM_PY_CMP_SORT\n#define CPP_FROM_PY_CMP_SORT\n\
    using namespace std;\n// cmp \u306F\u8CA0\u30010\u3001\u6B63\u3067\u9806\u5E8F\
    \u3092\u8FD4\u3059\u3002\ntemplate <class T, class Compare> vector<T>& cmp_sort(vector<T>&\
    \ a, Compare cmp) {\n    if (a.size() < 2) return a;\n    bool desc = cmp(a[0],\
    \ a[1]) > 0;\n    for (size_t i = 2; i < a.size(); i++) {\n        if ((cmp(a[i\
    \ - 1], a[i]) > 0) != desc) {\n            stable_sort(a.begin(), a.end(), [&](const\
    \ T& x, const T& y) { return cmp(x, y) < 0; });\n            return a;\n     \
    \   }\n    }\n    if (desc) reverse(a.begin(), a.end());\n    return a;\n}\n#endif\n"
  code: "#include <bits/stdc++.h>\n#ifndef CPP_FROM_PY_CMP_SORT\n#define CPP_FROM_PY_CMP_SORT\n\
    using namespace std;\n// cmp \u306F\u8CA0\u30010\u3001\u6B63\u3067\u9806\u5E8F\
    \u3092\u8FD4\u3059\u3002\ntemplate <class T, class Compare> vector<T>& cmp_sort(vector<T>&\
    \ a, Compare cmp) {\n    if (a.size() < 2) return a;\n    bool desc = cmp(a[0],\
    \ a[1]) > 0;\n    for (size_t i = 2; i < a.size(); i++) {\n        if ((cmp(a[i\
    \ - 1], a[i]) > 0) != desc) {\n            stable_sort(a.begin(), a.end(), [&](const\
    \ T& x, const T& y) { return cmp(x, y) < 0; });\n            return a;\n     \
    \   }\n    }\n    if (desc) reverse(a.begin(), a.end());\n    return a;\n}\n#endif\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/techniques/CmpSort.cpp
  requiredBy:
  - algorithm_library/cpp-from-py/string/sort_by_concat.cpp
  - library-checker-submitcode/cpp-from-py/math/sort_points_by_argument.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/techniques/CmpSort.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/techniques/CmpSort.cpp
- /library/algorithm_library/cpp-from-py/techniques/CmpSort.cpp.html
title: algorithm_library/cpp-from-py/techniques/CmpSort.cpp
---
