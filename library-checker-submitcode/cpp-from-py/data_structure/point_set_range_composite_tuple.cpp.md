---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
    title: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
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
    - https://judge.yosupo.jp/problem/point_set_range_composite
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite_tuple.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/point_set_range_composite\n#line\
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
    \    }\n};\n#endif\n#line 3 \"library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite_tuple.cpp\"\
    \n\nconstexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N, Q;\n    cin >> N >> Q;\n    using F = pair<long\
    \ long, long long>;\n    vector<F> functions(N);\n    for (int i = 0; i < N; i++)\
    \ cin >> functions[i].first >> functions[i].second;\n    auto compose = [](F left,\
    \ F right) -> F {\n        return {\n            left.first * right.first % MOD,\n\
    \            (left.second * right.first + right.second) % MOD,\n        };\n \
    \   };\n    TupleSegtree<F, decltype(compose)> tree(functions, compose, F{1, 0},\
    \ Columns2{});\n    for (int i = 0; i < Q; i++) {\n        int t;\n        cin\
    \ >> t;\n        if (t == 0) {\n            int p;\n            long long a, b;\n\
    \            cin >> p >> a >> b;\n            tree.set(p, F{a, b});\n        }\
    \ else {\n            int l, r;\n            long long x;\n            cin >>\
    \ l >> r >> x;\n            auto [a, b] = tree.prod(l, r);\n            cout <<\
    \ (a * x + b) % MOD << '\\n';\n        }\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/point_set_range_composite\n#include\
    \ \"algorithm_library/cpp-from-py/data_structure/TupleSegtree.cpp\"\n\nconstexpr\
    \ long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N, Q;\n    cin >> N >> Q;\n    using F = pair<long\
    \ long, long long>;\n    vector<F> functions(N);\n    for (int i = 0; i < N; i++)\
    \ cin >> functions[i].first >> functions[i].second;\n    auto compose = [](F left,\
    \ F right) -> F {\n        return {\n            left.first * right.first % MOD,\n\
    \            (left.second * right.first + right.second) % MOD,\n        };\n \
    \   };\n    TupleSegtree<F, decltype(compose)> tree(functions, compose, F{1, 0},\
    \ Columns2{});\n    for (int i = 0; i < Q; i++) {\n        int t;\n        cin\
    \ >> t;\n        if (t == 0) {\n            int p;\n            long long a, b;\n\
    \            cin >> p >> a >> b;\n            tree.set(p, F{a, b});\n        }\
    \ else {\n            int l, r;\n            long long x;\n            cin >>\
    \ l >> r >> x;\n            auto [a, b] = tree.prod(l, r);\n            cout <<\
    \ (a * x + b) % MOD << '\\n';\n        }\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/TupleSegtree.cpp
  - algorithm_library/cpp-from-py/data_structure/Segtree.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite_tuple.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite_tuple.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite_tuple.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite_tuple.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite_tuple.cpp
---
