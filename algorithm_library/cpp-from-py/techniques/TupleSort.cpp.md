---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/associative_array.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/associative_array.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/rectangle_sum.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/rectangle_sum.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_tuple_sort.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_tuple_sort.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5F8C\u308D\u306E\u6210\
    \u5206\u304B\u3089\u5B89\u5B9A\u30BD\u30FC\u30C8\u3002\u5927\u304D\u306A\u6574\
    \u6570\u5217\u306F 8 \u30D3\u30C3\u30C8\u305A\u3064\u57FA\u6570\u30BD\u30FC\u30C8\
    \u3059\u308B\u3002\ntemplate <size_t I, class T> void tuple_sort_key(vector<T>&\
    \ a, int k) {\n    if (I < size_t(k)) {\n        using K = tuple_element_t<I,\
    \ T>;\n        if constexpr (is_integral_v<K> && !is_same_v<K, bool>) {\n    \
    \        if (a.size() >= 1024) {\n                using U = make_unsigned_t<K>;\n\
    \                vector<T> tmp = a;\n                for (int shift = 0; shift\
    \ < int(sizeof(K) * 8); shift += 8) {\n                    auto digit = [&](const\
    \ T& x) {\n                        U u = get<I>(x);\n                        if\
    \ constexpr (is_signed_v<K>) u ^= U(1) << (sizeof(K) * 8 - 1);\n             \
    \           return (u >> shift) & 255;\n                    };\n             \
    \       array<size_t, 256> pos{};\n                    for (auto& x : a)\n   \
    \                     ++pos[digit(x)];\n                    size_t s = 0;\n  \
    \                  for (auto& count : pos) {\n                        size_t c\
    \ = count;\n                        count = s;\n                        s += c;\n\
    \                    }\n                    for (auto& x : a)\n              \
    \          tmp[pos[digit(x)]++] = move(x);\n                    a.swap(tmp);\n\
    \                }\n                if constexpr (I > 0) tuple_sort_key<I - 1>(a,\
    \ k);\n                return;\n            }\n        }\n        stable_sort(a.begin(),\
    \ a.end(),\n                    [](const T& x, const T& y) { return get<I>(x)\
    \ < get<I>(y); });\n    }\n    if constexpr (I > 0) tuple_sort_key<I - 1>(a, k);\n\
    }\ntemplate <class T> vector<T>& tuple_sort(vector<T>& a, int k = tuple_size_v<T>)\
    \ {\n    assert(1 <= k && k <= int(tuple_size_v<T>));\n    tuple_sort_key<tuple_size_v<T>\
    \ - 1>(a, k);\n    return a;\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5F8C\u308D\u306E\u6210\
    \u5206\u304B\u3089\u5B89\u5B9A\u30BD\u30FC\u30C8\u3002\u5927\u304D\u306A\u6574\
    \u6570\u5217\u306F 8 \u30D3\u30C3\u30C8\u305A\u3064\u57FA\u6570\u30BD\u30FC\u30C8\
    \u3059\u308B\u3002\ntemplate <size_t I, class T> void tuple_sort_key(vector<T>&\
    \ a, int k) {\n    if (I < size_t(k)) {\n        using K = tuple_element_t<I,\
    \ T>;\n        if constexpr (is_integral_v<K> && !is_same_v<K, bool>) {\n    \
    \        if (a.size() >= 1024) {\n                using U = make_unsigned_t<K>;\n\
    \                vector<T> tmp = a;\n                for (int shift = 0; shift\
    \ < int(sizeof(K) * 8); shift += 8) {\n                    auto digit = [&](const\
    \ T& x) {\n                        U u = get<I>(x);\n                        if\
    \ constexpr (is_signed_v<K>) u ^= U(1) << (sizeof(K) * 8 - 1);\n             \
    \           return (u >> shift) & 255;\n                    };\n             \
    \       array<size_t, 256> pos{};\n                    for (auto& x : a)\n   \
    \                     ++pos[digit(x)];\n                    size_t s = 0;\n  \
    \                  for (auto& count : pos) {\n                        size_t c\
    \ = count;\n                        count = s;\n                        s += c;\n\
    \                    }\n                    for (auto& x : a)\n              \
    \          tmp[pos[digit(x)]++] = move(x);\n                    a.swap(tmp);\n\
    \                }\n                if constexpr (I > 0) tuple_sort_key<I - 1>(a,\
    \ k);\n                return;\n            }\n        }\n        stable_sort(a.begin(),\
    \ a.end(),\n                    [](const T& x, const T& y) { return get<I>(x)\
    \ < get<I>(y); });\n    }\n    if constexpr (I > 0) tuple_sort_key<I - 1>(a, k);\n\
    }\ntemplate <class T> vector<T>& tuple_sort(vector<T>& a, int k = tuple_size_v<T>)\
    \ {\n    assert(1 <= k && k <= int(tuple_size_v<T>));\n    tuple_sort_key<tuple_size_v<T>\
    \ - 1>(a, k);\n    return a;\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/techniques/TupleSort.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/data_structure/rectangle_sum.cpp
  - library-checker-submitcode/cpp-from-py/data_structure/associative_array.cpp
  - library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_tuple_sort.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/techniques/TupleSort.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/techniques/TupleSort.cpp
- /library/algorithm_library/cpp-from-py/techniques/TupleSort.cpp.html
title: algorithm_library/cpp-from-py/techniques/TupleSort.cpp
---
