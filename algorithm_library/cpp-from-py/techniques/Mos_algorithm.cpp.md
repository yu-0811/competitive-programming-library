---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/techniques/static_range_inversions_query.cpp
    title: library-checker-submitcode/cpp-from-py/techniques/static_range_inversions_query.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5404\u30B3\u30FC\u30EB\
    \u30D0\u30C3\u30AF\u306B\u5909\u66F4\u3059\u308B\u534A\u958B\u533A\u9593\u3092\
    \u6E21\u3059\u3002\u5DE6\u3078\u306E\u8FFD\u52A0\u3068\u53F3\u304B\u3089\u306E\
    \u524A\u9664\u306F\u9006\u9806\u306B\u51E6\u7406\u3059\u308B\u3002\ntemplate <class\
    \ T, class AL, class AR, class DL, class DR, class Answer>\nauto mos_algorithm(const\
    \ vector<T>& data, const vector<pair<int, int>>& que, AL add_left,\n         \
    \          AR add_right, DL del_left, DR del_right, Answer answer) {\n    int\
    \ n = data.size(), q = que.size();\n    vector<decay_t<invoke_result_t<Answer>>>\
    \ res(q);\n    if (!q) return res;\n    int width = max(1, int(ceil(n * sqrt(1.5\
    \ / q))));\n    vector<vector<int>> buckets(n / width + 1);\n    for (int i =\
    \ 0; i < q; i++)\n        buckets[que[i].first / width].push_back(i);\n    int\
    \ L = 0, R = 0;\n    for (int b = 0; b < (int)buckets.size(); b++) {\n       \
    \ auto& ids = buckets[b];\n        sort(ids.begin(), ids.end(), [&](int i, int\
    \ j) {\n            return b % 2 ? que[i].second > que[j].second : que[i].second\
    \ < que[j].second;\n        });\n        for (int i : ids) {\n            auto\
    \ [l, r] = que[i];\n            if (L > l) add_left(l, L);\n            if (R\
    \ < r) add_right(R, r);\n            if (L < l) del_left(L, l);\n            if\
    \ (R > r) del_right(r, R);\n            L = l;\n            R = r;\n         \
    \   res[i] = answer();\n        }\n    }\n    return res;\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5404\u30B3\u30FC\u30EB\
    \u30D0\u30C3\u30AF\u306B\u5909\u66F4\u3059\u308B\u534A\u958B\u533A\u9593\u3092\
    \u6E21\u3059\u3002\u5DE6\u3078\u306E\u8FFD\u52A0\u3068\u53F3\u304B\u3089\u306E\
    \u524A\u9664\u306F\u9006\u9806\u306B\u51E6\u7406\u3059\u308B\u3002\ntemplate <class\
    \ T, class AL, class AR, class DL, class DR, class Answer>\nauto mos_algorithm(const\
    \ vector<T>& data, const vector<pair<int, int>>& que, AL add_left,\n         \
    \          AR add_right, DL del_left, DR del_right, Answer answer) {\n    int\
    \ n = data.size(), q = que.size();\n    vector<decay_t<invoke_result_t<Answer>>>\
    \ res(q);\n    if (!q) return res;\n    int width = max(1, int(ceil(n * sqrt(1.5\
    \ / q))));\n    vector<vector<int>> buckets(n / width + 1);\n    for (int i =\
    \ 0; i < q; i++)\n        buckets[que[i].first / width].push_back(i);\n    int\
    \ L = 0, R = 0;\n    for (int b = 0; b < (int)buckets.size(); b++) {\n       \
    \ auto& ids = buckets[b];\n        sort(ids.begin(), ids.end(), [&](int i, int\
    \ j) {\n            return b % 2 ? que[i].second > que[j].second : que[i].second\
    \ < que[j].second;\n        });\n        for (int i : ids) {\n            auto\
    \ [l, r] = que[i];\n            if (L > l) add_left(l, L);\n            if (R\
    \ < r) add_right(R, r);\n            if (L < l) del_left(L, l);\n            if\
    \ (R > r) del_right(r, R);\n            L = l;\n            R = r;\n         \
    \   res[i] = answer();\n        }\n    }\n    return res;\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/techniques/static_range_inversions_query.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp
- /library/algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp.html
title: algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp
---
