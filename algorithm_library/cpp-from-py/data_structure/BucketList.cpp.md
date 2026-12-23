---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/deque_bucket_list.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/deque_bucket_list.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/BucketList.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T = long long>\
    \ struct BucketList {\n    vector<vector<T>> buckets;\n    int n = 0;\n    explicit\
    \ BucketList(const vector<T>& a = {}) : n(a.size()) {\n        int k = ceil(sqrt(n\
    \ / 16.0));\n        for (int i = 0; i < k; i++)\n            buckets.emplace_back(a.begin()\
    \ + 1LL * n * i / k, a.begin() + 1LL * n * (i + 1) / k);\n    }\n    struct const_iterator\
    \ {\n        const BucketList* owner;\n        size_t b, i;\n        const T&\
    \ operator*() const { return owner->buckets[b][i]; }\n        const_iterator&\
    \ operator++() {\n            if (++i == owner->buckets[b].size()) {\n       \
    \         ++b;\n                i = 0;\n            }\n            return *this;\n\
    \        }\n        bool operator!=(const const_iterator& other) const { return\
    \ b != other.b || i != other.i; }\n    };\n    const_iterator begin() const {\
    \ return {this, 0, 0}; }\n    const_iterator end() const { return {this, buckets.size(),\
    \ 0}; }\n    int size() const { return n; }\n    bool empty() const { return !n;\
    \ }\n    pair<int, int> locate(int i) const {\n        if (i < 0) {\n        \
    \    for (int b = int(buckets.size()) - 1; b >= 0; b--) {\n                i +=\
    \ buckets[b].size();\n                if (i >= 0) return {b, i};\n           \
    \ }\n        } else {\n            for (int b = 0; b < (int)buckets.size(); b++)\
    \ {\n                if (i < (int)buckets[b].size()) return {b, i};\n        \
    \        i -= buckets[b].size();\n            }\n        }\n        throw out_of_range(\"\
    BucketList\");\n    }\n    const T& operator[](int i) const {\n        auto [b,\
    \ j] = locate(i);\n        return buckets[b][j];\n    }\n    void insert(int i,\
    \ T x) {\n        int b, j;\n        if (i == n || (!n && i == -1)) {\n      \
    \      if (!n) buckets.emplace_back();\n            b = buckets.size() - 1;\n\
    \            j = buckets[b].size();\n        } else\n            tie(b, j) = locate(i);\n\
    \        auto& a = buckets[b];\n        a.insert(a.begin() + j, move(x));\n  \
    \      n++;\n        if (a.size() > 24 * buckets.size()) {\n            auto mid\
    \ = a.begin() + a.size() / 2;\n            vector<T> tail(mid, a.end());\n   \
    \         a.erase(mid, a.end());\n            buckets.insert(buckets.begin() +\
    \ b + 1, move(tail));\n        }\n    }\n    void append(T x) { insert(n, move(x));\
    \ }\n    void extend(const vector<T>& a) {\n        for (auto& x : a)\n      \
    \      append(x);\n    }\n    T pop(int i = -1) {\n        auto [b, j] = locate(i);\n\
    \        auto& a = buckets[b];\n        T x = move(a[j]);\n        a.erase(a.begin()\
    \ + j);\n        --n;\n        if (a.empty()) buckets.erase(buckets.begin() +\
    \ b);\n        return x;\n    }\n    int count(const T& x) const {\n        int\
    \ k = 0;\n        for (auto& a : buckets)\n            k += std::count(a.begin(),\
    \ a.end(), x);\n        return k;\n    }\n    bool contains(const T& x) const\
    \ { return count(x) > 0; }\n    int index(const T& x) const {\n        int i =\
    \ 0;\n        for (auto& a : buckets)\n            for (auto& y : a) {\n     \
    \           if (x == y) return i;\n                ++i;\n            }\n     \
    \   throw invalid_argument(\"BucketList\");\n    }\n    void remove(const T& x)\
    \ { pop(index(x)); }\n    void clear() {\n        n = 0;\n        buckets.clear();\n\
    \    }\n    void reverse() {\n        std::reverse(buckets.begin(), buckets.end());\n\
    \        for (auto& a : buckets)\n            std::reverse(a.begin(), a.end());\n\
    \    }\n    BucketList copy() const { return *this; }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T = long\
    \ long> struct BucketList {\n    vector<vector<T>> buckets;\n    int n = 0;\n\
    \    explicit BucketList(const vector<T>& a = {}) : n(a.size()) {\n        int\
    \ k = ceil(sqrt(n / 16.0));\n        for (int i = 0; i < k; i++)\n           \
    \ buckets.emplace_back(a.begin() + 1LL * n * i / k, a.begin() + 1LL * n * (i +\
    \ 1) / k);\n    }\n    struct const_iterator {\n        const BucketList* owner;\n\
    \        size_t b, i;\n        const T& operator*() const { return owner->buckets[b][i];\
    \ }\n        const_iterator& operator++() {\n            if (++i == owner->buckets[b].size())\
    \ {\n                ++b;\n                i = 0;\n            }\n           \
    \ return *this;\n        }\n        bool operator!=(const const_iterator& other)\
    \ const { return b != other.b || i != other.i; }\n    };\n    const_iterator begin()\
    \ const { return {this, 0, 0}; }\n    const_iterator end() const { return {this,\
    \ buckets.size(), 0}; }\n    int size() const { return n; }\n    bool empty()\
    \ const { return !n; }\n    pair<int, int> locate(int i) const {\n        if (i\
    \ < 0) {\n            for (int b = int(buckets.size()) - 1; b >= 0; b--) {\n \
    \               i += buckets[b].size();\n                if (i >= 0) return {b,\
    \ i};\n            }\n        } else {\n            for (int b = 0; b < (int)buckets.size();\
    \ b++) {\n                if (i < (int)buckets[b].size()) return {b, i};\n   \
    \             i -= buckets[b].size();\n            }\n        }\n        throw\
    \ out_of_range(\"BucketList\");\n    }\n    const T& operator[](int i) const {\n\
    \        auto [b, j] = locate(i);\n        return buckets[b][j];\n    }\n    void\
    \ insert(int i, T x) {\n        int b, j;\n        if (i == n || (!n && i == -1))\
    \ {\n            if (!n) buckets.emplace_back();\n            b = buckets.size()\
    \ - 1;\n            j = buckets[b].size();\n        } else\n            tie(b,\
    \ j) = locate(i);\n        auto& a = buckets[b];\n        a.insert(a.begin() +\
    \ j, move(x));\n        n++;\n        if (a.size() > 24 * buckets.size()) {\n\
    \            auto mid = a.begin() + a.size() / 2;\n            vector<T> tail(mid,\
    \ a.end());\n            a.erase(mid, a.end());\n            buckets.insert(buckets.begin()\
    \ + b + 1, move(tail));\n        }\n    }\n    void append(T x) { insert(n, move(x));\
    \ }\n    void extend(const vector<T>& a) {\n        for (auto& x : a)\n      \
    \      append(x);\n    }\n    T pop(int i = -1) {\n        auto [b, j] = locate(i);\n\
    \        auto& a = buckets[b];\n        T x = move(a[j]);\n        a.erase(a.begin()\
    \ + j);\n        --n;\n        if (a.empty()) buckets.erase(buckets.begin() +\
    \ b);\n        return x;\n    }\n    int count(const T& x) const {\n        int\
    \ k = 0;\n        for (auto& a : buckets)\n            k += std::count(a.begin(),\
    \ a.end(), x);\n        return k;\n    }\n    bool contains(const T& x) const\
    \ { return count(x) > 0; }\n    int index(const T& x) const {\n        int i =\
    \ 0;\n        for (auto& a : buckets)\n            for (auto& y : a) {\n     \
    \           if (x == y) return i;\n                ++i;\n            }\n     \
    \   throw invalid_argument(\"BucketList\");\n    }\n    void remove(const T& x)\
    \ { pop(index(x)); }\n    void clear() {\n        n = 0;\n        buckets.clear();\n\
    \    }\n    void reverse() {\n        std::reverse(buckets.begin(), buckets.end());\n\
    \        for (auto& a : buckets)\n            std::reverse(a.begin(), a.end());\n\
    \    }\n    BucketList copy() const { return *this; }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/BucketList.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/data_structure/deque_bucket_list.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/BucketList.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/BucketList.cpp
- /library/algorithm_library/cpp-from-py/data_structure/BucketList.cpp.html
title: algorithm_library/cpp-from-py/data_structure/BucketList.cpp
---
