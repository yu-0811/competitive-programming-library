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
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/hash/ZobristHash.cpp\"\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> struct ZobristHash\
    \ {\n    vector<T> A, B;\n    vector<uint64_t> a{0}, b{0};\n    unordered_map<T,\
    \ array<vector<int>, 2>> pos;\n    ZobristHash(const vector<T>& A, const vector<T>&\
    \ B) : A(A), B(B) {\n        mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());\n\
    \        unordered_map<T, uint64_t> h;\n        auto build = [&](const vector<T>&\
    \ values, vector<uint64_t>& prefix, int side) {\n            for (int i = 0; i\
    \ < (int)values.size(); i++) {\n                const auto& x = values[i];\n \
    \               auto& row = pos[x][side];\n                if (!h.count(x)) h[x]\
    \ = rng() >> 3;\n                prefix.push_back(prefix.back() ^ (row.empty()\
    \ ? h[x] : 0));\n                row.push_back(i);\n            }\n        };\n\
    \        build(A, a, 0);\n        build(B, b, 1);\n    }\n    // \u63A5\u982D\u8F9E\
    \u306F 61 \u30D3\u30C3\u30C8\u306E\u30CF\u30C3\u30B7\u30E5\u3067 O(1) \u5224\u5B9A\
    \u3002\n    bool isEqual(int ar, int br) const { return a[ar] == b[br]; }\n  \
    \  // \u4EFB\u610F\u533A\u9593\u306F\u5404\u5024\u306E\u51FA\u73FE\u4F4D\u7F6E\
    \u3092\u8ABF\u3079\u3066\u53B3\u5BC6\u306B\u6BD4\u8F03\u3002\u77ED\u3044\u533A\
    \u9593\u306F\u76F4\u63A5\u96C6\u5408\u3092\u4F5C\u308B\u3002\n    bool isEqual(int\
    \ al, int ar, int bl, int br) const {\n        if (al == ar || bl == br) return\
    \ al == ar && bl == br;\n        size_t width = ar - al + br - bl;\n        if\
    \ (width < pos.size() * (65 - __builtin_clzll(A.size() + B.size())))\n       \
    \     return unordered_set<T>(A.begin() + al, A.begin() + ar) ==\n           \
    \        unordered_set<T>(B.begin() + bl, B.begin() + br);\n        auto has =\
    \ [](const vector<int>& p, int l, int r) {\n            auto it = lower_bound(p.begin(),\
    \ p.end(), l);\n            return it != p.end() && *it < r;\n        };\n   \
    \     for (auto& [x, p] : pos)\n            if (has(p[0], al, ar) != has(p[1],\
    \ bl, br)) return false;\n        return true;\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> struct\
    \ ZobristHash {\n    vector<T> A, B;\n    vector<uint64_t> a{0}, b{0};\n    unordered_map<T,\
    \ array<vector<int>, 2>> pos;\n    ZobristHash(const vector<T>& A, const vector<T>&\
    \ B) : A(A), B(B) {\n        mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());\n\
    \        unordered_map<T, uint64_t> h;\n        auto build = [&](const vector<T>&\
    \ values, vector<uint64_t>& prefix, int side) {\n            for (int i = 0; i\
    \ < (int)values.size(); i++) {\n                const auto& x = values[i];\n \
    \               auto& row = pos[x][side];\n                if (!h.count(x)) h[x]\
    \ = rng() >> 3;\n                prefix.push_back(prefix.back() ^ (row.empty()\
    \ ? h[x] : 0));\n                row.push_back(i);\n            }\n        };\n\
    \        build(A, a, 0);\n        build(B, b, 1);\n    }\n    // \u63A5\u982D\u8F9E\
    \u306F 61 \u30D3\u30C3\u30C8\u306E\u30CF\u30C3\u30B7\u30E5\u3067 O(1) \u5224\u5B9A\
    \u3002\n    bool isEqual(int ar, int br) const { return a[ar] == b[br]; }\n  \
    \  // \u4EFB\u610F\u533A\u9593\u306F\u5404\u5024\u306E\u51FA\u73FE\u4F4D\u7F6E\
    \u3092\u8ABF\u3079\u3066\u53B3\u5BC6\u306B\u6BD4\u8F03\u3002\u77ED\u3044\u533A\
    \u9593\u306F\u76F4\u63A5\u96C6\u5408\u3092\u4F5C\u308B\u3002\n    bool isEqual(int\
    \ al, int ar, int bl, int br) const {\n        if (al == ar || bl == br) return\
    \ al == ar && bl == br;\n        size_t width = ar - al + br - bl;\n        if\
    \ (width < pos.size() * (65 - __builtin_clzll(A.size() + B.size())))\n       \
    \     return unordered_set<T>(A.begin() + al, A.begin() + ar) ==\n           \
    \        unordered_set<T>(B.begin() + bl, B.begin() + br);\n        auto has =\
    \ [](const vector<int>& p, int l, int r) {\n            auto it = lower_bound(p.begin(),\
    \ p.end(), l);\n            return it != p.end() && *it < r;\n        };\n   \
    \     for (auto& [x, p] : pos)\n            if (has(p[0], al, ar) != has(p[1],\
    \ bl, br)) return false;\n        return true;\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/hash/ZobristHash.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/hash/ZobristHash.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/hash/ZobristHash.cpp
- /library/algorithm_library/cpp-from-py/hash/ZobristHash.cpp.html
title: algorithm_library/cpp-from-py/hash/ZobristHash.cpp
---
