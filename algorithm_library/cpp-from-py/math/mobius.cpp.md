---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/bitwise_and_convolution.cpp
    title: library-checker-submitcode/cpp-from-py/math/bitwise_and_convolution.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/math/mobius.cpp\"\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> vector<T>& mobius(vector<T>&\
    \ A) {\n    int n = 0;\n    while ((1 << n) < (int)A.size())\n        n++;\n \
    \   assert((int)A.size() == (1 << n));\n    for (int i = 0; i < n; i++) {\n  \
    \      int bit = 1 << i;\n        for (int start = 0; start < (1 << n); start\
    \ += 2 * bit) {\n            for (int i = start; i < start + bit; i++)\n     \
    \           A[i] -= A[i + bit];\n        }\n    }\n    return A;\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> vector<T>&\
    \ mobius(vector<T>& A) {\n    int n = 0;\n    while ((1 << n) < (int)A.size())\n\
    \        n++;\n    assert((int)A.size() == (1 << n));\n    for (int i = 0; i <\
    \ n; i++) {\n        int bit = 1 << i;\n        for (int start = 0; start < (1\
    \ << n); start += 2 * bit) {\n            for (int i = start; i < start + bit;\
    \ i++)\n                A[i] -= A[i + bit];\n        }\n    }\n    return A;\n\
    }\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/math/mobius.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/math/bitwise_and_convolution.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/math/mobius.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/math/mobius.cpp
- /library/algorithm_library/cpp-from-py/math/mobius.cpp.html
title: algorithm_library/cpp-from-py/math/mobius.cpp
---
