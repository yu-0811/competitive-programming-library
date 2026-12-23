---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/string/Z_algo.cpp
    title: algorithm_library/cpp-from-py/string/Z_algo.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/techniques/CmpSort.cpp
    title: algorithm_library/cpp-from-py/techniques/CmpSort.cpp
  _extendedRequiredBy: []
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
    \   ++r;\n        z[i] = r - l;\n    }\n    return z;\n}\n#endif\n#line 2 \"algorithm_library/cpp-from-py/techniques/CmpSort.cpp\"\
    \n#ifndef CPP_FROM_PY_CMP_SORT\n#define CPP_FROM_PY_CMP_SORT\nusing namespace\
    \ std;\n// cmp \u306F\u8CA0\u30010\u3001\u6B63\u3067\u9806\u5E8F\u3092\u8FD4\u3059\
    \u3002\ntemplate <class T, class Compare> vector<T>& cmp_sort(vector<T>& a, Compare\
    \ cmp) {\n    if (a.size() < 2) return a;\n    bool desc = cmp(a[0], a[1]) > 0;\n\
    \    for (size_t i = 2; i < a.size(); i++) {\n        if ((cmp(a[i - 1], a[i])\
    \ > 0) != desc) {\n            stable_sort(a.begin(), a.end(), [&](const T& x,\
    \ const T& y) { return cmp(x, y) < 0; });\n            return a;\n        }\n\
    \    }\n    if (desc) reverse(a.begin(), a.end());\n    return a;\n}\n#endif\n\
    #line 3 \"algorithm_library/cpp-from-py/string/sort_by_concat.cpp\"\n// a+b \u3068\
    \ b+a \u3092\u6BD4\u8F03\u3059\u308B\u3002\u9577\u3044\u65B9\u306E\u4E2D\u592E\
    \u90E8\u5206\u306E\u6BD4\u8F03\u306B\u306F Z \u914D\u5217\u3092\u4F7F\u3046\u3002\
    \nvector<string> sort_by_concat(const vector<string>& strings) {\n    vector<vector<int>>\
    \ z(strings.size());\n    vector<int> idx(strings.size());\n    iota(idx.begin(),\
    \ idx.end(), 0);\n    auto cmp = [&](int x, int y) {\n        bool rev = strings[x].size()\
    \ > strings[y].size();\n        if (rev) swap(x, y);\n        string_view a =\
    \ strings[x], b = strings[y];\n        int n = a.size(), m = b.size();\n     \
    \   if (!n) return m ? (rev ? 1 : -1) : 0;\n        int f = a.compare(b.substr(0,\
    \ n));\n        if (!f && n < m) {\n            if (z[y].empty()) z[y] = z_algo(b);\n\
    \            int k = z[y][n];\n            if (k < m - n) f = int((unsigned char)b[k])\
    \ - int((unsigned char)b[n + k]);\n        }\n        if (!f) f = b.substr(m -\
    \ n).compare(a);\n        return rev ? -f : f;\n    };\n    cmp_sort(idx, cmp);\n\
    \    vector<string> res;\n    res.reserve(idx.size());\n    for (int i : idx)\n\
    \        res.push_back(strings[i]);\n    return res;\n}\n"
  code: "#include \"Z_algo.cpp\"\n#include \"../techniques/CmpSort.cpp\"\n// a+b \u3068\
    \ b+a \u3092\u6BD4\u8F03\u3059\u308B\u3002\u9577\u3044\u65B9\u306E\u4E2D\u592E\
    \u90E8\u5206\u306E\u6BD4\u8F03\u306B\u306F Z \u914D\u5217\u3092\u4F7F\u3046\u3002\
    \nvector<string> sort_by_concat(const vector<string>& strings) {\n    vector<vector<int>>\
    \ z(strings.size());\n    vector<int> idx(strings.size());\n    iota(idx.begin(),\
    \ idx.end(), 0);\n    auto cmp = [&](int x, int y) {\n        bool rev = strings[x].size()\
    \ > strings[y].size();\n        if (rev) swap(x, y);\n        string_view a =\
    \ strings[x], b = strings[y];\n        int n = a.size(), m = b.size();\n     \
    \   if (!n) return m ? (rev ? 1 : -1) : 0;\n        int f = a.compare(b.substr(0,\
    \ n));\n        if (!f && n < m) {\n            if (z[y].empty()) z[y] = z_algo(b);\n\
    \            int k = z[y][n];\n            if (k < m - n) f = int((unsigned char)b[k])\
    \ - int((unsigned char)b[n + k]);\n        }\n        if (!f) f = b.substr(m -\
    \ n).compare(a);\n        return rev ? -f : f;\n    };\n    cmp_sort(idx, cmp);\n\
    \    vector<string> res;\n    res.reserve(idx.size());\n    for (int i : idx)\n\
    \        res.push_back(strings[i]);\n    return res;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/string/Z_algo.cpp
  - algorithm_library/cpp-from-py/techniques/CmpSort.cpp
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/string/sort_by_concat.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/string/sort_by_concat.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/string/sort_by_concat.cpp
- /library/algorithm_library/cpp-from-py/string/sort_by_concat.cpp.html
title: algorithm_library/cpp-from-py/string/sort_by_concat.cpp
---
