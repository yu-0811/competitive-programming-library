---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_positions.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_positions.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> auto range_frequency(const\
    \ vector<T>& data) {\n    int n = (int)data.size();\n    vector<T> values;\n \
    \   vector<int> offsets, indices;\n    if (n > 0) {\n        vector<pair<T, int>>\
    \ ord(n);\n        for (int i = 0; i < n; ++i) ord[i] = {data[i], i};\n      \
    \  sort(ord.begin(), ord.end());\n        values.reserve(n);\n        offsets.reserve(n\
    \ + 1);\n        indices.resize(n);\n        for (int i = 0; i < n; ++i) {\n \
    \           if (values.empty() || values.back() < ord[i].first) {\n          \
    \      values.push_back(ord[i].first);\n                offsets.push_back(i);\n\
    \            }\n            indices[i] = ord[i].second;\n        }\n        offsets.push_back(n);\n\
    \    }\n    return [values = move(values), offsets = move(offsets),\n        \
    \    indices = move(indices)](int l, int r, const T& x) -> int {\n        if (l\
    \ >= r) return 0;\n        auto it = lower_bound(values.begin(), values.end(),\
    \ x);\n        if (it == values.end() || x < *it) return 0;\n        int id =\
    \ (int)(it - values.begin());\n        auto beg = indices.begin() + offsets[id];\n\
    \        auto end = indices.begin() + offsets[id + 1];\n        if (end - beg\
    \ == 1) return (*beg >= l && *beg < r) ? 1 : 0;\n        return (int)(lower_bound(beg,\
    \ end, r) - lower_bound(beg, end, l));\n    };\n}\n\n// \u30BD\u30FC\u30C8\u6E08\
    \u307F\u914D\u5217\u3068\u5143\u6DFB\u5B57\u306E\u30D3\u30C3\u30C8\u30D9\u30AF\
    \u30C8\u30EB\u6728\u3067\u533A\u9593\u5185\u306E\u5024\u57DF\u500B\u6570\u3092\
    \ O(log n) \u3067\u6C42\u3081\u308B\u3002\ntemplate <class T> struct MergeSortTree\
    \ {\n    static int popcnt64(uint64_t x) {\n#ifdef __POPCNT__\n        return\
    \ __builtin_popcountll(x);\n#else\n        x -= (x >> 1) & 0x5555555555555555ULL;\n\
    \        x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);\n\
    \        return (int)((((x + (x >> 4)) & 0x0f0f0f0f0f0f0f0fULL) * 0x0101010101010101ULL)\
    \ >> 56);\n#endif\n    }\n    struct Block {\n        uint64_t bit = 0;\n    \
    \    uint32_t sum = 0;\n    };\n    struct Level {\n        int bit, mid = 0;\n\
    \        vector<Block> blocks;\n        Level(int bit, int n) : bit(bit), blocks((n\
    \ >> 6) + 1) {}\n        int rank0(int r) const {\n            const auto& blk\
    \ = blocks[r >> 6];\n            return (int)blk.sum + popcnt64(blk.bit & ((1ULL\
    \ << (r & 63)) - 1));\n        }\n    };\n\n    int n = 0;\n    vector<T> values;\n\
    \    vector<int> pos;\n    vector<Level> levels;\n\n    explicit MergeSortTree(const\
    \ vector<T>& a) : n(a.size()) {\n        if (!n) return;\n        vector<pair<T,\
    \ int>> ord(n);\n        for (int i = 0; i < n; ++i) ord[i] = {a[i], i};\n   \
    \     sort(ord.begin(), ord.end());\n        values.reserve(n);\n        pos.resize(n);\n\
    \        for (int i = 0; i < n; ++i) {\n            values.push_back(move(ord[i].first));\n\
    \            pos[i] = ord[i].second;\n        }\n        vector<int> cur = pos,\
    \ ones(n);\n        for (int bit = n > 1 ? 1 << (31 - __builtin_clz(n - 1)) :\
    \ 0; bit; bit >>= 1) {\n            auto& level = levels.emplace_back(bit, n);\n\
    \            int z = 0, o = 0;\n            for (int i = 0; i < n; ++i) {\n  \
    \              int x = cur[i];\n                if (!(x & bit)) {\n          \
    \          level.blocks[i >> 6].bit |= 1ULL << (i & 63);\n                   \
    \ cur[z++] = x;\n                } else {\n                    ones[o++] = x;\n\
    \                }\n            }\n            uint32_t total = 0;\n         \
    \   for (auto& blk : level.blocks) {\n                blk.sum = total;\n     \
    \           total += (uint32_t)popcnt64(blk.bit);\n            }\n           \
    \ level.mid = (int)total;\n            if (bit > 1 && o > 0) copy_n(ones.begin(),\
    \ o, cur.begin() + z);\n        }\n    }\n\n    int count_pos_lt(int lo, int hi,\
    \ int bound) const {\n        if (lo >= hi || bound <= 0) return 0;\n        if\
    \ (bound >= n) return hi - lo;\n        int less = 0;\n        for (const auto&\
    \ level : levels) {\n            int a = level.rank0(lo), b = level.rank0(hi);\n\
    \            if (bound & level.bit) {\n                less += b - a;\n      \
    \          lo += level.mid - a;\n                hi += level.mid - b;\n      \
    \      } else {\n                lo = a;\n                hi = b;\n          \
    \  }\n            if (lo == hi) break;\n        }\n        return less;\n    }\n\
    \n    int count_pos_range(int lo, int hi, int l, int r) const {\n        if (lo\
    \ >= hi) return 0;\n        if (l == 0 && r == n) return hi - lo;\n        if\
    \ (hi - lo <= 16) {\n            int ans = 0;\n            for (int i = lo; i\
    \ < hi; ++i) ans += (pos[i] >= l && pos[i] < r);\n            return ans;\n  \
    \      }\n        return count_pos_lt(lo, hi, r) - count_pos_lt(lo, hi, l);\n\
    \    }\n\n    int query_leq(int l, int r, const T& x) const {\n        l = max(l,\
    \ 0);\n        r = min(r, n);\n        if (l >= r) return 0;\n        int hi =\
    \ (int)(upper_bound(values.begin(), values.end(), x) - values.begin());\n    \
    \    return count_pos_range(0, hi, l, r);\n    }\n\n    int query_range(int l,\
    \ int r, const T& a, const T& b) const {\n        l = max(l, 0);\n        r =\
    \ min(r, n);\n        if (l >= r || !(a < b)) return 0;\n        int lo = (int)(lower_bound(values.begin(),\
    \ values.end(), a) - values.begin());\n        if (lo == n || !(values[lo] < b))\
    \ return 0;\n        int hi = (int)(lower_bound(values.begin() + lo + 1, values.end(),\
    \ b) - values.begin());\n        return count_pos_range(lo, hi, l, r);\n    }\n\
    };\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\ntemplate <class T> auto\
    \ range_frequency(const vector<T>& data) {\n    int n = (int)data.size();\n  \
    \  vector<T> values;\n    vector<int> offsets, indices;\n    if (n > 0) {\n  \
    \      vector<pair<T, int>> ord(n);\n        for (int i = 0; i < n; ++i) ord[i]\
    \ = {data[i], i};\n        sort(ord.begin(), ord.end());\n        values.reserve(n);\n\
    \        offsets.reserve(n + 1);\n        indices.resize(n);\n        for (int\
    \ i = 0; i < n; ++i) {\n            if (values.empty() || values.back() < ord[i].first)\
    \ {\n                values.push_back(ord[i].first);\n                offsets.push_back(i);\n\
    \            }\n            indices[i] = ord[i].second;\n        }\n        offsets.push_back(n);\n\
    \    }\n    return [values = move(values), offsets = move(offsets),\n        \
    \    indices = move(indices)](int l, int r, const T& x) -> int {\n        if (l\
    \ >= r) return 0;\n        auto it = lower_bound(values.begin(), values.end(),\
    \ x);\n        if (it == values.end() || x < *it) return 0;\n        int id =\
    \ (int)(it - values.begin());\n        auto beg = indices.begin() + offsets[id];\n\
    \        auto end = indices.begin() + offsets[id + 1];\n        if (end - beg\
    \ == 1) return (*beg >= l && *beg < r) ? 1 : 0;\n        return (int)(lower_bound(beg,\
    \ end, r) - lower_bound(beg, end, l));\n    };\n}\n\n// \u30BD\u30FC\u30C8\u6E08\
    \u307F\u914D\u5217\u3068\u5143\u6DFB\u5B57\u306E\u30D3\u30C3\u30C8\u30D9\u30AF\
    \u30C8\u30EB\u6728\u3067\u533A\u9593\u5185\u306E\u5024\u57DF\u500B\u6570\u3092\
    \ O(log n) \u3067\u6C42\u3081\u308B\u3002\ntemplate <class T> struct MergeSortTree\
    \ {\n    static int popcnt64(uint64_t x) {\n#ifdef __POPCNT__\n        return\
    \ __builtin_popcountll(x);\n#else\n        x -= (x >> 1) & 0x5555555555555555ULL;\n\
    \        x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);\n\
    \        return (int)((((x + (x >> 4)) & 0x0f0f0f0f0f0f0f0fULL) * 0x0101010101010101ULL)\
    \ >> 56);\n#endif\n    }\n    struct Block {\n        uint64_t bit = 0;\n    \
    \    uint32_t sum = 0;\n    };\n    struct Level {\n        int bit, mid = 0;\n\
    \        vector<Block> blocks;\n        Level(int bit, int n) : bit(bit), blocks((n\
    \ >> 6) + 1) {}\n        int rank0(int r) const {\n            const auto& blk\
    \ = blocks[r >> 6];\n            return (int)blk.sum + popcnt64(blk.bit & ((1ULL\
    \ << (r & 63)) - 1));\n        }\n    };\n\n    int n = 0;\n    vector<T> values;\n\
    \    vector<int> pos;\n    vector<Level> levels;\n\n    explicit MergeSortTree(const\
    \ vector<T>& a) : n(a.size()) {\n        if (!n) return;\n        vector<pair<T,\
    \ int>> ord(n);\n        for (int i = 0; i < n; ++i) ord[i] = {a[i], i};\n   \
    \     sort(ord.begin(), ord.end());\n        values.reserve(n);\n        pos.resize(n);\n\
    \        for (int i = 0; i < n; ++i) {\n            values.push_back(move(ord[i].first));\n\
    \            pos[i] = ord[i].second;\n        }\n        vector<int> cur = pos,\
    \ ones(n);\n        for (int bit = n > 1 ? 1 << (31 - __builtin_clz(n - 1)) :\
    \ 0; bit; bit >>= 1) {\n            auto& level = levels.emplace_back(bit, n);\n\
    \            int z = 0, o = 0;\n            for (int i = 0; i < n; ++i) {\n  \
    \              int x = cur[i];\n                if (!(x & bit)) {\n          \
    \          level.blocks[i >> 6].bit |= 1ULL << (i & 63);\n                   \
    \ cur[z++] = x;\n                } else {\n                    ones[o++] = x;\n\
    \                }\n            }\n            uint32_t total = 0;\n         \
    \   for (auto& blk : level.blocks) {\n                blk.sum = total;\n     \
    \           total += (uint32_t)popcnt64(blk.bit);\n            }\n           \
    \ level.mid = (int)total;\n            if (bit > 1 && o > 0) copy_n(ones.begin(),\
    \ o, cur.begin() + z);\n        }\n    }\n\n    int count_pos_lt(int lo, int hi,\
    \ int bound) const {\n        if (lo >= hi || bound <= 0) return 0;\n        if\
    \ (bound >= n) return hi - lo;\n        int less = 0;\n        for (const auto&\
    \ level : levels) {\n            int a = level.rank0(lo), b = level.rank0(hi);\n\
    \            if (bound & level.bit) {\n                less += b - a;\n      \
    \          lo += level.mid - a;\n                hi += level.mid - b;\n      \
    \      } else {\n                lo = a;\n                hi = b;\n          \
    \  }\n            if (lo == hi) break;\n        }\n        return less;\n    }\n\
    \n    int count_pos_range(int lo, int hi, int l, int r) const {\n        if (lo\
    \ >= hi) return 0;\n        if (l == 0 && r == n) return hi - lo;\n        if\
    \ (hi - lo <= 16) {\n            int ans = 0;\n            for (int i = lo; i\
    \ < hi; ++i) ans += (pos[i] >= l && pos[i] < r);\n            return ans;\n  \
    \      }\n        return count_pos_lt(lo, hi, r) - count_pos_lt(lo, hi, l);\n\
    \    }\n\n    int query_leq(int l, int r, const T& x) const {\n        l = max(l,\
    \ 0);\n        r = min(r, n);\n        if (l >= r) return 0;\n        int hi =\
    \ (int)(upper_bound(values.begin(), values.end(), x) - values.begin());\n    \
    \    return count_pos_range(0, hi, l, r);\n    }\n\n    int query_range(int l,\
    \ int r, const T& a, const T& b) const {\n        l = max(l, 0);\n        r =\
    \ min(r, n);\n        if (l >= r || !(a < b)) return 0;\n        int lo = (int)(lower_bound(values.begin(),\
    \ values.end(), a) - values.begin());\n        if (lo == n || !(values[lo] < b))\
    \ return 0;\n        int hi = (int)(lower_bound(values.begin() + lo + 1, values.end(),\
    \ b) - values.begin());\n        return count_pos_range(lo, hi, l, r);\n    }\n\
    };\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency_positions.cpp
  - library-checker-submitcode/cpp-from-py/data_structure/static_range_frequency.cpp
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp
- /library/algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp.html
title: algorithm_library/cpp-from-py/data_structure/MargeSortTree.cpp
---
