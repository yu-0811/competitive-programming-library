---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
    title: algorithm_library/cpp-from-py/data_structure/Segtree.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/point_set_range_composite
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/point_set_range_composite\n#line\
    \ 1 \"algorithm_library/cpp-from-py/data_structure/Segtree.cpp\"\n#include <bits/stdc++.h>\n\
    #ifndef CPP_FROM_PY_SEGTREE\n#define CPP_FROM_PY_SEGTREE\nusing namespace std;\n\
    \n// 0-index\u3001\u534A\u958B\u533A\u9593 [l,r)\u3002check(e) \u306F\u771F\u3067\
    \u5358\u8ABF\u3068\u3059\u308B\u3002\ntemplate <class T, class Op> struct segtree\
    \ {\n    int n, z = 1;\n    Op op;\n    T e;\n    vector<T> d;\n    segtree(const\
    \ vector<T>& v, Op op, T e) : n(v.size()), op(op), e(e) {\n        while (z <\
    \ n)\n            z *= 2;\n        d.assign(2 * z, e);\n        copy(v.begin(),\
    \ v.end(), d.begin() + z);\n        for (int i = z - 1; i; i--)\n            pull(i);\n\
    \    }\n    void pull(int i) { d[i] = op(d[2 * i], d[2 * i + 1]); }\n    void\
    \ set(int p, T x) {\n        assert(0 <= p && p < n);\n        p += z;\n     \
    \   d[p] = x;\n        while (p > 1)\n            pull(p >>= 1);\n    }\n    T\
    \ get(int p) const {\n        assert(0 <= p && p < n);\n        return d[z + p];\n\
    \    }\n    void add(int p, T x) { set(p, get(p) + x); }\n    T prod(int l, int\
    \ r) const {\n        assert(0 <= l && l <= r && r <= n);\n        T a = e, b\
    \ = e;\n        for (l += z, r += z; l < r; l /= 2, r /= 2) {\n            if\
    \ (l & 1) a = op(a, d[l++]);\n            if (r & 1) b = op(d[--r], b);\n    \
    \    }\n        return op(a, b);\n    }\n    T all_prod() const { return d[1];\
    \ }\n    template <class Check> int max_right(int l, Check check) const {\n  \
    \      assert(0 <= l && l <= n && check(e));\n        if (l == n) return n;\n\
    \        T acc = e;\n        l += z;\n        do {\n            while (!(l & 1))\n\
    \                l /= 2;\n            T next = op(acc, d[l]);\n            if\
    \ (!check(next)) {\n                while (l < z) {\n                    l *=\
    \ 2;\n                    next = op(acc, d[l]);\n                    if (check(next))\
    \ {\n                        acc = next;\n                        ++l;\n     \
    \               }\n                }\n                return l - z;\n        \
    \    }\n            acc = next;\n            ++l;\n        } while ((l & -l) !=\
    \ l);\n        return n;\n    }\n    template <class Check> int min_left(int r,\
    \ Check check) const {\n        assert(0 <= r && r <= n && check(e));\n      \
    \  if (!r) return 0;\n        T acc = e;\n        r += z;\n        do {\n    \
    \        --r;\n            while (r > 1 && (r & 1))\n                r /= 2;\n\
    \            T next = op(d[r], acc);\n            if (!check(next)) {\n      \
    \          while (r < z) {\n                    r = 2 * r + 1;\n             \
    \       next = op(d[r], acc);\n                    if (check(next)) {\n      \
    \                  acc = next;\n                        --r;\n               \
    \     }\n                }\n                return r + 1 - z;\n            }\n\
    \            acc = next;\n        } while ((r & -r) != r);\n        return 0;\n\
    \    }\n};\n#endif\n#line 3 \"library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite.cpp\"\
    \n\nconstexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N, Q;\n    cin >> N >> Q;\n    using F = pair<long\
    \ long, long long>;\n    vector<F> functions(N);\n    for (int i = 0; i < N; i++)\
    \ cin >> functions[i].first >> functions[i].second;\n    auto compose = [](F left,\
    \ F right) -> F {\n        return {\n            left.first * right.first % MOD,\n\
    \            (left.second * right.first + right.second) % MOD,\n        };\n \
    \   };\n    segtree<F, decltype(compose)> tree(functions, compose, F{1, 0});\n\
    \    for (int i = 0; i < Q; i++) {\n        int t;\n        cin >> t;\n      \
    \  if (t == 0) {\n            int p;\n            long long a, b;\n          \
    \  cin >> p >> a >> b;\n            tree.set(p, F{a, b});\n        } else {\n\
    \            int l, r;\n            long long x;\n            cin >> l >> r >>\
    \ x;\n            auto [a, b] = (l < r ? tree.prod(l, r) : F{1, 0});\n       \
    \     cout << (a * x + b) % MOD << '\\n';\n        }\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/point_set_range_composite\n#include\
    \ \"algorithm_library/cpp-from-py/data_structure/Segtree.cpp\"\n\nconstexpr long\
    \ long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n  \
    \  cin.tie(nullptr);\n\n    int N, Q;\n    cin >> N >> Q;\n    using F = pair<long\
    \ long, long long>;\n    vector<F> functions(N);\n    for (int i = 0; i < N; i++)\
    \ cin >> functions[i].first >> functions[i].second;\n    auto compose = [](F left,\
    \ F right) -> F {\n        return {\n            left.first * right.first % MOD,\n\
    \            (left.second * right.first + right.second) % MOD,\n        };\n \
    \   };\n    segtree<F, decltype(compose)> tree(functions, compose, F{1, 0});\n\
    \    for (int i = 0; i < Q; i++) {\n        int t;\n        cin >> t;\n      \
    \  if (t == 0) {\n            int p;\n            long long a, b;\n          \
    \  cin >> p >> a >> b;\n            tree.set(p, F{a, b});\n        } else {\n\
    \            int l, r;\n            long long x;\n            cin >> l >> r >>\
    \ x;\n            auto [a, b] = (l < r ? tree.prod(l, r) : F{1, 0});\n       \
    \     cout << (a * x + b) % MOD << '\\n';\n        }\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/Segtree.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/point_set_range_composite.cpp
---
