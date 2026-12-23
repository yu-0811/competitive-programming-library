---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp
    title: algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
    title: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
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
    - https://judge.yosupo.jp/problem/area_of_union_of_rectangles
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/area_of_union_of_rectangles.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/area_of_union_of_rectangles\n#line\
    \ 1 \"algorithm_library/cpp-from-py/data_structure/Segtree.cpp\"\n#include <bits/stdc++.h>\n\
    #ifndef CPP_FROM_PY_SEGTREE\n#define CPP_FROM_PY_SEGTREE\nusing namespace std;\n\
    \nnamespace segtree_detail {\n// \u8449\u306E\u6DFB\u5B57\u3067 l < r\u3002\u6700\
    \u4E0A\u4F4D\u306E\u7570\u306A\u308B\u30D3\u30C3\u30C8\u3067\u533A\u9593\u3092\
    \u4E8C\u5206\u3059\u308B\u3002\n// \u4E21\u5074\u306E\u9577\u3055\u306E\u7ACB\u3063\
    \u305F\u30D3\u30C3\u30C8\u304C\u7BC0\u70B9\u306E\u5E45\u3092\u8868\u3059\u3002\
    \u5DE6\u53F3\u3068\u3082\u5916\u5074\u304B\u3089\u9806\u306B\u5217\u6319\u3059\
    \u308B\u3002\ntemplate <class Left, class Right>\nvoid cover(int l, int r, Left\
    \ left, Right right) {\n    int h = 31 - __builtin_clz(l ^ r), mid = (r >> h)\
    \ << h;\n    for (int w = mid - l; w; w &= w - 1) left((mid - w) >> __builtin_ctz(w));\n\
    \    for (int w = r - mid; w; w &= w - 1) right(((mid + w) >> __builtin_ctz(w))\
    \ - 1);\n}\n}  // namespace segtree_detail\n\n// 0-index\u3001\u534A\u958B\u533A\
    \u9593 [l,r)\u3002check(e) \u306F\u771F\u3067\u5358\u8ABF\u3068\u3059\u308B\u3002\
    \ntemplate <class T, class Op> struct segtree {\n    int n, z = 1;\n    Op op;\n\
    \    T e;\n    vector<T> d;\n    segtree(const vector<T>& v, Op op, T e) : n(v.size()),\
    \ op(op), e(e) {\n        while (z < n)\n            z *= 2;\n        d.assign(2\
    \ * z, e);\n        copy(v.begin(), v.end(), d.begin() + z);\n        for (int\
    \ i = z - 1; i; i--)\n            pull(i);\n    }\n    void pull(int i) { d[i]\
    \ = op(d[2 * i], d[2 * i + 1]); }\n    void set(int p, T x) {\n        assert(0\
    \ <= p && p < n);\n        p += z;\n        d[p] = x;\n        while (p > 1)\n\
    \            pull(p >>= 1);\n    }\n    T get(int p) const {\n        assert(0\
    \ <= p && p < n);\n        return d[z + p];\n    }\n    void add(int p, T x) {\
    \ set(p, get(p) + x); }\n    T prod(int l, int r) const {\n        assert(0 <=\
    \ l && l <= r && r <= n);\n        if (l == r) return e;\n        if (l == 0 &&\
    \ r == n) return all_prod();\n        T a = e, b = e;\n        segtree_detail::cover(l\
    \ + z, r + z, [&](int i) { a = op(a, d[i]); },\n                             \
    \ [&](int i) { b = op(d[i], b); });\n        return op(a, b);\n    }\n    T all_prod()\
    \ const { return d[1]; }\n    template <class Check> int max_right(int l, Check\
    \ check) const {\n        assert(0 <= l && l <= n && check(e));\n        if (l\
    \ == n) return n;\n        T acc = e;\n        l += z;\n        do {\n       \
    \     while (!(l & 1))\n                l /= 2;\n            T next = op(acc,\
    \ d[l]);\n            if (!check(next)) {\n                while (l < z) {\n \
    \                   l *= 2;\n                    next = op(acc, d[l]);\n     \
    \               if (check(next)) {\n                        acc = next;\n    \
    \                    ++l;\n                    }\n                }\n        \
    \        return l - z;\n            }\n            acc = next;\n            ++l;\n\
    \        } while ((l & -l) != l);\n        return n;\n    }\n    template <class\
    \ Check> int min_left(int r, Check check) const {\n        assert(0 <= r && r\
    \ <= n && check(e));\n        if (!r) return 0;\n        T acc = e;\n        r\
    \ += z;\n        do {\n            --r;\n            while (r > 1 && (r & 1))\n\
    \                r /= 2;\n            T next = op(d[r], acc);\n            if\
    \ (!check(next)) {\n                while (r < z) {\n                    r = 2\
    \ * r + 1;\n                    next = op(d[r], acc);\n                    if\
    \ (check(next)) {\n                        acc = next;\n                     \
    \   --r;\n                    }\n                }\n                return r +\
    \ 1 - z;\n            }\n            acc = next;\n        } while ((r & -r) !=\
    \ r);\n        return 0;\n    }\n};\n#endif\n#line 2 \"algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp\"\
    \n#ifndef CPP_FROM_PY_LAZY_SEGTREE\n#define CPP_FROM_PY_LAZY_SEGTREE\nusing namespace\
    \ std;\n\n// comp(f,g) \u306F g \u306E\u5F8C\u306B f \u3092\u9069\u7528\u3059\u308B\
    \u3002mp(f,x) \u306F\u533A\u9593\u306E\u96C6\u7D04\u5024\u3078\u306E\u4F5C\u7528\
    \u3002\ntemplate <class T, class Op, class Map, class Compose, class F> struct\
    \ lazy_segtree {\n    int n, z = 1, height = 0;\n    Op op;\n    T e;\n    Map\
    \ mp;\n    Compose comp;\n    F ide;\n    vector<T> d;\n    vector<F> lz;\n  \
    \  vector<bool> pending;\n    lazy_segtree(const vector<T>& v, Op op, T e, Map\
    \ mp, Compose comp, F ide)\n        : n(v.size()), op(op), e(e), mp(mp), comp(comp),\
    \ ide(ide) {\n        while (z < n) {\n            z *= 2;\n            height++;\n\
    \        }\n        d.assign(2 * z, e);\n        lz.assign(z, ide);\n        pending.resize(z);\n\
    \        copy(v.begin(), v.end(), d.begin() + z);\n        for (int i = z - 1;\
    \ i; i--)\n            pull(i);\n    }\n    void pull(int i) { d[i] = op(d[2 *\
    \ i], d[2 * i + 1]); }\n    void act(int i, const F& f) {\n        d[i] = mp(f,\
    \ d[i]);\n        if (i < z) {\n            lz[i] = comp(f, lz[i]);\n        \
    \    pending[i] = true;\n        }\n    }\n    void push(int i) {\n        if\
    \ (!pending[i]) return;\n        act(2 * i, lz[i]);\n        act(2 * i + 1, lz[i]);\n\
    \        lz[i] = ide;\n        pending[i] = false;\n    }\n    void push_path(int\
    \ p) {\n        for (int h = height; h; h--)\n            push(p >> h);\n    }\n\
    \    void set(int p, T x) {\n        assert(0 <= p && p < n);\n        p += z;\n\
    \        push_path(p);\n        d[p] = x;\n        while (p > 1)\n           \
    \ pull(p >>= 1);\n    }\n    T get(int p) {\n        assert(0 <= p && p < n);\n\
    \        push_path(p + z);\n        return d[p + z];\n    }\n    void apply_point(int\
    \ p, F f) {\n        assert(0 <= p && p < n);\n        p += z;\n        push_path(p);\n\
    \        act(p, f);\n        while (p > 1) pull(p >>= 1);\n    }\n    T all_prod()\
    \ const { return d[1]; }\n    void push_bounds(int l, int r) {\n        // \u7AEF\
    \u70B9\u304C\u63C3\u3063\u3066\u3044\u308B\u6BB5\u3067\u306F\u4F1D\u64AD\u3057\
    \u306A\u3044\u3002\n        int left = __builtin_ctz(l), right = __builtin_ctz(r);\n\
    \        for (int h = height; h; --h) {\n            if (h > left) push(l >> h);\n\
    \            if (h > right) push(r >> h);\n        }\n    }\n    void apply(int\
    \ l, int r, F f) {\n        assert(0 <= l && l <= r && r <= n);\n        if (l\
    \ == r) return;\n        l += z;\n        r += z;\n        push_bounds(l, r);\n\
    \        auto update = [&](int i) { act(i, f); };\n        segtree_detail::cover(l,\
    \ r, update, update);\n        int left = __builtin_ctz(l), right = __builtin_ctz(r);\n\
    \        for (int h = 1; h <= height; ++h) {\n            if (h > left) pull(l\
    \ >> h);\n            if (h > right) pull(r >> h);\n        }\n    }\n    T prod(int\
    \ l, int r) {\n        assert(0 <= l && l <= r && r <= n);\n        if (l == r)\
    \ return e;\n        if (l == 0 && r == n) return all_prod();\n        l += z;\n\
    \        r += z;\n        push_bounds(l, r);\n        T a = e, b = e;\n      \
    \  segtree_detail::cover(l, r, [&](int i) { a = op(a, d[i]); },\n            \
    \                  [&](int i) { b = op(d[i], b); });\n        return op(a, b);\n\
    \    }\n    template <class Check> int max_right(int l, Check check) {\n     \
    \   assert(0 <= l && l <= n && check(e));\n        if (l == n) return n;\n   \
    \     T acc = e;\n        l += z;\n        push_path(l);\n        do {\n     \
    \       while (!(l & 1))\n                l /= 2;\n            T next = op(acc,\
    \ d[l]);\n            if (!check(next)) {\n                while (l < z) {\n \
    \                   push(l);\n                    l *= 2;\n                  \
    \  next = op(acc, d[l]);\n                    if (check(next)) {\n           \
    \             acc = next;\n                        ++l;\n                    }\n\
    \                }\n                return l - z;\n            }\n           \
    \ acc = next;\n            ++l;\n        } while ((l & -l) != l);\n        return\
    \ n;\n    }\n    template <class Check> int min_left(int r, Check check) {\n \
    \       assert(0 <= r && r <= n && check(e));\n        if (!r) return 0;\n   \
    \     T acc = e;\n        r += z;\n        push_path(r - 1);\n        do {\n \
    \           --r;\n            while (r > 1 && (r & 1))\n                r /= 2;\n\
    \            T next = op(d[r], acc);\n            if (!check(next)) {\n      \
    \          while (r < z) {\n                    push(r);\n                   \
    \ r = 2 * r + 1;\n                    next = op(d[r], acc);\n                \
    \    if (check(next)) {\n                        acc = next;\n               \
    \         --r;\n                    }\n                }\n                return\
    \ r + 1 - z;\n            }\n            acc = next;\n        } while ((r & -r)\
    \ != r);\n        return 0;\n    }\n};\n#endif\n#line 1 \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\
    \n\n\n#line 4 \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\nusing\
    \ namespace std;\n\nnamespace tuple_sort_detail {\n// \u5404\u6841\u306E\u5EA6\
    \u6570\u306F\u4E26\u3079\u66FF\u3048\u3066\u3082\u5909\u308F\u3089\u306A\u3044\
    \u30021 \u56DE\u306E\u8D70\u67FB\u3067\u307E\u3068\u3081\u3066\u6570\u3048\u308B\
    \u3002\ntemplate <size_t I, class T> void radix_sort(vector<T>& a, vector<T>&\
    \ tmp) {\n    using K = tuple_element_t<I, T>;\n    using U = make_unsigned_t<K>;\n\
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
    \ - 1>(a, k);\n    return a;\n}\n\n#line 4 \"library-checker-submitcode/cpp-from-py/data_structure/area_of_union_of_rectangles.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n;\n    cin >> n;\n    vector<tuple<int, int, int, int>> rects(n);\n\
    \    vector<int> ys;\n    ys.reserve(2 * n);\n    for (int i = 0; i < n; i++)\
    \ {\n        int l, d, r, u;\n        cin >> l >> d >> r >> u;\n        rects[i]\
    \ = {l, d, r, u};\n        ys.push_back(d);\n        ys.push_back(u);\n    }\n\
    \n    sort(ys.begin(), ys.end());\n    ys.erase(unique(ys.begin(), ys.end()),\
    \ ys.end());\n    int m = (int)ys.size() - 1;\n    if (m <= 0) {\n        cout\
    \ << 0 << '\\n';\n        return 0;\n    }\n\n    vector<tuple<int, int, int,\
    \ int>> events;\n    events.reserve(2 * n);\n    for (const auto& [l, d, r, u]\
    \ : rects) {\n        int di = lower_bound(ys.begin(), ys.end(), d) - ys.begin();\n\
    \        int ui = lower_bound(ys.begin(), ys.end(), u) - ys.begin();\n       \
    \ events.emplace_back(l, 1, di, ui);\n        events.emplace_back(r, -1, di, ui);\n\
    \    }\n\n    using S = pair<int, long long>;\n    vector<S> init(m);\n    for\
    \ (int i = 0; i < m; i++) init[i] = {0, (long long)ys[i + 1] - ys[i]};\n    auto\
    \ op = [](S l, S r) -> S {\n        if (l.first < r.first) return l;\n       \
    \ if (r.first < l.first) return r;\n        return {l.first, l.second + r.second};\n\
    \    };\n    auto mp = [](int f, S v) -> S { return {v.first + f, v.second}; };\n\
    \    auto comp = [](int f, int g) -> int { return f + g; };\n    lazy_segtree<S,\
    \ decltype(op), decltype(mp), decltype(comp), int> tree(\n        init, op, S{1\
    \ << 30, 0}, mp, comp, 0);\n\n    long long total_y = (long long)ys.back() - ys.front();\n\
    \    long long ans = 0;\n    int prev_x = 0;\n    bool first = true;\n    for\
    \ (const auto& [x, delta, di, ui] : tuple_sort(events, 1)) {\n        if (!first\
    \ && x > prev_x) {\n            auto [mn, cnt] = tree.prod(0, m);\n          \
    \  long long covered = total_y - (mn == 0 ? cnt : 0);\n            ans += covered\
    \ * (x - prev_x);\n        }\n        first = false;\n        prev_x = x;\n  \
    \      tree.apply(di, ui, delta);\n    }\n\n    cout << ans << '\\n';\n    return\
    \ 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/area_of_union_of_rectangles\n\
    #include \"algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp\"\n#include\
    \ \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\n\nint main() {\n\
    \    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n    int n;\n    cin\
    \ >> n;\n    vector<tuple<int, int, int, int>> rects(n);\n    vector<int> ys;\n\
    \    ys.reserve(2 * n);\n    for (int i = 0; i < n; i++) {\n        int l, d,\
    \ r, u;\n        cin >> l >> d >> r >> u;\n        rects[i] = {l, d, r, u};\n\
    \        ys.push_back(d);\n        ys.push_back(u);\n    }\n\n    sort(ys.begin(),\
    \ ys.end());\n    ys.erase(unique(ys.begin(), ys.end()), ys.end());\n    int m\
    \ = (int)ys.size() - 1;\n    if (m <= 0) {\n        cout << 0 << '\\n';\n    \
    \    return 0;\n    }\n\n    vector<tuple<int, int, int, int>> events;\n    events.reserve(2\
    \ * n);\n    for (const auto& [l, d, r, u] : rects) {\n        int di = lower_bound(ys.begin(),\
    \ ys.end(), d) - ys.begin();\n        int ui = lower_bound(ys.begin(), ys.end(),\
    \ u) - ys.begin();\n        events.emplace_back(l, 1, di, ui);\n        events.emplace_back(r,\
    \ -1, di, ui);\n    }\n\n    using S = pair<int, long long>;\n    vector<S> init(m);\n\
    \    for (int i = 0; i < m; i++) init[i] = {0, (long long)ys[i + 1] - ys[i]};\n\
    \    auto op = [](S l, S r) -> S {\n        if (l.first < r.first) return l;\n\
    \        if (r.first < l.first) return r;\n        return {l.first, l.second +\
    \ r.second};\n    };\n    auto mp = [](int f, S v) -> S { return {v.first + f,\
    \ v.second}; };\n    auto comp = [](int f, int g) -> int { return f + g; };\n\
    \    lazy_segtree<S, decltype(op), decltype(mp), decltype(comp), int> tree(\n\
    \        init, op, S{1 << 30, 0}, mp, comp, 0);\n\n    long long total_y = (long\
    \ long)ys.back() - ys.front();\n    long long ans = 0;\n    int prev_x = 0;\n\
    \    bool first = true;\n    for (const auto& [x, delta, di, ui] : tuple_sort(events,\
    \ 1)) {\n        if (!first && x > prev_x) {\n            auto [mn, cnt] = tree.prod(0,\
    \ m);\n            long long covered = total_y - (mn == 0 ? cnt : 0);\n      \
    \      ans += covered * (x - prev_x);\n        }\n        first = false;\n   \
    \     prev_x = x;\n        tree.apply(di, ui, delta);\n    }\n\n    cout << ans\
    \ << '\\n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp
  - algorithm_library/cpp-from-py/data_structure/Segtree.cpp
  - algorithm_library/cpp-from-py/techniques/TupleSort.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/area_of_union_of_rectangles.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/area_of_union_of_rectangles.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/area_of_union_of_rectangles.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/area_of_union_of_rectangles.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/area_of_union_of_rectangles.cpp
---
