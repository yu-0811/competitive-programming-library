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
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/hash/MultisetHash.cpp\"\n\
    #include <bits/stdc++.h>\nusing namespace std;\n\n// \u534A\u958B\u533A\u9593\u3069\
    \u3046\u3057\u306E\u591A\u91CD\u96C6\u5408\u3092\u6BD4\u8F03\u3059\u308B\u3002\
    \ntemplate <class T> struct MultisetHash {\n    static constexpr long long mod\
    \ = (1LL << 61) - 1;\n    vector<long long> hashA{0}, hashB{0};\n    MultisetHash(const\
    \ vector<T>& a, const vector<T>& b) {\n        mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());\n\
    \        uniform_int_distribution<long long> dist(1, mod - 1);\n        unordered_map<T,\
    \ long long> h;\n        auto build = [&](const vector<T>& values, vector<long\
    \ long>& prefix) {\n            for (auto& x : values) {\n                auto&\
    \ v = h[x];\n                if (!v) v = dist(rng);\n                prefix.push_back((prefix.back()\
    \ + v) % mod);\n            }\n        };\n        build(a, hashA);\n        build(b,\
    \ hashB);\n    }\n    bool isEqual(int al, int ar, int bl, int br) const {\n \
    \       return (hashA[ar] - hashA[al] - hashB[br] + hashB[bl]) % mod == 0;\n \
    \   }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u534A\u958B\u533A\u9593\
    \u3069\u3046\u3057\u306E\u591A\u91CD\u96C6\u5408\u3092\u6BD4\u8F03\u3059\u308B\
    \u3002\ntemplate <class T> struct MultisetHash {\n    static constexpr long long\
    \ mod = (1LL << 61) - 1;\n    vector<long long> hashA{0}, hashB{0};\n    MultisetHash(const\
    \ vector<T>& a, const vector<T>& b) {\n        mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());\n\
    \        uniform_int_distribution<long long> dist(1, mod - 1);\n        unordered_map<T,\
    \ long long> h;\n        auto build = [&](const vector<T>& values, vector<long\
    \ long>& prefix) {\n            for (auto& x : values) {\n                auto&\
    \ v = h[x];\n                if (!v) v = dist(rng);\n                prefix.push_back((prefix.back()\
    \ + v) % mod);\n            }\n        };\n        build(a, hashA);\n        build(b,\
    \ hashB);\n    }\n    bool isEqual(int al, int ar, int bl, int br) const {\n \
    \       return (hashA[ar] - hashA[al] - hashB[br] + hashB[bl]) % mod == 0;\n \
    \   }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/hash/MultisetHash.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/hash/MultisetHash.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/hash/MultisetHash.cpp
- /library/algorithm_library/cpp-from-py/hash/MultisetHash.cpp.html
title: algorithm_library/cpp-from-py/hash/MultisetHash.cpp
---
