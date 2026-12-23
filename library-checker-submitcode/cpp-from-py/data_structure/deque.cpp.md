---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/Deque.cpp
    title: algorithm_library/cpp-from-py/data_structure/Deque.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/deque
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/deque.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/deque\n#line 1 \"algorithm_library/cpp-from-py/data_structure/Deque.cpp\"\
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
    \  --len;\n        return exchange(a[i], T{});\n    }\n};\n#line 3 \"library-checker-submitcode/cpp-from-py/data_structure/deque.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int Q;\n    cin >> Q;\n    Deque<long long> a;\n    for (int i = 0; i < Q;\
    \ i++) {\n        int t;\n        cin >> t;\n        if (t == 0) {\n         \
    \   long long x;\n            cin >> x;\n            a.appendleft(x);\n      \
    \  } else if (t == 1) {\n            long long x;\n            cin >> x;\n   \
    \         a.append(x);\n        } else if (t == 2) {\n            a.popleft();\n\
    \        } else if (t == 3) {\n            a.pop();\n        } else {\n      \
    \      int idx;\n            cin >> idx;\n            cout << a[idx] << '\\n';\n\
    \        }\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/deque\n#include \"algorithm_library/cpp-from-py/data_structure/Deque.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int Q;\n    cin >> Q;\n    Deque<long long> a;\n    for (int i = 0; i < Q;\
    \ i++) {\n        int t;\n        cin >> t;\n        if (t == 0) {\n         \
    \   long long x;\n            cin >> x;\n            a.appendleft(x);\n      \
    \  } else if (t == 1) {\n            long long x;\n            cin >> x;\n   \
    \         a.append(x);\n        } else if (t == 2) {\n            a.popleft();\n\
    \        } else if (t == 3) {\n            a.pop();\n        } else {\n      \
    \      int idx;\n            cin >> idx;\n            cout << a[idx] << '\\n';\n\
    \        }\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/Deque.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/deque.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/deque.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/deque.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/deque.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/deque.cpp
---
