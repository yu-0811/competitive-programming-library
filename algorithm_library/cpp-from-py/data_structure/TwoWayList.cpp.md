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
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/TwoWayList.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5024\u306F\u91CD\u8907\
    \u4E0D\u53EF\u3002\u8CA0\u306E\u5024\u3082\u756A\u5175\u3068\u885D\u7A81\u3057\
    \u306A\u3044\u3002\nstruct TwoWayList {\n    using T = long long;\n    unordered_map<T,\
    \ optional<T>> front, back;\n    optional<T> head, tail;\n    explicit TwoWayList(const\
    \ vector<T>& values = {}) {\n        for (T v : values)\n            insert_back(tail,\
    \ v);\n    }\n    void insert_back(optional<T> x, T y) {\n        auto next =\
    \ x ? back.at(*x) : head;\n        front[y] = x;\n        back[y] = next;\n  \
    \      if (x)\n            back[*x] = y;\n        else\n            head = y;\n\
    \        if (next)\n            front[*next] = y;\n        else\n            tail\
    \ = y;\n    }\n    void insert_front(optional<T> x, T y) { insert_back(x ? front.at(*x)\
    \ : tail, y); }\n    void del_x(T x) {\n        auto a = front.at(x), b = back.at(x);\n\
    \        if (a)\n            back[*a] = b;\n        else\n            head = b;\n\
    \        if (b)\n            front[*b] = a;\n        else\n            tail =\
    \ a;\n        front.erase(x);\n        back.erase(x);\n    }\n    vector<T> res_LIST()\
    \ const {\n        vector<T> res;\n        for (auto x = head; x; x = back.at(*x))\n\
    \            res.push_back(*x);\n        return res;\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5024\u306F\u91CD\u8907\
    \u4E0D\u53EF\u3002\u8CA0\u306E\u5024\u3082\u756A\u5175\u3068\u885D\u7A81\u3057\
    \u306A\u3044\u3002\nstruct TwoWayList {\n    using T = long long;\n    unordered_map<T,\
    \ optional<T>> front, back;\n    optional<T> head, tail;\n    explicit TwoWayList(const\
    \ vector<T>& values = {}) {\n        for (T v : values)\n            insert_back(tail,\
    \ v);\n    }\n    void insert_back(optional<T> x, T y) {\n        auto next =\
    \ x ? back.at(*x) : head;\n        front[y] = x;\n        back[y] = next;\n  \
    \      if (x)\n            back[*x] = y;\n        else\n            head = y;\n\
    \        if (next)\n            front[*next] = y;\n        else\n            tail\
    \ = y;\n    }\n    void insert_front(optional<T> x, T y) { insert_back(x ? front.at(*x)\
    \ : tail, y); }\n    void del_x(T x) {\n        auto a = front.at(x), b = back.at(x);\n\
    \        if (a)\n            back[*a] = b;\n        else\n            head = b;\n\
    \        if (b)\n            front[*b] = a;\n        else\n            tail =\
    \ a;\n        front.erase(x);\n        back.erase(x);\n    }\n    vector<T> res_LIST()\
    \ const {\n        vector<T> res;\n        for (auto x = head; x; x = back.at(*x))\n\
    \            res.push_back(*x);\n        return res;\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/TwoWayList.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/TwoWayList.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/TwoWayList.cpp
- /library/algorithm_library/cpp-from-py/data_structure/TwoWayList.cpp.html
title: algorithm_library/cpp-from-py/data_structure/TwoWayList.cpp
---
