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
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/math/calc.cpp\"\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\nlong long ceilDiv(long long p, long\
    \ long q) {\n    assert(q != 0);\n    return p / q + (p % q != 0 && ((p > 0) ==\
    \ (q > 0)));\n}\n// \u521D\u9805 a1\u3001\u9805\u6570 n\u3001\u516C\u5DEE d \u306E\
    \u7B49\u5DEE\u6570\u5217\u306E\u548C\u3002\nlong long cal(long long a1, long long\
    \ n, long long d) {\n    return __int128_t(n) * (2 * __int128_t(a1) + (__int128_t(n)\
    \ - 1) * d) / 2;\n}\ntemplate <class T> bool c_is_buween_a_to_b(T a, T b, T c)\
    \ {\n    return (a < b && b < c) || (b < c && c < a) || (c < a && a < b);\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\nlong long ceilDiv(long\
    \ long p, long long q) {\n    assert(q != 0);\n    return p / q + (p % q != 0\
    \ && ((p > 0) == (q > 0)));\n}\n// \u521D\u9805 a1\u3001\u9805\u6570 n\u3001\u516C\
    \u5DEE d \u306E\u7B49\u5DEE\u6570\u5217\u306E\u548C\u3002\nlong long cal(long\
    \ long a1, long long n, long long d) {\n    return __int128_t(n) * (2 * __int128_t(a1)\
    \ + (__int128_t(n) - 1) * d) / 2;\n}\ntemplate <class T> bool c_is_buween_a_to_b(T\
    \ a, T b, T c) {\n    return (a < b && b < c) || (b < c && c < a) || (c < a &&\
    \ a < b);\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/math/calc.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/math/calc.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/math/calc.cpp
- /library/algorithm_library/cpp-from-py/math/calc.cpp.html
title: algorithm_library/cpp-from-py/math/calc.cpp
---
