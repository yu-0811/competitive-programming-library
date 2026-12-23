---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/deque.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/deque.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/Deque.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u4E21\u7AEF\u306E\u8FFD\
    \u52A0\u30FB\u524A\u9664\u3068\u6DFB\u5B57\u30A2\u30AF\u30BB\u30B9\u3002\u8CA0\
    \u306E\u6DFB\u5B57\u306F\u672B\u5C3E\u304B\u3089\u6570\u3048\u308B\u3002\ntemplate\
    \ <class T = long long> struct Deque {\n    vector<T> a;\n    int head = 0, len\
    \ = 0;\n    explicit Deque(const vector<T>& values = {}, int capacity = 0) : a(values),\
    \ len(values.size()) {\n        int n = 8;\n        while (n < max(len, capacity))\n\
    \            n *= 2;\n        a.resize(n);\n    }\n    struct const_iterator {\n\
    \        const Deque* owner;\n        int i;\n        const T& operator*() const\
    \ { return (*owner)[i]; }\n        const_iterator& operator++() {\n          \
    \  ++i;\n            return *this;\n        }\n        bool operator!=(const const_iterator&\
    \ other) const { return i != other.i; }\n    };\n    const_iterator begin() const\
    \ { return {this, 0}; }\n    const_iterator end() const { return {this, len};\
    \ }\n    int size() const { return len; }\n    bool empty() const { return !len;\
    \ }\n    int pos(int i) const { return (head + i) & (a.size() - 1); }\n    int\
    \ index(int i) const {\n        if (i < 0) i += len;\n        if (i < 0 || i >=\
    \ len) throw out_of_range(\"Deque\");\n        return pos(i);\n    }\n    T& operator[](int\
    \ i) { return a[index(i)]; }\n    const T& operator[](int i) const { return a[index(i)];\
    \ }\n    void grow() {\n        if (len < (int)a.size()) return;\n        rotate(a.begin(),\
    \ a.begin() + head, a.end());\n        head = 0;\n        a.resize(2 * len);\n\
    \    }\n    void append(T x) {\n        grow();\n        a[pos(len++)] = move(x);\n\
    \    }\n    void appendleft(T x) {\n        grow();\n        head = pos(-1);\n\
    \        a[head] = move(x);\n        len++;\n    }\n    T pop() {\n        int\
    \ i = index(-1);\n        --len;\n        return exchange(a[i], T{});\n    }\n\
    \    T popleft() {\n        int i = index(0);\n        head = pos(1);\n      \
    \  --len;\n        return exchange(a[i], T{});\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u4E21\u7AEF\u306E\u8FFD\
    \u52A0\u30FB\u524A\u9664\u3068\u6DFB\u5B57\u30A2\u30AF\u30BB\u30B9\u3002\u8CA0\
    \u306E\u6DFB\u5B57\u306F\u672B\u5C3E\u304B\u3089\u6570\u3048\u308B\u3002\ntemplate\
    \ <class T = long long> struct Deque {\n    vector<T> a;\n    int head = 0, len\
    \ = 0;\n    explicit Deque(const vector<T>& values = {}, int capacity = 0) : a(values),\
    \ len(values.size()) {\n        int n = 8;\n        while (n < max(len, capacity))\n\
    \            n *= 2;\n        a.resize(n);\n    }\n    struct const_iterator {\n\
    \        const Deque* owner;\n        int i;\n        const T& operator*() const\
    \ { return (*owner)[i]; }\n        const_iterator& operator++() {\n          \
    \  ++i;\n            return *this;\n        }\n        bool operator!=(const const_iterator&\
    \ other) const { return i != other.i; }\n    };\n    const_iterator begin() const\
    \ { return {this, 0}; }\n    const_iterator end() const { return {this, len};\
    \ }\n    int size() const { return len; }\n    bool empty() const { return !len;\
    \ }\n    int pos(int i) const { return (head + i) & (a.size() - 1); }\n    int\
    \ index(int i) const {\n        if (i < 0) i += len;\n        if (i < 0 || i >=\
    \ len) throw out_of_range(\"Deque\");\n        return pos(i);\n    }\n    T& operator[](int\
    \ i) { return a[index(i)]; }\n    const T& operator[](int i) const { return a[index(i)];\
    \ }\n    void grow() {\n        if (len < (int)a.size()) return;\n        rotate(a.begin(),\
    \ a.begin() + head, a.end());\n        head = 0;\n        a.resize(2 * len);\n\
    \    }\n    void append(T x) {\n        grow();\n        a[pos(len++)] = move(x);\n\
    \    }\n    void appendleft(T x) {\n        grow();\n        head = pos(-1);\n\
    \        a[head] = move(x);\n        len++;\n    }\n    T pop() {\n        int\
    \ i = index(-1);\n        --len;\n        return exchange(a[i], T{});\n    }\n\
    \    T popleft() {\n        int i = index(0);\n        head = pos(1);\n      \
    \  --len;\n        return exchange(a[i], T{});\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/Deque.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/data_structure/deque.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/Deque.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/Deque.cpp
- /library/algorithm_library/cpp-from-py/data_structure/Deque.cpp.html
title: algorithm_library/cpp-from-py/data_structure/Deque.cpp
---
