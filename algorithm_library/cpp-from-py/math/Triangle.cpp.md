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
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/math/Triangle.cpp\"\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\nusing TrianglePoint = pair<long long,\
    \ long long>;\n__int128_t triangle_area2(TrianglePoint a, TrianglePoint b, TrianglePoint\
    \ c) {\n    auto [x, y] = a;\n    auto [u, v] = b;\n    auto [s, t] = c;\n   \
    \ auto area =\n        (__int128_t(u) - x) * (__int128_t(t) - y) - (__int128_t(v)\
    \ - y) * (__int128_t(s) - x);\n    return area >= 0 ? area : -area;\n}\nlong double\
    \ triangle_area(TrianglePoint a, TrianglePoint b, TrianglePoint c) {\n    return\
    \ triangle_area2(a, b, c) / 2.0L;\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\nusing TrianglePoint = pair<long\
    \ long, long long>;\n__int128_t triangle_area2(TrianglePoint a, TrianglePoint\
    \ b, TrianglePoint c) {\n    auto [x, y] = a;\n    auto [u, v] = b;\n    auto\
    \ [s, t] = c;\n    auto area =\n        (__int128_t(u) - x) * (__int128_t(t) -\
    \ y) - (__int128_t(v) - y) * (__int128_t(s) - x);\n    return area >= 0 ? area\
    \ : -area;\n}\nlong double triangle_area(TrianglePoint a, TrianglePoint b, TrianglePoint\
    \ c) {\n    return triangle_area2(a, b, c) / 2.0L;\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/math/Triangle.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/math/Triangle.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/math/Triangle.cpp
- /library/algorithm_library/cpp-from-py/math/Triangle.cpp.html
title: algorithm_library/cpp-from-py/math/Triangle.cpp
---
