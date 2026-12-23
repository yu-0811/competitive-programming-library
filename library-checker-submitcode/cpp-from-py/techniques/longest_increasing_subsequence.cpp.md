---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
    title: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/techniques/Compression.cpp
    title: algorithm_library/cpp-from-py/techniques/Compression.cpp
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
    - https://judge.yosupo.jp/problem/longest_increasing_subsequence
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/techniques/longest_increasing_subsequence.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/longest_increasing_subsequence\n\
    #line 1 \"algorithm_library/cpp-from-py/data_structure/Segtree.cpp\"\n#include\
    \ <bits/stdc++.h>\n#ifndef CPP_FROM_PY_SEGTREE\n#define CPP_FROM_PY_SEGTREE\n\
    using namespace std;\n\nnamespace segtree_detail {\n// \u8449\u306E\u6DFB\u5B57\
    \u3067 l < r\u3002\u6700\u4E0A\u4F4D\u306E\u7570\u306A\u308B\u30D3\u30C3\u30C8\
    \u3067\u533A\u9593\u3092\u4E8C\u5206\u3059\u308B\u3002\n// \u4E21\u5074\u306E\u9577\
    \u3055\u306E\u7ACB\u3063\u305F\u30D3\u30C3\u30C8\u304C\u7BC0\u70B9\u306E\u5E45\
    \u3092\u8868\u3059\u3002\u5DE6\u53F3\u3068\u3082\u5916\u5074\u304B\u3089\u9806\
    \u306B\u5217\u6319\u3059\u308B\u3002\ntemplate <class Left, class Right>\nvoid\
    \ cover(int l, int r, Left left, Right right) {\n    int h = 31 - __builtin_clz(l\
    \ ^ r), mid = (r >> h) << h;\n    for (int w = mid - l; w; w &= w - 1) left((mid\
    \ - w) >> __builtin_ctz(w));\n    for (int w = r - mid; w; w &= w - 1) right(((mid\
    \ + w) >> __builtin_ctz(w)) - 1);\n}\n}  // namespace segtree_detail\n\n// 0-index\u3001\
    \u534A\u958B\u533A\u9593 [l,r)\u3002check(e) \u306F\u771F\u3067\u5358\u8ABF\u3068\
    \u3059\u308B\u3002\ntemplate <class T, class Op> struct segtree {\n    int n,\
    \ z = 1;\n    Op op;\n    T e;\n    vector<T> d;\n    segtree(const vector<T>&\
    \ v, Op op, T e) : n(v.size()), op(op), e(e) {\n        while (z < n)\n      \
    \      z *= 2;\n        d.assign(2 * z, e);\n        copy(v.begin(), v.end(),\
    \ d.begin() + z);\n        for (int i = z - 1; i; i--)\n            pull(i);\n\
    \    }\n    void pull(int i) { d[i] = op(d[2 * i], d[2 * i + 1]); }\n    void\
    \ set(int p, T x) {\n        assert(0 <= p && p < n);\n        p += z;\n     \
    \   d[p] = x;\n        while (p > 1)\n            pull(p >>= 1);\n    }\n    T\
    \ get(int p) const {\n        assert(0 <= p && p < n);\n        return d[z + p];\n\
    \    }\n    void add(int p, T x) { set(p, get(p) + x); }\n    T prod(int l, int\
    \ r) const {\n        assert(0 <= l && l <= r && r <= n);\n        if (l == r)\
    \ return e;\n        if (l == 0 && r == n) return all_prod();\n        T a = e,\
    \ b = e;\n        segtree_detail::cover(l + z, r + z, [&](int i) { a = op(a, d[i]);\
    \ },\n                              [&](int i) { b = op(d[i], b); });\n      \
    \  return op(a, b);\n    }\n    T all_prod() const { return d[1]; }\n    template\
    \ <class Check> int max_right(int l, Check check) const {\n        assert(0 <=\
    \ l && l <= n && check(e));\n        if (l == n) return n;\n        T acc = e;\n\
    \        l += z;\n        do {\n            while (!(l & 1))\n               \
    \ l /= 2;\n            T next = op(acc, d[l]);\n            if (!check(next))\
    \ {\n                while (l < z) {\n                    l *= 2;\n          \
    \          next = op(acc, d[l]);\n                    if (check(next)) {\n   \
    \                     acc = next;\n                        ++l;\n            \
    \        }\n                }\n                return l - z;\n            }\n\
    \            acc = next;\n            ++l;\n        } while ((l & -l) != l);\n\
    \        return n;\n    }\n    template <class Check> int min_left(int r, Check\
    \ check) const {\n        assert(0 <= r && r <= n && check(e));\n        if (!r)\
    \ return 0;\n        T acc = e;\n        r += z;\n        do {\n            --r;\n\
    \            while (r > 1 && (r & 1))\n                r /= 2;\n            T\
    \ next = op(d[r], acc);\n            if (!check(next)) {\n                while\
    \ (r < z) {\n                    r = 2 * r + 1;\n                    next = op(d[r],\
    \ acc);\n                    if (check(next)) {\n                        acc =\
    \ next;\n                        --r;\n                    }\n               \
    \ }\n                return r + 1 - z;\n            }\n            acc = next;\n\
    \        } while ((r & -r) != r);\n        return 0;\n    }\n};\n#endif\n#line\
    \ 1 \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\n\n\n#line 4 \"\
    algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\nusing namespace std;\n\
    \nnamespace tuple_sort_detail {\n// \u5404\u6841\u306E\u5EA6\u6570\u306F\u4E26\
    \u3079\u66FF\u3048\u3066\u3082\u5909\u308F\u3089\u306A\u3044\u30021 \u56DE\u306E\
    \u8D70\u67FB\u3067\u307E\u3068\u3081\u3066\u6570\u3048\u308B\u3002\ntemplate <size_t\
    \ I, class T> void radix_sort(vector<T>& a, vector<T>& tmp) {\n    using K = tuple_element_t<I,\
    \ T>;\n    using U = make_unsigned_t<K>;\n    auto key = [](const T& x) -> U {\n\
    \        U u = get<I>(x);\n        if constexpr (is_signed_v<K>) u ^= U(1) <<\
    \ (sizeof(K) * 8 - 1);\n        return u;\n    };\n    array<array<size_t, 256>,\
    \ sizeof(K)> hist{};\n    for (const auto& x : a) {\n        U u = key(x);\n \
    \       for (size_t j = 0; j < sizeof(K); ++j)\n            ++hist[j][(u >> (j\
    \ * 8)) & 255];\n    }\n    for (size_t j = 0; j < sizeof(K); ++j) {\n       \
    \ auto& pos = hist[j];\n        auto digit = [&](const T& x) { return (key(x)\
    \ >> (j * 8)) & 255; };\n        if (pos[digit(a.front())] == a.size()) continue;\n\
    \        size_t s = 0;\n        for (auto& count : pos) {\n            size_t\
    \ c = count;\n            count = s;\n            s += c;\n        }\n       \
    \ if (tmp.empty()) tmp = a;\n        for (auto& x : a) tmp[pos[digit(x)]++] =\
    \ move(x);\n        a.swap(tmp);\n    }\n}\n\n// \u5F8C\u308D\u306E\u6210\u5206\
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
    \ - 1>(a, k);\n    return a;\n}\n\n#line 2 \"algorithm_library/cpp-from-py/techniques/Compression.cpp\"\
    \n\n// \u5143\u306E\u6DFB\u5B57\u3092\u4E00\u7DD2\u306B\u4E26\u3079\u3001\u540C\
    \u3058\u5024\u306B\u306F\u540C\u3058\u9806\u4F4D\u3092\u76F4\u63A5\u66F8\u304D\
    \u623B\u3059\u3002\ntemplate <class T>\nvector<int> compression(const vector<T>&\
    \ A) {\n    vector<pair<T, int>> items;\n    items.reserve(A.size());\n    for\
    \ (int i = 0; i < (int)A.size(); ++i) items.emplace_back(A[i], i);\n    tuple_sort(items,\
    \ 1);\n    vector<int> ranks(A.size());\n    int rank = 0;\n    for (size_t i\
    \ = 0; i < items.size(); ++i) {\n        if (i && items[i - 1].first < items[i].first)\
    \ ++rank;\n        ranks[items[i].second] = rank;\n    }\n    return ranks;\n\
    }\n#line 4 \"library-checker-submitcode/cpp-from-py/techniques/longest_increasing_subsequence.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n;\n    cin >> n;\n    vector<int> a(n);\n    for (int i = 0; i < n;\
    \ i++) cin >> a[i];\n    auto comp = compression(a);\n    int m = *max_element(comp.begin(),\
    \ comp.end()) + 1;\n\n    using S = pair<int, int>;\n    auto op = [](S l, S r)\
    \ -> S { return l.first >= r.first ? l : r; };\n    segtree<S, decltype(op)> seg(vector<S>(m,\
    \ S{0, -1}), op, S{0, -1});\n    vector<int> prev(n, -1);\n    for (int i = 0;\
    \ i < n; i++) {\n        int c = comp[i];\n        auto [best_len, best_idx] =\
    \ seg.prod(0, c);\n        int new_len = best_len + 1;\n        prev[i] = best_idx;\n\
    \        if (new_len > seg.get(c).first) {\n            seg.set(c, S{new_len,\
    \ i});\n        }\n    }\n\n    auto [best_len, cur] = seg.prod(0, m);\n    vector<int>\
    \ path;\n    path.reserve(best_len);\n    while (cur != -1) {\n        path.push_back(cur);\n\
    \        cur = prev[cur];\n    }\n    reverse(path.begin(), path.end());\n   \
    \ cout << best_len << '\\n';\n    for (int i = 0; i < (int)path.size(); i++) {\n\
    \        if (i) cout << ' ';\n        cout << path[i];\n    }\n    cout << '\\\
    n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/longest_increasing_subsequence\n\
    #include \"algorithm_library/cpp-from-py/data_structure/Segtree.cpp\"\n#include\
    \ \"algorithm_library/cpp-from-py/techniques/Compression.cpp\"\n\nint main() {\n\
    \    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n    int n;\n    cin\
    \ >> n;\n    vector<int> a(n);\n    for (int i = 0; i < n; i++) cin >> a[i];\n\
    \    auto comp = compression(a);\n    int m = *max_element(comp.begin(), comp.end())\
    \ + 1;\n\n    using S = pair<int, int>;\n    auto op = [](S l, S r) -> S { return\
    \ l.first >= r.first ? l : r; };\n    segtree<S, decltype(op)> seg(vector<S>(m,\
    \ S{0, -1}), op, S{0, -1});\n    vector<int> prev(n, -1);\n    for (int i = 0;\
    \ i < n; i++) {\n        int c = comp[i];\n        auto [best_len, best_idx] =\
    \ seg.prod(0, c);\n        int new_len = best_len + 1;\n        prev[i] = best_idx;\n\
    \        if (new_len > seg.get(c).first) {\n            seg.set(c, S{new_len,\
    \ i});\n        }\n    }\n\n    auto [best_len, cur] = seg.prod(0, m);\n    vector<int>\
    \ path;\n    path.reserve(best_len);\n    while (cur != -1) {\n        path.push_back(cur);\n\
    \        cur = prev[cur];\n    }\n    reverse(path.begin(), path.end());\n   \
    \ cout << best_len << '\\n';\n    for (int i = 0; i < (int)path.size(); i++) {\n\
    \        if (i) cout << ' ';\n        cout << path[i];\n    }\n    cout << '\\\
    n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/Segtree.cpp
  - algorithm_library/cpp-from-py/techniques/Compression.cpp
  - algorithm_library/cpp-from-py/techniques/TupleSort.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/techniques/longest_increasing_subsequence.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/techniques/longest_increasing_subsequence.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/techniques/longest_increasing_subsequence.cpp
- /library/library-checker-submitcode/cpp-from-py/techniques/longest_increasing_subsequence.cpp.html
title: library-checker-submitcode/cpp-from-py/techniques/longest_increasing_subsequence.cpp
---
