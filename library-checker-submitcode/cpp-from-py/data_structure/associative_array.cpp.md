---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/techniques/TupleSort.cpp
    title: algorithm_library/cpp-from-py/techniques/TupleSort.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/associative_array
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/associative_array.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/associative_array\n#line 1 \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\
    \n\n\n#include <bits/stdc++.h>\nusing namespace std;\n\nnamespace tuple_sort_detail\
    \ {\n// \u5404\u6841\u306E\u5EA6\u6570\u306F\u4E26\u3079\u66FF\u3048\u3066\u3082\
    \u5909\u308F\u3089\u306A\u3044\u30021 \u56DE\u306E\u8D70\u67FB\u3067\u307E\u3068\
    \u3081\u3066\u6570\u3048\u308B\u3002\ntemplate <size_t I, class T> void radix_sort(vector<T>&\
    \ a, vector<T>& tmp) {\n    using K = tuple_element_t<I, T>;\n    using U = make_unsigned_t<K>;\n\
    \    auto key = [](const T& x) -> U {\n        U u = get<I>(x);\n        if constexpr\
    \ (is_signed_v<K>) u ^= U(1) << (sizeof(K) * 8 - 1);\n        return u;\n    };\n\
    \    array<array<size_t, 256>, sizeof(K)> hist{};\n    for (const auto& x : a)\
    \ {\n        U u = key(x);\n        for (size_t j = 0; j < sizeof(K); ++j)\n \
    \           ++hist[j][(u >> (j * 8)) & 255];\n    }\n    for (size_t j = 0; j\
    \ < sizeof(K); ++j) {\n        auto& pos = hist[j];\n        auto digit = [&](const\
    \ T& x) { return (key(x) >> (j * 8)) & 255; };\n        if (pos[digit(a.front())]\
    \ == a.size()) continue;\n        size_t s = 0;\n        for (auto& count : pos)\
    \ {\n            size_t c = count;\n            count = s;\n            s += c;\n\
    \        }\n        if (tmp.empty()) tmp = a;\n        for (auto& x : a) tmp[pos[digit(x)]++]\
    \ = move(x);\n        a.swap(tmp);\n    }\n}\n\n// \u5F8C\u308D\u306E\u6210\u5206\
    \u304B\u3089\u5B89\u5B9A\u30BD\u30FC\u30C8\u3002\u5168\u6210\u5206\u3067\u540C\
    \u3058\u4F5C\u696D\u9818\u57DF\u3092\u4F7F\u3046\u3002\ntemplate <size_t I, class\
    \ T> void sort_keys(vector<T>& a, int k, vector<T>& tmp) {\n    if (I < size_t(k))\
    \ {\n        using K = tuple_element_t<I, T>;\n        auto less = [](const T&\
    \ x, const T& y) { return get<I>(x) < get<I>(y); };\n        if constexpr (is_integral_v<K>\
    \ && !is_same_v<K, bool>) {\n            if (a.size() >= 1024)\n             \
    \   radix_sort<I>(a, tmp);\n            else\n                stable_sort(a.begin(),\
    \ a.end(), less);\n        } else {\n            stable_sort(a.begin(), a.end(),\
    \ less);\n        }\n    }\n    if constexpr (I > 0) sort_keys<I - 1>(a, k, tmp);\n\
    }\n}  // namespace tuple_sort_detail\n\ntemplate <size_t I, class T> void tuple_sort_key(vector<T>&\
    \ a, int k) {\n    vector<T> tmp;\n    tuple_sort_detail::sort_keys<I>(a, k, tmp);\n\
    }\ntemplate <class T> vector<T>& tuple_sort(vector<T>& a, int k = tuple_size_v<T>)\
    \ {\n    assert(1 <= k && k <= int(tuple_size_v<T>));\n    tuple_sort_key<tuple_size_v<T>\
    \ - 1>(a, k);\n    return a;\n}\n\n#line 3 \"library-checker-submitcode/cpp-from-py/data_structure/associative_array.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int Q;\n    cin >> Q;\n    vector<pair<long long, long long>> ops;\n    ops.reserve(Q);\n\
    \    vector<long long> ans;\n    for (int i = 0; i < Q; i++) {\n        int t;\n\
    \        long long k;\n        cin >> t >> k;\n        if (t == 0) {\n       \
    \     long long v;\n            cin >> v;\n            ops.emplace_back(k, v);\n\
    \        } else {\n            // \u66F8\u304D\u8FBC\u3080\u5024\u306F\u975E\u8CA0\
    \u306A\u306E\u3067\u3001\u8AAD\u307F\u51FA\u3057\u306F\u51FA\u529B\u5148\u3092\
    \u8CA0\u6570\u3067\u8A18\u9332\u3059\u308B\u3002\n            ops.emplace_back(k,\
    \ ~static_cast<long long>(ans.size()));\n            ans.push_back(0);\n     \
    \   }\n    }\n\n    // \u540C\u3058\u30AD\u30FC\u306E\u64CD\u4F5C\u306F\u5165\u529B\
    \u9806\u306E\u307E\u307E\u51E6\u7406\u3059\u308B\u3002\n    long long prev = -1;\n\
    \    long long value = 0;\n    for (const auto& [key, x] : tuple_sort(ops, 1))\
    \ {\n        if (key != prev) {\n            prev = key;\n            value =\
    \ 0;\n        }\n        if (x < 0) {\n            ans[~x] = value;\n        }\
    \ else {\n            value = x;\n        }\n    }\n    for (long long x : ans)\
    \ cout << x << '\\n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/associative_array\n#include \"\
    algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\n\nint main() {\n   \
    \ ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n    int Q;\n    cin >>\
    \ Q;\n    vector<pair<long long, long long>> ops;\n    ops.reserve(Q);\n    vector<long\
    \ long> ans;\n    for (int i = 0; i < Q; i++) {\n        int t;\n        long\
    \ long k;\n        cin >> t >> k;\n        if (t == 0) {\n            long long\
    \ v;\n            cin >> v;\n            ops.emplace_back(k, v);\n        } else\
    \ {\n            // \u66F8\u304D\u8FBC\u3080\u5024\u306F\u975E\u8CA0\u306A\u306E\
    \u3067\u3001\u8AAD\u307F\u51FA\u3057\u306F\u51FA\u529B\u5148\u3092\u8CA0\u6570\
    \u3067\u8A18\u9332\u3059\u308B\u3002\n            ops.emplace_back(k, ~static_cast<long\
    \ long>(ans.size()));\n            ans.push_back(0);\n        }\n    }\n\n   \
    \ // \u540C\u3058\u30AD\u30FC\u306E\u64CD\u4F5C\u306F\u5165\u529B\u9806\u306E\u307E\
    \u307E\u51E6\u7406\u3059\u308B\u3002\n    long long prev = -1;\n    long long\
    \ value = 0;\n    for (const auto& [key, x] : tuple_sort(ops, 1)) {\n        if\
    \ (key != prev) {\n            prev = key;\n            value = 0;\n        }\n\
    \        if (x < 0) {\n            ans[~x] = value;\n        } else {\n      \
    \      value = x;\n        }\n    }\n    for (long long x : ans) cout << x <<\
    \ '\\n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/techniques/TupleSort.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/associative_array.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/associative_array.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/associative_array.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/associative_array.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/associative_array.cpp
---
