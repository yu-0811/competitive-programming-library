---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/range_kth_smallest.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/range_kth_smallest.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/static_range_count_distinct.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/static_range_count_distinct.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_wavelet_matrix.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_wavelet_matrix.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5EA7\u6A19\u5727\u7E2E\
    \u3057\u305F\u9759\u7684\u914D\u5217\u3002\u534A\u958B\u533A\u9593 [l,r)\u3001\
    \u9806\u4F4D k \u306F 0 \u59CB\u307E\u308A\u3002\ntemplate <class T> struct WaveletMatrix\
    \ {\n    struct Level {\n        int bit, mid = 0;\n        vector<uint64_t> zeros;\n\
    \        vector<int> prefix;\n        Level(int bit, int n) : bit(bit), zeros(n\
    \ / 64 + 1), prefix(zeros.size()) {}\n        int rank0(int r) const {\n     \
    \       return prefix[r / 64] + __builtin_popcountll(zeros[r / 64] & ((1ULL <<\
    \ (r % 64)) - 1));\n        }\n    };\n    int n;\n    vector<T> values;\n   \
    \ vector<Level> levels;\n    int rank(const T& x) const {\n        return lower_bound(values.begin(),\
    \ values.end(), x) - values.begin();\n    }\n    explicit WaveletMatrix(const\
    \ vector<T>& data) : n(data.size()) {\n        set<T> unique(data.begin(), data.end());\n\
    \        values.assign(unique.begin(), unique.end());\n        vector<int> a(n),\
    \ tmp(n);\n        for (int i = 0; i < n; i++)\n            a[i] = rank(data[i]);\n\
    \        int m = values.size();\n        for (int bit = m > 1 ? 1 << (31 - __builtin_clz(m\
    \ - 1)) : 0; bit; bit >>= 1) {\n            auto& level = levels.emplace_back(bit,\
    \ n);\n            for (int i = 0; i < n; i++)\n                if (!(a[i] & bit))\
    \ level.zeros[i / 64] |= 1ULL << (i % 64);\n            for (int i = 0; i < (int)level.zeros.size();\
    \ i++) {\n                level.prefix[i] = level.mid;\n                level.mid\
    \ += __builtin_popcountll(level.zeros[i]);\n            }\n            int zero\
    \ = 0, one = level.mid;\n            for (int x : a)\n                tmp[x &\
    \ bit ? one++ : zero++] = x;\n            a.swap(tmp);\n        }\n    }\n   \
    \ T kth_smallest(int l, int r, int k) const {\n        assert(0 <= l && l <= r\
    \ && r <= n && 0 <= k && k < r - l);\n        int x = 0;\n        for (auto& level\
    \ : levels) {\n            int a = level.rank0(l), b = level.rank0(r);\n     \
    \       if (k < b - a) {\n                l = a;\n                r = b;\n   \
    \         } else {\n                k -= b - a;\n                x |= level.bit;\n\
    \                l += level.mid - a;\n                r += level.mid - b;\n  \
    \          }\n        }\n        return values[x];\n    }\n    T kth_largest(int\
    \ l, int r, int k) const { return kth_smallest(l, r, r - l - 1 - k); }\n    //\
    \ x \u672A\u6E80\u306E\u500B\u6570\u3068 x \u306E\u500B\u6570\u3092\u540C\u6642\
    \u306B\u6C42\u3081\u308B\u3002\n    pair<int, int> counts(int l, int r, const\
    \ T& x) const {\n        assert(0 <= l && l <= r && r <= n);\n        int i =\
    \ rank(x), less = 0;\n        if (i == (int)values.size()) return {r - l, 0};\n\
    \        for (auto& level : levels) {\n            int a = level.rank0(l), b =\
    \ level.rank0(r);\n            if (i & level.bit) {\n                less += b\
    \ - a;\n                l += level.mid - a;\n                r += level.mid -\
    \ b;\n            } else {\n                l = a;\n                r = b;\n \
    \           }\n        }\n        return {less, values[i] == x ? r - l : 0};\n\
    \    }\n    int count(int l, int r, const T& x) const { return counts(l, r, x).second;\
    \ }\n    int count_lt(int l, int r, const T& x) const { return counts(l, r, x).first;\
    \ }\n    int range_freq(int l, int r, const T& lo, const T& hi) const {\n    \
    \    return lo < hi ? count_lt(l, r, hi) - count_lt(l, r, lo) : 0;\n    }\n  \
    \  optional<T> prev_value(int l, int r, const T& x) const {\n        int k = count_lt(l,\
    \ r, x);\n        if (!k) return nullopt;\n        return kth_smallest(l, r, k\
    \ - 1);\n    }\n    optional<T> next_value(int l, int r, const T& x) const {\n\
    \        int k = count_lt(l, r, x);\n        if (k == r - l) return nullopt;\n\
    \        return kth_smallest(l, r, k);\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5EA7\u6A19\u5727\u7E2E\
    \u3057\u305F\u9759\u7684\u914D\u5217\u3002\u534A\u958B\u533A\u9593 [l,r)\u3001\
    \u9806\u4F4D k \u306F 0 \u59CB\u307E\u308A\u3002\ntemplate <class T> struct WaveletMatrix\
    \ {\n    struct Level {\n        int bit, mid = 0;\n        vector<uint64_t> zeros;\n\
    \        vector<int> prefix;\n        Level(int bit, int n) : bit(bit), zeros(n\
    \ / 64 + 1), prefix(zeros.size()) {}\n        int rank0(int r) const {\n     \
    \       return prefix[r / 64] + __builtin_popcountll(zeros[r / 64] & ((1ULL <<\
    \ (r % 64)) - 1));\n        }\n    };\n    int n;\n    vector<T> values;\n   \
    \ vector<Level> levels;\n    int rank(const T& x) const {\n        return lower_bound(values.begin(),\
    \ values.end(), x) - values.begin();\n    }\n    explicit WaveletMatrix(const\
    \ vector<T>& data) : n(data.size()) {\n        set<T> unique(data.begin(), data.end());\n\
    \        values.assign(unique.begin(), unique.end());\n        vector<int> a(n),\
    \ tmp(n);\n        for (int i = 0; i < n; i++)\n            a[i] = rank(data[i]);\n\
    \        int m = values.size();\n        for (int bit = m > 1 ? 1 << (31 - __builtin_clz(m\
    \ - 1)) : 0; bit; bit >>= 1) {\n            auto& level = levels.emplace_back(bit,\
    \ n);\n            for (int i = 0; i < n; i++)\n                if (!(a[i] & bit))\
    \ level.zeros[i / 64] |= 1ULL << (i % 64);\n            for (int i = 0; i < (int)level.zeros.size();\
    \ i++) {\n                level.prefix[i] = level.mid;\n                level.mid\
    \ += __builtin_popcountll(level.zeros[i]);\n            }\n            int zero\
    \ = 0, one = level.mid;\n            for (int x : a)\n                tmp[x &\
    \ bit ? one++ : zero++] = x;\n            a.swap(tmp);\n        }\n    }\n   \
    \ T kth_smallest(int l, int r, int k) const {\n        assert(0 <= l && l <= r\
    \ && r <= n && 0 <= k && k < r - l);\n        int x = 0;\n        for (auto& level\
    \ : levels) {\n            int a = level.rank0(l), b = level.rank0(r);\n     \
    \       if (k < b - a) {\n                l = a;\n                r = b;\n   \
    \         } else {\n                k -= b - a;\n                x |= level.bit;\n\
    \                l += level.mid - a;\n                r += level.mid - b;\n  \
    \          }\n        }\n        return values[x];\n    }\n    T kth_largest(int\
    \ l, int r, int k) const { return kth_smallest(l, r, r - l - 1 - k); }\n    //\
    \ x \u672A\u6E80\u306E\u500B\u6570\u3068 x \u306E\u500B\u6570\u3092\u540C\u6642\
    \u306B\u6C42\u3081\u308B\u3002\n    pair<int, int> counts(int l, int r, const\
    \ T& x) const {\n        assert(0 <= l && l <= r && r <= n);\n        int i =\
    \ rank(x), less = 0;\n        if (i == (int)values.size()) return {r - l, 0};\n\
    \        for (auto& level : levels) {\n            int a = level.rank0(l), b =\
    \ level.rank0(r);\n            if (i & level.bit) {\n                less += b\
    \ - a;\n                l += level.mid - a;\n                r += level.mid -\
    \ b;\n            } else {\n                l = a;\n                r = b;\n \
    \           }\n        }\n        return {less, values[i] == x ? r - l : 0};\n\
    \    }\n    int count(int l, int r, const T& x) const { return counts(l, r, x).second;\
    \ }\n    int count_lt(int l, int r, const T& x) const { return counts(l, r, x).first;\
    \ }\n    int range_freq(int l, int r, const T& lo, const T& hi) const {\n    \
    \    return lo < hi ? count_lt(l, r, hi) - count_lt(l, r, lo) : 0;\n    }\n  \
    \  optional<T> prev_value(int l, int r, const T& x) const {\n        int k = count_lt(l,\
    \ r, x);\n        if (!k) return nullopt;\n        return kth_smallest(l, r, k\
    \ - 1);\n    }\n    optional<T> next_value(int l, int r, const T& x) const {\n\
    \        int k = count_lt(l, r, x);\n        if (k == r - l) return nullopt;\n\
    \        return kth_smallest(l, r, k);\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/data_structure/static_range_count_distinct.cpp
  - library-checker-submitcode/cpp-from-py/data_structure/range_kth_smallest.cpp
  - library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_wavelet_matrix.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp
- /library/algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp.html
title: algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp
---
