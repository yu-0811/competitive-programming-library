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
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/hash/tupleToHash.cpp\"\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\n// \u975E\u8CA0\u306E\u6574\u6570\u3092\
    \u5404 22 \u30D3\u30C3\u30C8\u3001\u5408\u8A08 66 \u30D3\u30C3\u30C8\u306B\u8A70\
    \u3081\u308B\u3002\n__uint128_t to_hash(unsigned x, unsigned y, unsigned z) {\n\
    \    assert((x | y | z) < (1u << 22));\n    return (__uint128_t(x) << 44) | (__uint128_t(y)\
    \ << 22) | z;\n}\ntuple<int, int, int> rev(__uint128_t h) {\n    constexpr int\
    \ mask = (1 << 22) - 1;\n    return {int(h >> 44) & mask, int(h >> 22) & mask,\
    \ int(h) & mask};\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u975E\u8CA0\u306E\u6574\
    \u6570\u3092\u5404 22 \u30D3\u30C3\u30C8\u3001\u5408\u8A08 66 \u30D3\u30C3\u30C8\
    \u306B\u8A70\u3081\u308B\u3002\n__uint128_t to_hash(unsigned x, unsigned y, unsigned\
    \ z) {\n    assert((x | y | z) < (1u << 22));\n    return (__uint128_t(x) << 44)\
    \ | (__uint128_t(y) << 22) | z;\n}\ntuple<int, int, int> rev(__uint128_t h) {\n\
    \    constexpr int mask = (1 << 22) - 1;\n    return {int(h >> 44) & mask, int(h\
    \ >> 22) & mask, int(h) & mask};\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/hash/tupleToHash.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/hash/tupleToHash.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/hash/tupleToHash.cpp
- /library/algorithm_library/cpp-from-py/hash/tupleToHash.cpp.html
title: algorithm_library/cpp-from-py/hash/tupleToHash.cpp
---
