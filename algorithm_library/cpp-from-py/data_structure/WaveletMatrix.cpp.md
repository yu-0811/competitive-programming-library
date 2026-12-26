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
    \ {\n    static int popcnt64(uint64_t x) {\n#ifdef __POPCNT__\n        return\
    \ __builtin_popcountll(x);\n#else\n        x -= (x >> 1) & 0x5555555555555555ULL;\n\
    \        x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);\n\
    \        return (int)((((x + (x >> 4)) & 0x0f0f0f0f0f0f0f0fULL) * 0x0101010101010101ULL)\
    \ >> 56);\n#endif\n    }\n    struct Block {\n        uint64_t bit = 0;\n    \
    \    uint32_t sum = 0;\n    };\n    struct Level {\n        int bit, mid = 0;\n\
    \        vector<Block> blocks;\n        Level(int bit, int n) : bit(bit), blocks((n\
    \ >> 6) + 1) {}\n        int rank0(int r) const {\n            const auto& blk\
    \ = blocks[r >> 6];\n            return (int)blk.sum + popcnt64(blk.bit & ((1ULL\
    \ << (r & 63)) - 1));\n        }\n    };\n\n    int n, m = 0;\n    bool dense\
    \ = false;\n    conditional_t<is_integral_v<T>, T, int> offset = 0;\n    vector<T>\
    \ values;\n    vector<Level> levels;\n\n    int rank(const T& x) const {\n   \
    \     if constexpr (is_integral_v<T>) {\n            if (dense) {\n          \
    \      if (x < offset) return 0;\n                __int128_t d = __int128_t(x)\
    \ - __int128_t(offset);\n                return d >= m ? m : (int)d;\n       \
    \     }\n        }\n        return (int)(lower_bound(values.begin(), values.end(),\
    \ x) - values.begin());\n    }\n    bool matches(int i, const T& x) const {\n\
    \        if constexpr (is_integral_v<T>) {\n            if (dense) return !(x\
    \ < offset) && __int128_t(x) - __int128_t(offset) == i;\n        }\n        return\
    \ !(x < values[i]);\n    }\n    T decode(int i) const {\n        if constexpr\
    \ (is_integral_v<T>) {\n            if (dense) return static_cast<T>(__int128_t(offset)\
    \ + i);\n        }\n        return values[i];\n    }\n\n    explicit WaveletMatrix(const\
    \ vector<T>& data) : n(data.size()) {\n        if (!n) return;\n        vector<int>\
    \ a(n);\n        if constexpr (is_integral_v<T>) {\n            auto [lo_it, hi_it]\
    \ = minmax_element(data.begin(), data.end());\n            __int128_t span = __int128_t(*hi_it)\
    \ - __int128_t(*lo_it);\n            if (span <= 2LL * n) {\n                dense\
    \ = true;\n                offset = *lo_it;\n                m = (int)span + 1;\n\
    \                for (int i = 0; i < n; ++i)\n                    a[i] = (int)(__int128_t(data[i])\
    \ - __int128_t(offset));\n            }\n        }\n        if (!dense) {\n  \
    \          values.reserve(n);\n            if constexpr (is_trivially_copyable_v<T>\
    \ && sizeof(T) <= 16) {\n                vector<pair<T, int>> ord(n);\n      \
    \          for (int i = 0; i < n; ++i) ord[i] = {data[i], i};\n              \
    \  sort(ord.begin(), ord.end(),\n                     [](const auto& x, const\
    \ auto& y) { return x.first < y.first; });\n                for (const auto& [val,\
    \ idx] : ord) {\n                    if (values.empty() || values.back() < val)\
    \ values.push_back(val);\n                    a[idx] = (int)values.size() - 1;\n\
    \                }\n            } else {\n                vector<int> ord(n);\n\
    \                iota(ord.begin(), ord.end(), 0);\n                sort(ord.begin(),\
    \ ord.end(), [&](int i, int j) { return data[i] < data[j]; });\n             \
    \   for (int idx : ord) {\n                    if (values.empty() || values.back()\
    \ < data[idx]) values.push_back(data[idx]);\n                    a[idx] = (int)values.size()\
    \ - 1;\n                }\n            }\n            m = (int)values.size();\n\
    \        }\n        vector<int> ones(n);\n        for (int bit = m > 1 ? 1 <<\
    \ (31 - __builtin_clz(m - 1)) : 0; bit; bit >>= 1) {\n            auto& level\
    \ = levels.emplace_back(bit, n);\n            int z = 0, o = 0;\n            for\
    \ (int i = 0; i < n; ++i) {\n                int x = a[i];\n                if\
    \ (!(x & bit)) {\n                    level.blocks[i >> 6].bit |= 1ULL << (i &\
    \ 63);\n                    a[z++] = x;\n                } else {\n          \
    \          ones[o++] = x;\n                }\n            }\n            uint32_t\
    \ total = 0;\n            for (auto& blk : level.blocks) {\n                blk.sum\
    \ = total;\n                total += (uint32_t)popcnt64(blk.bit);\n          \
    \  }\n            level.mid = (int)total;\n            if (bit > 1 && o > 0) copy_n(ones.begin(),\
    \ o, a.begin() + z);\n        }\n    }\n    T kth_smallest(int l, int r, int k)\
    \ const {\n        assert(0 <= l && l <= r && r <= n && 0 <= k && k < r - l);\n\
    \        int x = 0;\n        for (const auto& level : levels) {\n            int\
    \ a = level.rank0(l), b = level.rank0(r);\n            if (k < b - a) {\n    \
    \            l = a;\n                r = b;\n            } else {\n          \
    \      k -= b - a;\n                x |= level.bit;\n                l += level.mid\
    \ - a;\n                r += level.mid - b;\n            }\n        }\n      \
    \  return decode(x);\n    }\n    T kth_largest(int l, int r, int k) const { return\
    \ kth_smallest(l, r, r - l - 1 - k); }\n    // x \u672A\u6E80\u306E\u500B\u6570\
    \u3068 x \u306E\u500B\u6570\u3092\u540C\u6642\u306B\u6C42\u3081\u308B\u3002\n\
    \    pair<int, int> counts(int l, int r, const T& x) const {\n        assert(0\
    \ <= l && l <= r && r <= n);\n        if (l == r) return {0, 0};\n        int\
    \ i = rank(x);\n        if (i >= m) return {r - l, 0};\n        bool eq = matches(i,\
    \ x);\n        if (i == 0 && !eq) return {0, 0};\n        int less = 0;\n    \
    \    for (const auto& level : levels) {\n            int a = level.rank0(l), b\
    \ = level.rank0(r);\n            if (i & level.bit) {\n                less +=\
    \ b - a;\n                l += level.mid - a;\n                r += level.mid\
    \ - b;\n            } else {\n                l = a;\n                r = b;\n\
    \            }\n            if (l == r) break;\n        }\n        return {less,\
    \ eq ? r - l : 0};\n    }\n    int count(int l, int r, const T& x) const {\n \
    \       assert(0 <= l && l <= r && r <= n);\n        if (l == r) return 0;\n \
    \       int i = rank(x);\n        if (i >= m || !matches(i, x)) return 0;\n  \
    \      for (const auto& level : levels) {\n            int a = level.rank0(l),\
    \ b = level.rank0(r);\n            if (i & level.bit) {\n                l +=\
    \ level.mid - a;\n                r += level.mid - b;\n            } else {\n\
    \                l = a;\n                r = b;\n            }\n            if\
    \ (l == r) return 0;\n        }\n        return r - l;\n    }\n    int count_lt(int\
    \ l, int r, const T& x) const {\n        assert(0 <= l && l <= r && r <= n);\n\
    \        if (l == r) return 0;\n        int i = rank(x);\n        if (i <= 0)\
    \ return 0;\n        if (i >= m) return r - l;\n        int less = 0;\n      \
    \  for (const auto& level : levels) {\n            int a = level.rank0(l), b =\
    \ level.rank0(r);\n            if (i & level.bit) {\n                less += b\
    \ - a;\n                l += level.mid - a;\n                r += level.mid -\
    \ b;\n            } else {\n                l = a;\n                r = b;\n \
    \           }\n            if (l == r) break;\n        }\n        return less;\n\
    \    }\n    int range_freq(int l, int r, const T& lo, const T& hi) const {\n \
    \       return lo < hi ? count_lt(l, r, hi) - count_lt(l, r, lo) : 0;\n    }\n\
    \    optional<T> prev_value(int l, int r, const T& x) const {\n        int k =\
    \ count_lt(l, r, x);\n        if (!k) return nullopt;\n        return kth_smallest(l,\
    \ r, k - 1);\n    }\n    optional<T> next_value(int l, int r, const T& x) const\
    \ {\n        int k = count_lt(l, r, x);\n        if (k == r - l) return nullopt;\n\
    \        return kth_smallest(l, r, k);\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u5EA7\u6A19\u5727\u7E2E\
    \u3057\u305F\u9759\u7684\u914D\u5217\u3002\u534A\u958B\u533A\u9593 [l,r)\u3001\
    \u9806\u4F4D k \u306F 0 \u59CB\u307E\u308A\u3002\ntemplate <class T> struct WaveletMatrix\
    \ {\n    static int popcnt64(uint64_t x) {\n#ifdef __POPCNT__\n        return\
    \ __builtin_popcountll(x);\n#else\n        x -= (x >> 1) & 0x5555555555555555ULL;\n\
    \        x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);\n\
    \        return (int)((((x + (x >> 4)) & 0x0f0f0f0f0f0f0f0fULL) * 0x0101010101010101ULL)\
    \ >> 56);\n#endif\n    }\n    struct Block {\n        uint64_t bit = 0;\n    \
    \    uint32_t sum = 0;\n    };\n    struct Level {\n        int bit, mid = 0;\n\
    \        vector<Block> blocks;\n        Level(int bit, int n) : bit(bit), blocks((n\
    \ >> 6) + 1) {}\n        int rank0(int r) const {\n            const auto& blk\
    \ = blocks[r >> 6];\n            return (int)blk.sum + popcnt64(blk.bit & ((1ULL\
    \ << (r & 63)) - 1));\n        }\n    };\n\n    int n, m = 0;\n    bool dense\
    \ = false;\n    conditional_t<is_integral_v<T>, T, int> offset = 0;\n    vector<T>\
    \ values;\n    vector<Level> levels;\n\n    int rank(const T& x) const {\n   \
    \     if constexpr (is_integral_v<T>) {\n            if (dense) {\n          \
    \      if (x < offset) return 0;\n                __int128_t d = __int128_t(x)\
    \ - __int128_t(offset);\n                return d >= m ? m : (int)d;\n       \
    \     }\n        }\n        return (int)(lower_bound(values.begin(), values.end(),\
    \ x) - values.begin());\n    }\n    bool matches(int i, const T& x) const {\n\
    \        if constexpr (is_integral_v<T>) {\n            if (dense) return !(x\
    \ < offset) && __int128_t(x) - __int128_t(offset) == i;\n        }\n        return\
    \ !(x < values[i]);\n    }\n    T decode(int i) const {\n        if constexpr\
    \ (is_integral_v<T>) {\n            if (dense) return static_cast<T>(__int128_t(offset)\
    \ + i);\n        }\n        return values[i];\n    }\n\n    explicit WaveletMatrix(const\
    \ vector<T>& data) : n(data.size()) {\n        if (!n) return;\n        vector<int>\
    \ a(n);\n        if constexpr (is_integral_v<T>) {\n            auto [lo_it, hi_it]\
    \ = minmax_element(data.begin(), data.end());\n            __int128_t span = __int128_t(*hi_it)\
    \ - __int128_t(*lo_it);\n            if (span <= 2LL * n) {\n                dense\
    \ = true;\n                offset = *lo_it;\n                m = (int)span + 1;\n\
    \                for (int i = 0; i < n; ++i)\n                    a[i] = (int)(__int128_t(data[i])\
    \ - __int128_t(offset));\n            }\n        }\n        if (!dense) {\n  \
    \          values.reserve(n);\n            if constexpr (is_trivially_copyable_v<T>\
    \ && sizeof(T) <= 16) {\n                vector<pair<T, int>> ord(n);\n      \
    \          for (int i = 0; i < n; ++i) ord[i] = {data[i], i};\n              \
    \  sort(ord.begin(), ord.end(),\n                     [](const auto& x, const\
    \ auto& y) { return x.first < y.first; });\n                for (const auto& [val,\
    \ idx] : ord) {\n                    if (values.empty() || values.back() < val)\
    \ values.push_back(val);\n                    a[idx] = (int)values.size() - 1;\n\
    \                }\n            } else {\n                vector<int> ord(n);\n\
    \                iota(ord.begin(), ord.end(), 0);\n                sort(ord.begin(),\
    \ ord.end(), [&](int i, int j) { return data[i] < data[j]; });\n             \
    \   for (int idx : ord) {\n                    if (values.empty() || values.back()\
    \ < data[idx]) values.push_back(data[idx]);\n                    a[idx] = (int)values.size()\
    \ - 1;\n                }\n            }\n            m = (int)values.size();\n\
    \        }\n        vector<int> ones(n);\n        for (int bit = m > 1 ? 1 <<\
    \ (31 - __builtin_clz(m - 1)) : 0; bit; bit >>= 1) {\n            auto& level\
    \ = levels.emplace_back(bit, n);\n            int z = 0, o = 0;\n            for\
    \ (int i = 0; i < n; ++i) {\n                int x = a[i];\n                if\
    \ (!(x & bit)) {\n                    level.blocks[i >> 6].bit |= 1ULL << (i &\
    \ 63);\n                    a[z++] = x;\n                } else {\n          \
    \          ones[o++] = x;\n                }\n            }\n            uint32_t\
    \ total = 0;\n            for (auto& blk : level.blocks) {\n                blk.sum\
    \ = total;\n                total += (uint32_t)popcnt64(blk.bit);\n          \
    \  }\n            level.mid = (int)total;\n            if (bit > 1 && o > 0) copy_n(ones.begin(),\
    \ o, a.begin() + z);\n        }\n    }\n    T kth_smallest(int l, int r, int k)\
    \ const {\n        assert(0 <= l && l <= r && r <= n && 0 <= k && k < r - l);\n\
    \        int x = 0;\n        for (const auto& level : levels) {\n            int\
    \ a = level.rank0(l), b = level.rank0(r);\n            if (k < b - a) {\n    \
    \            l = a;\n                r = b;\n            } else {\n          \
    \      k -= b - a;\n                x |= level.bit;\n                l += level.mid\
    \ - a;\n                r += level.mid - b;\n            }\n        }\n      \
    \  return decode(x);\n    }\n    T kth_largest(int l, int r, int k) const { return\
    \ kth_smallest(l, r, r - l - 1 - k); }\n    // x \u672A\u6E80\u306E\u500B\u6570\
    \u3068 x \u306E\u500B\u6570\u3092\u540C\u6642\u306B\u6C42\u3081\u308B\u3002\n\
    \    pair<int, int> counts(int l, int r, const T& x) const {\n        assert(0\
    \ <= l && l <= r && r <= n);\n        if (l == r) return {0, 0};\n        int\
    \ i = rank(x);\n        if (i >= m) return {r - l, 0};\n        bool eq = matches(i,\
    \ x);\n        if (i == 0 && !eq) return {0, 0};\n        int less = 0;\n    \
    \    for (const auto& level : levels) {\n            int a = level.rank0(l), b\
    \ = level.rank0(r);\n            if (i & level.bit) {\n                less +=\
    \ b - a;\n                l += level.mid - a;\n                r += level.mid\
    \ - b;\n            } else {\n                l = a;\n                r = b;\n\
    \            }\n            if (l == r) break;\n        }\n        return {less,\
    \ eq ? r - l : 0};\n    }\n    int count(int l, int r, const T& x) const {\n \
    \       assert(0 <= l && l <= r && r <= n);\n        if (l == r) return 0;\n \
    \       int i = rank(x);\n        if (i >= m || !matches(i, x)) return 0;\n  \
    \      for (const auto& level : levels) {\n            int a = level.rank0(l),\
    \ b = level.rank0(r);\n            if (i & level.bit) {\n                l +=\
    \ level.mid - a;\n                r += level.mid - b;\n            } else {\n\
    \                l = a;\n                r = b;\n            }\n            if\
    \ (l == r) return 0;\n        }\n        return r - l;\n    }\n    int count_lt(int\
    \ l, int r, const T& x) const {\n        assert(0 <= l && l <= r && r <= n);\n\
    \        if (l == r) return 0;\n        int i = rank(x);\n        if (i <= 0)\
    \ return 0;\n        if (i >= m) return r - l;\n        int less = 0;\n      \
    \  for (const auto& level : levels) {\n            int a = level.rank0(l), b =\
    \ level.rank0(r);\n            if (i & level.bit) {\n                less += b\
    \ - a;\n                l += level.mid - a;\n                r += level.mid -\
    \ b;\n            } else {\n                l = a;\n                r = b;\n \
    \           }\n            if (l == r) break;\n        }\n        return less;\n\
    \    }\n    int range_freq(int l, int r, const T& lo, const T& hi) const {\n \
    \       return lo < hi ? count_lt(l, r, hi) - count_lt(l, r, lo) : 0;\n    }\n\
    \    optional<T> prev_value(int l, int r, const T& x) const {\n        int k =\
    \ count_lt(l, r, x);\n        if (!k) return nullopt;\n        return kth_smallest(l,\
    \ r, k - 1);\n    }\n    optional<T> next_value(int l, int r, const T& x) const\
    \ {\n        int k = count_lt(l, r, x);\n        if (k == r - l) return nullopt;\n\
    \        return kth_smallest(l, r, k);\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_wavelet_matrix.cpp
  - library-checker-submitcode/cpp-from-py/data_structure/range_kth_smallest.cpp
  - library-checker-submitcode/cpp-from-py/data_structure/static_range_count_distinct.cpp
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp
- /library/algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp.html
title: algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp
---
