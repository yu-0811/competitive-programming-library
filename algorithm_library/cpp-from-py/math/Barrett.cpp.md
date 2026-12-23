---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/math/FFT.cpp
    title: algorithm_library/cpp-from-py/math/FFT.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/math/modComb.cpp
    title: algorithm_library/cpp-from-py/math/modComb.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod.cpp
    title: library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod_small_k.cpp
    title: library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod_small_k.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/convolution_mod.cpp
    title: library-checker-submitcode/cpp-from-py/math/convolution_mod.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/math/Barrett.cpp\"\n\n\n#include\
    \ <cstdint>\n\n// \u540C\u3058\u6B63\u306E\u6CD5\u3067\u7E70\u308A\u8FD4\u3057\
    \ 64 \u30D3\u30C3\u30C8\u306E\u975E\u8CA0\u6574\u6570\u306E\u5270\u4F59\u3092\u53D6\
    \u308B\u3002\nstruct Barrett {\n    uint64_t mod, reciprocal;\n    explicit Barrett(uint64_t\
    \ mod) : mod(mod), reciprocal(UINT64_MAX / mod) {}\n    uint64_t reduce(uint64_t\
    \ x) const {\n        // 2^64 / mod \u3092\u9AD8\u3005 1 \u3060\u3051\u5C0F\u3055\
    \u304F\u8FD1\u4F3C\u3059\u308B\u306E\u3067\u3001\u5546\u306E\u4E0D\u8DB3\u306F\
    \ 1 \u4EE5\u4E0B\u3002\n        uint64_t q = (__uint128_t(x) * reciprocal) >>\
    \ 64;\n        uint64_t r = x - q * mod;\n        return r >= mod ? r - mod :\
    \ r;\n    }\n};\n\n"
  code: "#ifndef CPP_FROM_PY_BARRETT\n#define CPP_FROM_PY_BARRETT\n#include <cstdint>\n\
    \n// \u540C\u3058\u6B63\u306E\u6CD5\u3067\u7E70\u308A\u8FD4\u3057 64 \u30D3\u30C3\
    \u30C8\u306E\u975E\u8CA0\u6574\u6570\u306E\u5270\u4F59\u3092\u53D6\u308B\u3002\
    \nstruct Barrett {\n    uint64_t mod, reciprocal;\n    explicit Barrett(uint64_t\
    \ mod) : mod(mod), reciprocal(UINT64_MAX / mod) {}\n    uint64_t reduce(uint64_t\
    \ x) const {\n        // 2^64 / mod \u3092\u9AD8\u3005 1 \u3060\u3051\u5C0F\u3055\
    \u304F\u8FD1\u4F3C\u3059\u308B\u306E\u3067\u3001\u5546\u306E\u4E0D\u8DB3\u306F\
    \ 1 \u4EE5\u4E0B\u3002\n        uint64_t q = (__uint128_t(x) * reciprocal) >>\
    \ 64;\n        uint64_t r = x - q * mod;\n        return r >= mod ? r - mod :\
    \ r;\n    }\n};\n#endif\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/math/Barrett.cpp
  requiredBy:
  - algorithm_library/cpp-from-py/math/FFT.cpp
  - algorithm_library/cpp-from-py/math/modComb.cpp
  - library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod_small_k.cpp
  - library-checker-submitcode/cpp-from-py/math/binomial_coefficient_prime_mod.cpp
  - library-checker-submitcode/cpp-from-py/math/convolution_mod.cpp
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/math/Barrett.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/math/Barrett.cpp
- /library/algorithm_library/cpp-from-py/math/Barrett.cpp.html
title: algorithm_library/cpp-from-py/math/Barrett.cpp
---
