---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/math/AngularSort.cpp
    title: algorithm_library/cpp-from-py/math/AngularSort.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/techniques/CmpSort.cpp
    title: algorithm_library/cpp-from-py/techniques/CmpSort.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/sort_points_by_argument
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/math/sort_points_by_argument.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/sort_points_by_argument\n#line 1\
    \ \"algorithm_library/cpp-from-py/math/AngularSort.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\nint compare(pair<long long, long long> a, pair<long long,\
    \ long long> b) {\n    auto [ax, ay] = a;\n    auto [bx, by] = b;\n    int ah\
    \ = (ay < 0 || (ay == 0 && ax < 0)) ? 1 : 0;\n    int bh = (by < 0 || (by == 0\
    \ && bx < 0)) ? 1 : 0;\n    if (ah != bh) return ah < bh ? -1 : 1;\n    __int128_t\
    \ cross = __int128_t(ax) * by - __int128_t(ay) * bx;\n    if (cross > 0) return\
    \ -1;\n    if (cross < 0) return 1;\n    return 0;\n}\n\nbool angular_less(pair<long\
    \ long, long long> a, pair<long long, long long> b) {\n    return compare(a, b)\
    \ < 0;\n}\n\nbool is_same_angle(pair<long long, long long> p1, pair<long long,\
    \ long long> p2) {\n    auto [ax, ay] = p1;\n    auto [bx, by] = p2;\n    if (__int128_t(ax)\
    \ * by - __int128_t(ay) * bx != 0) return false;\n    return __int128_t(ax) *\
    \ bx + __int128_t(ay) * by > 0;\n}\n#line 2 \"algorithm_library/cpp-from-py/techniques/CmpSort.cpp\"\
    \n#ifndef CPP_FROM_PY_CMP_SORT\n#define CPP_FROM_PY_CMP_SORT\nusing namespace\
    \ std;\n// cmp \u306F\u8CA0\u30010\u3001\u6B63\u3067\u9806\u5E8F\u3092\u8FD4\u3059\
    \u3002\ntemplate <class T, class Compare> vector<T>& cmp_sort(vector<T>& a, Compare\
    \ cmp) {\n    if (a.size() < 2) return a;\n    bool desc = cmp(a[0], a[1]) > 0;\n\
    \    for (size_t i = 2; i < a.size(); i++) {\n        if ((cmp(a[i - 1], a[i])\
    \ > 0) != desc) {\n            stable_sort(a.begin(), a.end(), [&](const T& x,\
    \ const T& y) { return cmp(x, y) < 0; });\n            return a;\n        }\n\
    \    }\n    if (desc) reverse(a.begin(), a.end());\n    return a;\n}\n#endif\n\
    #line 4 \"library-checker-submitcode/cpp-from-py/math/sort_points_by_argument.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N;\n    cin >> N;\n    using Point = pair<long long, long long>;\n  \
    \  vector<Point> lower, zeros, upper;\n    for (int i = 0; i < N; i++) {\n   \
    \     long long x, y;\n        cin >> x >> y;\n        if (x == 0 && y == 0) {\n\
    \            zeros.emplace_back(x, y);\n        } else if (y < 0) {\n        \
    \    lower.emplace_back(x, y);\n        } else {\n            upper.emplace_back(x,\
    \ y);\n        }\n    }\n    // The library starts at angle 0; the problem uses\
    \ (-pi, pi], with arg(0)=0.\n    cmp_sort(lower, compare);\n    cmp_sort(upper,\
    \ compare);\n    for (auto [x, y] : lower) cout << x << ' ' << y << '\\n';\n \
    \   for (auto [x, y] : zeros) cout << x << ' ' << y << '\\n';\n    for (auto [x,\
    \ y] : upper) cout << x << ' ' << y << '\\n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/sort_points_by_argument\n#include\
    \ \"algorithm_library/cpp-from-py/math/AngularSort.cpp\"\n#include \"algorithm_library/cpp-from-py/techniques/CmpSort.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N;\n    cin >> N;\n    using Point = pair<long long, long long>;\n  \
    \  vector<Point> lower, zeros, upper;\n    for (int i = 0; i < N; i++) {\n   \
    \     long long x, y;\n        cin >> x >> y;\n        if (x == 0 && y == 0) {\n\
    \            zeros.emplace_back(x, y);\n        } else if (y < 0) {\n        \
    \    lower.emplace_back(x, y);\n        } else {\n            upper.emplace_back(x,\
    \ y);\n        }\n    }\n    // The library starts at angle 0; the problem uses\
    \ (-pi, pi], with arg(0)=0.\n    cmp_sort(lower, compare);\n    cmp_sort(upper,\
    \ compare);\n    for (auto [x, y] : lower) cout << x << ' ' << y << '\\n';\n \
    \   for (auto [x, y] : zeros) cout << x << ' ' << y << '\\n';\n    for (auto [x,\
    \ y] : upper) cout << x << ' ' << y << '\\n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/math/AngularSort.cpp
  - algorithm_library/cpp-from-py/techniques/CmpSort.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/math/sort_points_by_argument.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/math/sort_points_by_argument.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/math/sort_points_by_argument.cpp
- /library/library-checker-submitcode/cpp-from-py/math/sort_points_by_argument.cpp.html
title: library-checker-submitcode/cpp-from-py/math/sort_points_by_argument.cpp
---
