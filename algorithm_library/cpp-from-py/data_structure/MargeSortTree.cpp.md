---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_positions.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_positions.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> auto range_frequency(const\
    \ vector<T>& data) {\n    unordered_map<T, vector<int>> pos;\n    for (int i =\
    \ 0; i < (int)data.size(); i++)\n        pos[data[i]].push_back(i);\n    return\
    \ [pos = move(pos)](int l, int r, const T& x) -> int {\n        auto it = pos.find(x);\n\
    \        if (it == pos.end()) return 0;\n        const auto& a = it->second;\n\
    \        return lower_bound(a.begin(), a.end(), r) - lower_bound(a.begin(), a.end(),\
    \ l);\n    };\n}\n\n// \u89AA\u306E\u5148\u982D k \u8981\u7D20\u306B\u542B\u307E\
    \u308C\u308B\u5DE6\u306E\u5B50\u306E\u8981\u7D20\u6570\u3092\u4FDD\u6301\u3057\
    \u3001\u4E8C\u5206\u63A2\u7D22\u3092\u6839\u3060\u3051\u3067\u884C\u3046\u3002\
    \ntemplate <class T> struct MergeSortTree {\n    int size = 1;\n    vector<vector<T>>\
    \ tree;\n    vector<vector<int>> link;\n    explicit MergeSortTree(const vector<T>&\
    \ a) {\n        while (size < (int)a.size())\n            size *= 2;\n       \
    \ tree.resize(2 * size);\n        link.resize(size);\n        for (int i = 0;\
    \ i < (int)a.size(); i++)\n            tree[size + i] = {a[i]};\n        for (int\
    \ i = size - 1; i; i--) {\n            auto &l = tree[i * 2], &r = tree[i * 2\
    \ + 1];\n            tree[i].reserve(l.size() + r.size());\n            link[i].reserve(l.size()\
    \ + r.size() + 1);\n            link[i].push_back(0);\n            int x = 0,\
    \ y = 0;\n            while (x < (int)l.size() || y < (int)r.size()) {\n     \
    \           if (y == (int)r.size() || (x < (int)l.size() && !(r[y] < l[x])))\n\
    \                    tree[i].push_back(l[x++]);\n                else\n      \
    \              tree[i].push_back(r[y++]);\n                link[i].push_back(x);\n\
    \            }\n        }\n    }\n    int prefix(int r, int k) const {\n     \
    \   if (r == size) return k;\n        int ans = 0, v = 1;\n        for (int w\
    \ = size / 2; w && k; w /= 2) {\n            int left = link[v][k];\n        \
    \    v *= 2;\n            if (r & w) {\n                ans += left;\n       \
    \         k -= left;\n                v++;\n            } else\n             \
    \   k = left;\n        }\n        return ans;\n    }\n    int query_leq(int l,\
    \ int r, const T& x) const {\n        if (l >= r) return 0;\n        const auto&\
    \ a = tree[1];\n        int k = upper_bound(a.begin(), a.end(), x) - a.begin();\n\
    \        return prefix(r, k) - prefix(l, k);\n    }\n    int query_range(int l,\
    \ int r, const T& a, const T& b) const {\n        if (l >= r || !(a < b)) return\
    \ 0;\n        const auto& v = tree[1];\n        int lo = lower_bound(v.begin(),\
    \ v.end(), a) - v.begin(),\n            hi = lower_bound(v.begin(), v.end(), b)\
    \ - v.begin();\n        return prefix(r, hi) - prefix(l, hi) - prefix(r, lo) +\
    \ prefix(l, lo);\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> auto\
    \ range_frequency(const vector<T>& data) {\n    unordered_map<T, vector<int>>\
    \ pos;\n    for (int i = 0; i < (int)data.size(); i++)\n        pos[data[i]].push_back(i);\n\
    \    return [pos = move(pos)](int l, int r, const T& x) -> int {\n        auto\
    \ it = pos.find(x);\n        if (it == pos.end()) return 0;\n        const auto&\
    \ a = it->second;\n        return lower_bound(a.begin(), a.end(), r) - lower_bound(a.begin(),\
    \ a.end(), l);\n    };\n}\n\n// \u89AA\u306E\u5148\u982D k \u8981\u7D20\u306B\u542B\
    \u307E\u308C\u308B\u5DE6\u306E\u5B50\u306E\u8981\u7D20\u6570\u3092\u4FDD\u6301\
    \u3057\u3001\u4E8C\u5206\u63A2\u7D22\u3092\u6839\u3060\u3051\u3067\u884C\u3046\
    \u3002\ntemplate <class T> struct MergeSortTree {\n    int size = 1;\n    vector<vector<T>>\
    \ tree;\n    vector<vector<int>> link;\n    explicit MergeSortTree(const vector<T>&\
    \ a) {\n        while (size < (int)a.size())\n            size *= 2;\n       \
    \ tree.resize(2 * size);\n        link.resize(size);\n        for (int i = 0;\
    \ i < (int)a.size(); i++)\n            tree[size + i] = {a[i]};\n        for (int\
    \ i = size - 1; i; i--) {\n            auto &l = tree[i * 2], &r = tree[i * 2\
    \ + 1];\n            tree[i].reserve(l.size() + r.size());\n            link[i].reserve(l.size()\
    \ + r.size() + 1);\n            link[i].push_back(0);\n            int x = 0,\
    \ y = 0;\n            while (x < (int)l.size() || y < (int)r.size()) {\n     \
    \           if (y == (int)r.size() || (x < (int)l.size() && !(r[y] < l[x])))\n\
    \                    tree[i].push_back(l[x++]);\n                else\n      \
    \              tree[i].push_back(r[y++]);\n                link[i].push_back(x);\n\
    \            }\n        }\n    }\n    int prefix(int r, int k) const {\n     \
    \   if (r == size) return k;\n        int ans = 0, v = 1;\n        for (int w\
    \ = size / 2; w && k; w /= 2) {\n            int left = link[v][k];\n        \
    \    v *= 2;\n            if (r & w) {\n                ans += left;\n       \
    \         k -= left;\n                v++;\n            } else\n             \
    \   k = left;\n        }\n        return ans;\n    }\n    int query_leq(int l,\
    \ int r, const T& x) const {\n        if (l >= r) return 0;\n        const auto&\
    \ a = tree[1];\n        int k = upper_bound(a.begin(), a.end(), x) - a.begin();\n\
    \        return prefix(r, k) - prefix(l, k);\n    }\n    int query_range(int l,\
    \ int r, const T& a, const T& b) const {\n        if (l >= r || !(a < b)) return\
    \ 0;\n        const auto& v = tree[1];\n        int lo = lower_bound(v.begin(),\
    \ v.end(), a) - v.begin(),\n            hi = lower_bound(v.begin(), v.end(), b)\
    \ - v.begin();\n        return prefix(r, hi) - prefix(l, hi) - prefix(r, lo) +\
    \ prefix(l, lo);\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_positions.cpp
  - library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp
- /library/algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp.html
title: algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp
---
