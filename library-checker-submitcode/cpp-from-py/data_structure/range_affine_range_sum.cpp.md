---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp
    title: algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/range_affine_range_sum
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/range_affine_range_sum\n#line 1\
    \ \"algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp\"\n#include <bits/stdc++.h>\n\
    #ifndef CPP_FROM_PY_LAZY_SEGTREE\n#define CPP_FROM_PY_LAZY_SEGTREE\nusing namespace\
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
    \ p, F f) { set(p, mp(f, get(p))); }\n    T all_prod() const { return d[1]; }\n\
    \    void push_bounds(int l, int r) {\n        for (int h = height; h; --h) {\n\
    \            if ((l >> h) << h != l) push(l >> h);\n            if ((r >> h) <<\
    \ h != r) push((r - 1) >> h);\n        }\n    }\n    void apply(int l, int r,\
    \ F f) {\n        assert(0 <= l && l <= r && r <= n);\n        if (l == r) return;\n\
    \        l += z;\n        r += z;\n        push_bounds(l, r);\n        for (int\
    \ a = l, b = r; a < b; a /= 2, b /= 2) {\n            if (a & 1) act(a++, f);\n\
    \            if (b & 1) act(--b, f);\n        }\n        for (int h = 1; h <=\
    \ height; h++) {\n            if ((l >> h) << h != l) pull(l >> h);\n        \
    \    if ((r >> h) << h != r) pull((r - 1) >> h);\n        }\n    }\n    T prod(int\
    \ l, int r) {\n        assert(0 <= l && l <= r && r <= n);\n        if (l == r)\
    \ return e;\n        l += z;\n        r += z;\n        push_bounds(l, r);\n  \
    \      T a = e, b = e;\n        while (l < r) {\n            if (l & 1) a = op(a,\
    \ d[l++]);\n            if (r & 1) b = op(d[--r], b);\n            l /= 2;\n \
    \           r /= 2;\n        }\n        return op(a, b);\n    }\n    template\
    \ <class Check> int max_right(int l, Check check) {\n        assert(0 <= l &&\
    \ l <= n && check(e));\n        if (l == n) return n;\n        T acc = e;\n  \
    \      l += z;\n        push_path(l);\n        do {\n            while (!(l &\
    \ 1))\n                l /= 2;\n            T next = op(acc, d[l]);\n        \
    \    if (!check(next)) {\n                while (l < z) {\n                  \
    \  push(l);\n                    l *= 2;\n                    next = op(acc, d[l]);\n\
    \                    if (check(next)) {\n                        acc = next;\n\
    \                        ++l;\n                    }\n                }\n    \
    \            return l - z;\n            }\n            acc = next;\n         \
    \   ++l;\n        } while ((l & -l) != l);\n        return n;\n    }\n    template\
    \ <class Check> int min_left(int r, Check check) {\n        assert(0 <= r && r\
    \ <= n && check(e));\n        if (!r) return 0;\n        T acc = e;\n        r\
    \ += z;\n        push_path(r - 1);\n        do {\n            --r;\n         \
    \   while (r > 1 && (r & 1))\n                r /= 2;\n            T next = op(d[r],\
    \ acc);\n            if (!check(next)) {\n                while (r < z) {\n  \
    \                  push(r);\n                    r = 2 * r + 1;\n            \
    \        next = op(d[r], acc);\n                    if (check(next)) {\n     \
    \                   acc = next;\n                        --r;\n              \
    \      }\n                }\n                return r + 1 - z;\n            }\n\
    \            acc = next;\n        } while ((r & -r) != r);\n        return 0;\n\
    \    }\n};\n#endif\n#line 3 \"library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum.cpp\"\
    \n\nconstexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N, Q;\n    cin >> N >> Q;\n    using S = pair<long\
    \ long, int>;\n    using F = pair<long long, long long>;\n    vector<S> values(N);\n\
    \    for (int i = 0; i < N; i++) {\n        long long a;\n        cin >> a;\n\
    \        values[i] = {a, 1};\n    }\n    auto op = [](S l, S r) -> S {\n     \
    \   long long s = l.first + r.first;\n        if (s >= MOD) s -= MOD;\n      \
    \  return {s, l.second + r.second};\n    };\n    auto mp = [](F f, S v) -> S {\n\
    \        return {(f.first * v.first + f.second * v.second) % MOD, v.second};\n\
    \    };\n    auto comp = [](F f, F g) -> F {\n        return {f.first * g.first\
    \ % MOD, (f.first * g.second + f.second) % MOD};\n    };\n    lazy_segtree<S,\
    \ decltype(op), decltype(mp), decltype(comp), F> tree(\n        values, op, S{0,\
    \ 0}, mp, comp, F{1, 0});\n\n    for (int i = 0; i < Q; i++) {\n        int t,\
    \ l, r;\n        cin >> t >> l >> r;\n        if (t == 0) {\n            long\
    \ long b, c;\n            cin >> b >> c;\n            tree.apply(l, r, F{b, c});\n\
    \        } else {\n            cout << tree.prod(l, r).first << '\\n';\n     \
    \   }\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/range_affine_range_sum\n#include\
    \ \"algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp\"\n\nconstexpr\
    \ long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N, Q;\n    cin >> N >> Q;\n    using S = pair<long\
    \ long, int>;\n    using F = pair<long long, long long>;\n    vector<S> values(N);\n\
    \    for (int i = 0; i < N; i++) {\n        long long a;\n        cin >> a;\n\
    \        values[i] = {a, 1};\n    }\n    auto op = [](S l, S r) -> S {\n     \
    \   long long s = l.first + r.first;\n        if (s >= MOD) s -= MOD;\n      \
    \  return {s, l.second + r.second};\n    };\n    auto mp = [](F f, S v) -> S {\n\
    \        return {(f.first * v.first + f.second * v.second) % MOD, v.second};\n\
    \    };\n    auto comp = [](F f, F g) -> F {\n        return {f.first * g.first\
    \ % MOD, (f.first * g.second + f.second) % MOD};\n    };\n    lazy_segtree<S,\
    \ decltype(op), decltype(mp), decltype(comp), F> tree(\n        values, op, S{0,\
    \ 0}, mp, comp, F{1, 0});\n\n    for (int i = 0; i < Q; i++) {\n        int t,\
    \ l, r;\n        cin >> t >> l >> r;\n        if (t == 0) {\n            long\
    \ long b, c;\n            cin >> b >> c;\n            tree.apply(l, r, F{b, c});\n\
    \        } else {\n            cout << tree.prod(l, r).first << '\\n';\n     \
    \   }\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/LazySegtree.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/range_affine_range_sum.cpp
---
