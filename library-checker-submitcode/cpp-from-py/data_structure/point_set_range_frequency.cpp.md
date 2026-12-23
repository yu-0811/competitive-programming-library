---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp
    title: algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/SortedSet.cpp
    title: algorithm_library/cpp-from-py/data_structure/SortedSet.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/point_set_range_frequency
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/point_set_range_frequency.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/point_set_range_frequency\n#line\
    \ 1 \"algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp\"\n#include\
    \ <bits/stdc++.h>\n#ifndef CPP_FROM_PY_SORTED_MULTISET\n#define CPP_FROM_PY_SORTED_MULTISET\n\
    using namespace std;\n\n// \u5E73\u65B9\u5206\u5272\u30D0\u30B1\u30C3\u30C8\u914D\
    \u5217\u306B\u3088\u308B\u9806\u5E8F\u4ED8\u304D\u96C6\u5408 / \u591A\u91CD\u96C6\
    \u5408\u3002\ntemplate <class T = long long, bool Multi = true> struct SortedBucketSet\
    \ {\n    static constexpr int BUCKET_RATIO = 16;\n    static constexpr int SPLIT_RATIO\
    \ = 24;\n    vector<vector<T>> buckets;\n    int n = 0;\n\n    SortedBucketSet()\
    \ = default;\n    explicit SortedBucketSet(vector<T> a) {\n        sort(a.begin(),\
    \ a.end());\n        if constexpr (!Multi) a.erase(unique(a.begin(), a.end()),\
    \ a.end());\n        n = (int)a.size();\n        if (!n) return;\n        int\
    \ k = (int)ceil(sqrt(n / double(BUCKET_RATIO)));\n        buckets.reserve(k);\n\
    \        for (int i = 0; i < k; ++i) {\n            int l = (int)(1LL * n * i\
    \ / k), r = (int)(1LL * n * (i + 1) / k);\n            buckets.emplace_back(make_move_iterator(a.begin()\
    \ + l),\n                                 make_move_iterator(a.begin() + r));\n\
    \        }\n    }\n\n    struct const_iterator {\n        const SortedBucketSet*\
    \ owner;\n        size_t b, i;\n        const T& operator*() const { return owner->buckets[b][i];\
    \ }\n        const_iterator& operator++() {\n            if (++i == owner->buckets[b].size())\
    \ {\n                ++b;\n                i = 0;\n            }\n           \
    \ return *this;\n        }\n        bool operator!=(const const_iterator& other)\
    \ const { return b != other.b || i != other.i; }\n        bool operator==(const\
    \ const_iterator& other) const { return !(*this != other); }\n    };\n    const_iterator\
    \ begin() const { return {this, 0, 0}; }\n    const_iterator end() const { return\
    \ {this, buckets.size(), 0}; }\n\n    int size() const { return n; }\n    bool\
    \ empty() const { return !n; }\n\n    int find_bucket(const T& x) const {\n  \
    \      int l = 0, r = (int)buckets.size() - 1;\n        while (l < r) {\n    \
    \        int m = (l + r) >> 1;\n            if (buckets[m].back() < x)\n     \
    \           l = m + 1;\n            else\n                r = m;\n        }\n\
    \        return l;\n    }\n\n    int index(const T& x) const {\n        if (!n\
    \ || buckets.back().back() < x) return n;\n        int b = find_bucket(x), ans\
    \ = 0;\n        for (int i = 0; i < b; ++i) ans += (int)buckets[i].size();\n \
    \       const auto& a = buckets[b];\n        return ans + int(lower_bound(a.begin(),\
    \ a.end(), x) - a.begin());\n    }\n\n    int index_right(const T& x) const {\n\
    \        if (!n || !(x < buckets.back().back())) return n;\n        int l = 0,\
    \ r = (int)buckets.size() - 1;\n        while (l < r) {\n            int m = (l\
    \ + r) >> 1;\n            if (x < buckets[m].back())\n                r = m;\n\
    \            else\n                l = m + 1;\n        }\n        int ans = 0;\n\
    \        for (int i = 0; i < l; ++i) ans += (int)buckets[i].size();\n        const\
    \ auto& a = buckets[l];\n        return ans + int(upper_bound(a.begin(), a.end(),\
    \ x) - a.begin());\n    }\n\n    bool contains(const T& x) const {\n        if\
    \ (!n) return false;\n        const auto& a = buckets[find_bucket(x)];\n     \
    \   auto it = lower_bound(a.begin(), a.end(), x);\n        return it != a.end()\
    \ && !(x < *it);\n    }\n\n    int count(const T& x) const {\n        if constexpr\
    \ (!Multi) return contains(x) ? 1 : 0;\n        return index_right(x) - index(x);\n\
    \    }\n\n    bool add(const T& x) {\n        if (!n) {\n            buckets.push_back({x});\n\
    \            n = 1;\n            return true;\n        }\n        int b = find_bucket(x);\n\
    \        auto& a = buckets[b];\n        auto it = lower_bound(a.begin(), a.end(),\
    \ x);\n        if constexpr (!Multi) {\n            if (it != a.end() && !(x <\
    \ *it)) return false;\n        }\n        a.insert(it, x);\n        ++n;\n   \
    \     if (a.size() > buckets.size() * SPLIT_RATIO) {\n            size_t mid =\
    \ a.size() >> 1;\n            vector<T> right(make_move_iterator(a.begin() + mid),\
    \ make_move_iterator(a.end()));\n            a.erase(a.begin() + mid, a.end());\n\
    \            buckets.insert(buckets.begin() + b + 1, move(right));\n        }\n\
    \        return true;\n    }\n\n    bool discard(const T& x) {\n        if (!n)\
    \ return false;\n        int b = find_bucket(x);\n        auto& a = buckets[b];\n\
    \        auto it = lower_bound(a.begin(), a.end(), x);\n        if (it == a.end()\
    \ || x < *it) return false;\n        a.erase(it);\n        --n;\n        if (a.empty())\
    \ buckets.erase(buckets.begin() + b);\n        return true;\n    }\n\n    pair<int,\
    \ int> locate(int i) const {\n        if (i < 0) i += n;\n        if (i < 0 ||\
    \ i >= n) throw out_of_range(\"SortedMultiset\");\n        if (i < n / 2) {\n\
    \            for (int b = 0; b < (int)buckets.size(); ++b) {\n               \
    \ int sz = (int)buckets[b].size();\n                if (i < sz) return {b, i};\n\
    \                i -= sz;\n            }\n        } else {\n            int rem\
    \ = n - i;\n            for (int b = (int)buckets.size() - 1; b >= 0; --b) {\n\
    \                int sz = (int)buckets[b].size();\n                if (rem <=\
    \ sz) return {b, sz - rem};\n                rem -= sz;\n            }\n     \
    \   }\n        throw out_of_range(\"SortedMultiset\");\n    }\n\n    T operator[](int\
    \ i) const {\n        auto [b, j] = locate(i);\n        return buckets[b][j];\n\
    \    }\n\n    T pop(int i = -1) {\n        auto [b, j] = locate(i);\n        auto&\
    \ a = buckets[b];\n        T res = move(a[j]);\n        a.erase(a.begin() + j);\n\
    \        --n;\n        if (a.empty()) buckets.erase(buckets.begin() + b);\n  \
    \      return res;\n    }\n\n    optional<T> kth(int i) const {\n        if (i\
    \ < 0 || i >= n) return nullopt;\n        return (*this)[i];\n    }\n\n    optional<T>\
    \ lt(const T& x) const {\n        if (!n || !(buckets[0][0] < x)) return nullopt;\n\
    \        int l = 0, r = (int)buckets.size() - 1;\n        while (l < r) {\n  \
    \          int m = (l + r + 1) >> 1;\n            if (buckets[m][0] < x)\n   \
    \             l = m;\n            else\n                r = m - 1;\n        }\n\
    \        const auto& a = buckets[l];\n        return *(lower_bound(a.begin(),\
    \ a.end(), x) - 1);\n    }\n\n    optional<T> le(const T& x) const {\n       \
    \ if (!n || x < buckets[0][0]) return nullopt;\n        int l = 0, r = (int)buckets.size()\
    \ - 1;\n        while (l < r) {\n            int m = (l + r + 1) >> 1;\n     \
    \       if (!(x < buckets[m][0]))\n                l = m;\n            else\n\
    \                r = m - 1;\n        }\n        const auto& a = buckets[l];\n\
    \        return *(upper_bound(a.begin(), a.end(), x) - 1);\n    }\n\n    optional<T>\
    \ gt(const T& x) const {\n        if (!n || !(x < buckets.back().back())) return\
    \ nullopt;\n        int l = 0, r = (int)buckets.size() - 1;\n        while (l\
    \ < r) {\n            int m = (l + r) >> 1;\n            if (x < buckets[m].back())\n\
    \                r = m;\n            else\n                l = m + 1;\n      \
    \  }\n        const auto& a = buckets[l];\n        return *upper_bound(a.begin(),\
    \ a.end(), x);\n    }\n\n    optional<T> ge(const T& x) const {\n        if (!n\
    \ || buckets.back().back() < x) return nullopt;\n        const auto& a = buckets[find_bucket(x)];\n\
    \        return *lower_bound(a.begin(), a.end(), x);\n    }\n};\n\ntemplate <class\
    \ T = long long> struct SortedMultiset : SortedBucketSet<T, true> {\n    using\
    \ SortedBucketSet<T, true>::SortedBucketSet;\n};\n#endif\n#line 2 \"algorithm_library/cpp-from-py/data_structure/SortedSet.cpp\"\
    \ntemplate <class T = long long> struct SortedSet : SortedBucketSet<T, false>\
    \ {\n    using SortedBucketSet<T, false>::SortedBucketSet;\n};\n#line 3 \"library-checker-submitcode/cpp-from-py/data_structure/point_set_range_frequency.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n, q;\n    cin >> n >> q;\n    vector<int> a(n);\n    unordered_map<int,\
    \ vector<int>> init_pos;\n    init_pos.reserve(n * 2 + 1);\n    for (int i = 0;\
    \ i < n; i++) {\n        cin >> a[i];\n        init_pos[a[i]].push_back(i);\n\
    \    }\n    unordered_map<int, SortedSet<int>> pos;\n    pos.reserve((n + q) *\
    \ 2 + 1);\n    for (auto& [x, idxs] : init_pos) {\n        pos.emplace(x, SortedSet<int>(idxs));\n\
    \    }\n\n    for (int i = 0; i < q; i++) {\n        int t;\n        cin >> t;\n\
    \        if (t == 0) {\n            int k, v;\n            cin >> k >> v;\n  \
    \          int old = a[k];\n            if (old == v) continue;\n            pos[old].discard(k);\n\
    \            a[k] = v;\n            pos[v].add(k);\n        } else {\n       \
    \     int l, r, x;\n            cin >> l >> r >> x;\n            auto it = pos.find(x);\n\
    \            if (it == pos.end()) {\n                cout << 0 << '\\n';\n   \
    \         } else {\n                cout << it->second.index(r) - it->second.index(l)\
    \ << '\\n';\n            }\n        }\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/point_set_range_frequency\n#include\
    \ \"algorithm_library/cpp-from-py/data_structure/SortedSet.cpp\"\n\nint main()\
    \ {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n    int n, q;\n\
    \    cin >> n >> q;\n    vector<int> a(n);\n    unordered_map<int, vector<int>>\
    \ init_pos;\n    init_pos.reserve(n * 2 + 1);\n    for (int i = 0; i < n; i++)\
    \ {\n        cin >> a[i];\n        init_pos[a[i]].push_back(i);\n    }\n    unordered_map<int,\
    \ SortedSet<int>> pos;\n    pos.reserve((n + q) * 2 + 1);\n    for (auto& [x,\
    \ idxs] : init_pos) {\n        pos.emplace(x, SortedSet<int>(idxs));\n    }\n\n\
    \    for (int i = 0; i < q; i++) {\n        int t;\n        cin >> t;\n      \
    \  if (t == 0) {\n            int k, v;\n            cin >> k >> v;\n        \
    \    int old = a[k];\n            if (old == v) continue;\n            pos[old].discard(k);\n\
    \            a[k] = v;\n            pos[v].add(k);\n        } else {\n       \
    \     int l, r, x;\n            cin >> l >> r >> x;\n            auto it = pos.find(x);\n\
    \            if (it == pos.end()) {\n                cout << 0 << '\\n';\n   \
    \         } else {\n                cout << it->second.index(r) - it->second.index(l)\
    \ << '\\n';\n            }\n        }\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/SortedSet.cpp
  - algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/point_set_range_frequency.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/point_set_range_frequency.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/point_set_range_frequency.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/point_set_range_frequency.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/point_set_range_frequency.cpp
---
