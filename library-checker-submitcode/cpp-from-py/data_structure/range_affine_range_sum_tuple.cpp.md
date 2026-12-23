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
    path: algorithm_library/cpp-from-py/data_structure/TupleLazySegtree.cpp
    title: algorithm_library/cpp-from-py/data_structure/TupleLazySegtree.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/TupleSegtree.cpp
    title: algorithm_library/cpp-from-py/data_structure/TupleSegtree.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/range_affine_range_sum
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum_tuple.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/range_affine_range_sum\n#line 1\
    \ \"algorithm_library/cpp-from-py/data_structure/Segtree.cpp\"\n#include <bits/stdc++.h>\n\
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
    \ != r);\n        return 0;\n    }\n};\n#endif\n#line 2 \"algorithm_library/cpp-from-py/data_structure/Segtree.cpp\"\
    \n#ifndef CPP_FROM_PY_SEGTREE\n#define CPP_FROM_PY_SEGTREE\nusing namespace std;\n\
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
    \ r);\n        return 0;\n    }\n};\n#endif\n#line 2 \"algorithm_library/cpp-from-py/data_structure/TupleSegtree.cpp\"\
    \n#ifndef CPP_FROM_PY_TUPLE_SEGTREE\n#define CPP_FROM_PY_TUPLE_SEGTREE\n// C++\
    \ \u3067\u306F\u5404\u6210\u5206\u3092 std::tuple \u7B49\u306B\u76F4\u63A5\u4FDD\
    \u6301\u3059\u308B\u3002Columns \u306F\u6210\u5206\u6570\u306E\u6307\u5B9A\u306B\
    \u4F7F\u3046\u3002\nusing Columns2 = integral_constant<size_t, 2>;\nusing Columns3\
    \ = integral_constant<size_t, 3>;\nusing Columns4 = integral_constant<size_t,\
    \ 4>;\n\ntemplate <class T, class Op> struct TupleSegtree : segtree<T, Op> {\n\
    \    template <size_t K = tuple_size_v<T>>\n    TupleSegtree(const vector<T>&\
    \ v, Op op, T e, integral_constant<size_t, K> = {})\n        : segtree<T, Op>(v,\
    \ op, e) {\n        static_assert(K == tuple_size_v<T>);\n    }\n    template\
    \ <size_t... I> static T sum(const T& a, const T& b, index_sequence<I...>) {\n\
    \        return {(std::get<I>(a) + std::get<I>(b))...};\n    }\n    void add(int\
    \ p, const T& x) {\n        this->set(p, sum(this->get(p), x, make_index_sequence<tuple_size_v<T>>{}));\n\
    \    }\n};\n#endif\n#line 3 \"algorithm_library/cpp-from-py/data_structure/TupleLazySegtree.cpp\"\
    \n\n// \u5024 T \u3068\u4F5C\u7528 F \u306F\u305D\u308C\u305E\u308C\u6574\u6570\
    \u3067\u3082\u30BF\u30D7\u30EB\u3067\u3082\u3088\u3044\u3002Columns \u306F\u4E21\
    \u65B9\u3068\u3082\u7701\u7565\u3067\u304D\u308B\u3002\n// \u6210\u5206\u6570\u3092\
    \u660E\u793A\u3059\u308B\u5834\u5408\u3001\u5024\u3060\u3051\u306A\u3089\u672B\
    \u5C3E\u306B Columns2{}\u3001\u4F5C\u7528\u3060\u3051\u306A\u3089 {}, Columns2{}\
    \ \u3092\u6E21\u3059\u3002\ntemplate <class T, class Op, class Map, class Compose,\
    \ class F>\nstruct TupleLazySegtree : lazy_segtree<T, Op, Map, Compose, F> {\n\
    \    template <size_t K = 0, size_t L = 0>\n    TupleLazySegtree(const vector<T>&\
    \ v, Op op, T e, Map mp, Compose comp, F ide,\n                     integral_constant<size_t,\
    \ K> = {}, integral_constant<size_t, L> = {})\n        : lazy_segtree<T, Op, Map,\
    \ Compose, F>(v, op, e, mp, comp, ide) {\n        if constexpr (K != 0) static_assert(K\
    \ == tuple_size_v<T>);\n        if constexpr (L != 0) static_assert(L == tuple_size_v<F>);\n\
    \    }\n};\n#line 3 \"library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum_tuple.cpp\"\
    \n\nconstexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N, Q;\n    cin >> N >> Q;\n    using S = tuple<long\
    \ long, int>;\n    using F = tuple<long long, long long>;\n    vector<S> values(N);\n\
    \    for (int i = 0; i < N; i++) {\n        long long a;\n        cin >> a;\n\
    \        values[i] = {a, 1};\n    }\n    auto op = [](S l, S r) -> S {\n     \
    \   long long s = get<0>(l) + get<0>(r);\n        if (s >= MOD) s -= MOD;\n  \
    \      return {s, get<1>(l) + get<1>(r)};\n    };\n    auto mp = [](F f, S v)\
    \ -> S {\n        auto [a, b] = f;\n        auto [total, length] = v;\n      \
    \  return {(a * total + b * length) % MOD, length};\n    };\n    auto comp = [](F\
    \ f, F g) -> F {\n        auto [a, b] = f;\n        auto [c, d] = g;\n       \
    \ return {a * c % MOD, (a * d + b) % MOD};\n    };\n    TupleLazySegtree<S, decltype(op),\
    \ decltype(mp), decltype(comp), F> tree(\n        values, op, S{0, 0}, mp, comp,\
    \ F{1, 0}, Columns2{}, Columns2{});\n\n    for (int i = 0; i < Q; i++) {\n   \
    \     int t, l, r;\n        cin >> t >> l >> r;\n        if (t == 0) {\n     \
    \       long long b, c;\n            cin >> b >> c;\n            tree.apply(l,\
    \ r, F{b, c});\n        } else {\n            cout << get<0>(tree.prod(l, r))\
    \ << '\\n';\n        }\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/range_affine_range_sum\n#include\
    \ \"algorithm_library/cpp-from-py/data_structure/TupleLazySegtree.cpp\"\n\nconstexpr\
    \ long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N, Q;\n    cin >> N >> Q;\n    using S = tuple<long\
    \ long, int>;\n    using F = tuple<long long, long long>;\n    vector<S> values(N);\n\
    \    for (int i = 0; i < N; i++) {\n        long long a;\n        cin >> a;\n\
    \        values[i] = {a, 1};\n    }\n    auto op = [](S l, S r) -> S {\n     \
    \   long long s = get<0>(l) + get<0>(r);\n        if (s >= MOD) s -= MOD;\n  \
    \      return {s, get<1>(l) + get<1>(r)};\n    };\n    auto mp = [](F f, S v)\
    \ -> S {\n        auto [a, b] = f;\n        auto [total, length] = v;\n      \
    \  return {(a * total + b * length) % MOD, length};\n    };\n    auto comp = [](F\
    \ f, F g) -> F {\n        auto [a, b] = f;\n        auto [c, d] = g;\n       \
    \ return {a * c % MOD, (a * d + b) % MOD};\n    };\n    TupleLazySegtree<S, decltype(op),\
    \ decltype(mp), decltype(comp), F> tree(\n        values, op, S{0, 0}, mp, comp,\
    \ F{1, 0}, Columns2{}, Columns2{});\n\n    for (int i = 0; i < Q; i++) {\n   \
    \     int t, l, r;\n        cin >> t >> l >> r;\n        if (t == 0) {\n     \
    \       long long b, c;\n            cin >> b >> c;\n            tree.apply(l,\
    \ r, F{b, c});\n        } else {\n            cout << get<0>(tree.prod(l, r))\
    \ << '\\n';\n        }\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/TupleLazySegtree.cpp
  - algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp
  - algorithm_library/cpp-from-py/data_structure/Segtree.cpp
  - algorithm_library/cpp-from-py/data_structure/TupleSegtree.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum_tuple.cpp
  requiredBy: []
  timestamp: '2026-12-23 20:55:42+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum_tuple.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum_tuple.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum_tuple.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum_tuple.cpp
---
