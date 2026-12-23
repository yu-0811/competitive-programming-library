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
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/PackedTupleHeap.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5148\u982D\u306F\u7B26\
    \u53F7\u4ED8\u304D 64 \u30D3\u30C3\u30C8\u3001\u6B8B\u308A\u306E\u30D3\u30C3\u30C8\
    \u5E45\u306E\u5408\u8A08\u306F 64 \u4EE5\u4E0B\u3002\nstruct PackedTupleHeap {\n\
    \    using Item = vector<long long>;\n    using Key = __int128_t;\n    vector<int>\
    \ bits;\n    priority_queue<Key, vector<Key>, greater<Key>> q;\n    PackedTupleHeap(int\
    \ arity, const vector<int>& bits, const vector<Item>& values = {})\n        :\
    \ bits(bits) {\n        assert(arity >= 1 && int(bits.size()) == arity - 1);\n\
    \        int width = 0;\n        for (int b : bits) {\n            assert(0 <=\
    \ b && b <= 64 - width);\n            width += b;\n        }\n        vector<Key>\
    \ a;\n        for (auto& x : values)\n            a.push_back(pack(x));\n    \
    \    q = decltype(q)(greater<Key>(), move(a));\n    }\n    explicit PackedTupleHeap(int\
    \ arity = 2, int bits = 20, const vector<Item>& values = {})\n        : PackedTupleHeap(arity,\
    \ vector<int>(arity - 1, bits), values) {}\n    Key pack(const Item& x) const\
    \ {\n        assert(x.size() == bits.size() + 1);\n        Key v = x[0];\n   \
    \     for (size_t i = 0; i < bits.size(); i++) {\n            Key base = Key(1)\
    \ << bits[i];\n            assert(0 <= x[i + 1] && x[i + 1] < base);\n       \
    \     v = v * base + x[i + 1];\n        }\n        return v;\n    }\n    Item\
    \ unpack(Key v) const {\n        Item x(bits.size() + 1);\n        for (int i\
    \ = int(bits.size()) - 1; i >= 0; i--) {\n            x[i + 1] = v & ((Key(1)\
    \ << bits[i]) - 1);\n            v >>= bits[i];\n        }\n        x[0] = v;\n\
    \        return x;\n    }\n    int size() const { return q.size(); }\n    bool\
    \ empty() const { return q.empty(); }\n    void push(const Item& x) { q.push(pack(x));\
    \ }\n    Item top() const {\n        if (empty()) throw out_of_range(\"PackedTupleHeap\"\
    );\n        return unpack(q.top());\n    }\n    Item pop() {\n        auto x =\
    \ top();\n        q.pop();\n        return x;\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5148\u982D\u306F\u7B26\
    \u53F7\u4ED8\u304D 64 \u30D3\u30C3\u30C8\u3001\u6B8B\u308A\u306E\u30D3\u30C3\u30C8\
    \u5E45\u306E\u5408\u8A08\u306F 64 \u4EE5\u4E0B\u3002\nstruct PackedTupleHeap {\n\
    \    using Item = vector<long long>;\n    using Key = __int128_t;\n    vector<int>\
    \ bits;\n    priority_queue<Key, vector<Key>, greater<Key>> q;\n    PackedTupleHeap(int\
    \ arity, const vector<int>& bits, const vector<Item>& values = {})\n        :\
    \ bits(bits) {\n        assert(arity >= 1 && int(bits.size()) == arity - 1);\n\
    \        int width = 0;\n        for (int b : bits) {\n            assert(0 <=\
    \ b && b <= 64 - width);\n            width += b;\n        }\n        vector<Key>\
    \ a;\n        for (auto& x : values)\n            a.push_back(pack(x));\n    \
    \    q = decltype(q)(greater<Key>(), move(a));\n    }\n    explicit PackedTupleHeap(int\
    \ arity = 2, int bits = 20, const vector<Item>& values = {})\n        : PackedTupleHeap(arity,\
    \ vector<int>(arity - 1, bits), values) {}\n    Key pack(const Item& x) const\
    \ {\n        assert(x.size() == bits.size() + 1);\n        Key v = x[0];\n   \
    \     for (size_t i = 0; i < bits.size(); i++) {\n            Key base = Key(1)\
    \ << bits[i];\n            assert(0 <= x[i + 1] && x[i + 1] < base);\n       \
    \     v = v * base + x[i + 1];\n        }\n        return v;\n    }\n    Item\
    \ unpack(Key v) const {\n        Item x(bits.size() + 1);\n        for (int i\
    \ = int(bits.size()) - 1; i >= 0; i--) {\n            x[i + 1] = v & ((Key(1)\
    \ << bits[i]) - 1);\n            v >>= bits[i];\n        }\n        x[0] = v;\n\
    \        return x;\n    }\n    int size() const { return q.size(); }\n    bool\
    \ empty() const { return q.empty(); }\n    void push(const Item& x) { q.push(pack(x));\
    \ }\n    Item top() const {\n        if (empty()) throw out_of_range(\"PackedTupleHeap\"\
    );\n        return unpack(q.top());\n    }\n    Item pop() {\n        auto x =\
    \ top();\n        q.pop();\n        return x;\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/PackedTupleHeap.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/PackedTupleHeap.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/PackedTupleHeap.cpp
- /library/algorithm_library/cpp-from-py/data_structure/PackedTupleHeap.cpp.html
title: algorithm_library/cpp-from-py/data_structure/PackedTupleHeap.cpp
---
