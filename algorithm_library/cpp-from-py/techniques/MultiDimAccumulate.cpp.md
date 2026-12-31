---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/techniques/MultiDimAccumulate.cpp\"\
    \n\n\n#include <bits/stdc++.h>\nusing namespace std;\n\nnamespace mda_detail {\n\
    template <class T>\nstruct GridTraits {\n    static constexpr int dim = 0;\n \
    \   using value_type = T;\n};\ntemplate <class T, class Alloc>\nstruct GridTraits<vector<T,\
    \ Alloc>> {\n    static constexpr int dim = 1 + GridTraits<T>::dim;\n    using\
    \ value_type = typename GridTraits<T>::value_type;\n};\ntemplate <class T, size_t\
    \ N>\nstruct GridTraits<array<T, N>> {\n    static constexpr int dim = 1 + GridTraits<T>::dim;\n\
    \    using value_type = typename GridTraits<T>::value_type;\n};\ntemplate <class\
    \ Grid>\nusing SumType = conditional_t<\n    is_integral_v<typename GridTraits<Grid>::value_type>,\n\
    \    long long,\n    typename GridTraits<Grid>::value_type>;\n}  // namespace\
    \ mda_detail\n\n// \u591A\u6B21\u5143\u7D2F\u7A4D\u548C\u30022 \u6B21\u5143\u4EE5\
    \u4E0A\u306E\u914D\u5217\u306B\u5BFE\u3057\u3066\u77E9\u5F62\u9818\u57DF\u306E\
    \u7DCF\u548C\u3092\u6C42\u3081\u308B\u3002\n// \u5EA7\u6A19 (coord, l, r) \u306F\
    \u5404\u8EF8\u306E 0-index \u3092\u4E26\u3079\u305F array<int, D> (\u4F8B: {i,\
    \ j}, {x, y, z})\u3002\n// query / prefix \u306E\u533A\u9593\u306F\u534A\u958B\
    \u533A\u9593 [l[k], r[k])\u3002\n// \u69CB\u7BC9 O(D * N), prefix O(D), query\
    \ O(D + 2^m) (m <= D), \u7A7A\u9593 O(N) (\u30D1\u30C7\u30A3\u30F3\u30B0\u306A\
    \u3057)\u3002\ntemplate <int D, class T = long long>\nstruct MultiDimAccumulate\
    \ {\n    static_assert(D >= 2, \"D must be at least 2\");\n\n    array<int, D>\
    \ shape{};\n    array<size_t, D> strides{};\n    size_t total = 0;\n    long long\
    \ mod = 0;\n    vector<T> s;\n\n    MultiDimAccumulate() = default;\n\n    template\
    \ <class Grid>\n    explicit MultiDimAccumulate(const Grid& grid, long long mod_\
    \ = 0) : mod(mod_) {\n        static_assert(mda_detail::GridTraits<Grid>::dim\
    \ == D, \"grid dimension mismatch\");\n        assert(mod >= 0);\n\n        infer_shape<0>(grid);\n\
    \        size_t stride = 1;\n        for (int k = D - 1; k >= 0; --k) {\n    \
    \        strides[k] = stride;\n            stride *= static_cast<size_t>(shape[k]);\n\
    \        }\n        total = stride;\n        s.resize(total);\n        if (total\
    \ == 0) {\n            check_shape<0>(grid);\n            return;\n        }\n\
    \n        T* __restrict__ p = s.data();\n        if (mod == 0) {\n           \
    \ size_t pos = 0;\n            fill_nomod<0>(grid, p, pos);\n            for (int\
    \ k = D - 2; k >= 0; --k) {\n                int nk = shape[k];\n            \
    \    if (nk <= 1) continue;\n                size_t step = strides[k];\n     \
    \           size_t block = step * static_cast<size_t>(nk);\n                if\
    \ (block == total) {\n                    for (size_t i = step; i < total; ++i)\
    \ p[i] += p[i - step];\n                } else {\n                    for (size_t\
    \ base = 0; base < total; base += block) {\n                        T* cur = p\
    \ + base;\n                        for (size_t i = step; i < block; ++i) cur[i]\
    \ += cur[i - step];\n                    }\n                }\n            }\n\
    \        } else {\n            if constexpr (is_integral_v<T>) {\n           \
    \     size_t pos = 0;\n                fill_mod<0>(grid, p, pos, mod);\n     \
    \           for (int k = D - 2; k >= 0; --k) {\n                    int nk = shape[k];\n\
    \                    if (nk <= 1) continue;\n                    size_t step =\
    \ strides[k];\n                    size_t block = step * static_cast<size_t>(nk);\n\
    \                    if (block == total) {\n                        for (size_t\
    \ i = step; i < total; ++i) {\n                            T v = p[i] + p[i -\
    \ step];\n                            if (v >= mod) v -= mod;\n              \
    \              p[i] = v;\n                        }\n                    } else\
    \ {\n                        for (size_t base = 0; base < total; base += block)\
    \ {\n                            T* cur = p + base;\n                        \
    \    for (size_t i = step; i < block; ++i) {\n                               \
    \ T v = cur[i] + cur[i - step];\n                                if (v >= mod)\
    \ v -= mod;\n                                cur[i] = v;\n                   \
    \         }\n                        }\n                    }\n              \
    \  }\n            } else {\n                assert(false && \"mod is only supported\
    \ for integral types\");\n            }\n        }\n    }\n\n    // 0-index \u306E\
    \u5EA7\u6A19 coord \u3092\u5185\u90E8\u306E 1 \u6B21\u5143\u30A4\u30F3\u30C7\u30C3\
    \u30AF\u30B9\u306B\u5909\u63DB\u3059\u308B\u3002\n    size_t index(const array<int,\
    \ D>& coord) const {\n        size_t idx = 0;\n        for (int k = 0; k < D;\
    \ ++k) {\n            int c = coord[k];\n            assert(0 <= c && c < shape[k]);\n\
    \            idx += static_cast<size_t>(c) * strides[k];\n        }\n        return\
    \ idx;\n    }\n\n    // \u534A\u958B\u9818\u57DF [0, r[0]) x ... x [0, r[D-1])\
    \ \u306E\u7DCF\u548C\u3092 O(D) \u3067\u8FD4\u3059\u3002\n    T prefix(const array<int,\
    \ D>& r) const {\n        size_t idx = 0;\n        for (int k = 0; k < D; ++k)\
    \ {\n            int rk = r[k];\n            assert(0 <= rk && rk <= shape[k]);\n\
    \            if (rk == 0) return T(0);\n            idx += static_cast<size_t>(rk\
    \ - 1) * strides[k];\n        }\n        return s[idx];\n    }\n\n    // \u534A\
    \u958B\u9818\u57DF [l[0], r[0]) x ... x [l[D-1], r[D-1]) \u306E\u7DCF\u548C\u3092\
    \u8FD4\u3059\u3002\n    T query(const array<int, D>& l, const array<int, D>& r)\
    \ const {\n        if constexpr (D == 2) {\n            int r1 = l[0], c1 = l[1],\
    \ r2 = r[0], c2 = r[1];\n            assert(0 <= r1 && r1 <= r2 && r2 <= shape[0]);\n\
    \            assert(0 <= c1 && c1 <= c2 && c2 <= shape[1]);\n            if (r1\
    \ == r2 || c1 == c2) return T(0);\n            size_t st0 = strides[0];\n    \
    \        size_t idx = static_cast<size_t>(r2 - 1) * st0 + static_cast<size_t>(c2\
    \ - 1);\n            const T* p = s.data();\n            T ans = p[idx];\n   \
    \         if (r1) {\n                size_t dr = static_cast<size_t>(r2 - r1)\
    \ * st0;\n                ans -= p[idx - dr];\n                if (c1) {\n   \
    \                 size_t dc = static_cast<size_t>(c2 - c1);\n                \
    \    ans += p[idx - dr - dc] - p[idx - dc];\n                }\n            }\
    \ else if (c1) {\n                ans -= p[idx - static_cast<size_t>(c2 - c1)];\n\
    \            }\n            return reduce_mod(ans);\n        } else {\n      \
    \      ptrdiff_t steps[D];\n            ptrdiff_t idx = 0;\n            int m\
    \ = 0;\n            for (int k = 0; k < D; ++k) {\n                int lk = l[k],\
    \ rk = r[k];\n                assert(0 <= lk && lk <= rk && rk <= shape[k]);\n\
    \                if (lk == rk) return T(0);\n                ptrdiff_t st = static_cast<ptrdiff_t>(strides[k]);\n\
    \                idx += static_cast<ptrdiff_t>(rk - 1) * st;\n               \
    \ if (lk) steps[m++] = static_cast<ptrdiff_t>(lk - rk) * st;\n            }\n\
    \            return eval(idx, m, steps);\n        }\n    }\n\n    // \u9589\u9818\
    \u57DF [l[0], r[0]] x ... x [l[D-1], r[D-1]] \u306E\u7DCF\u548C\u3092\u8FD4\u3059\
    \u3002\n    T query_closed(const array<int, D>& l, const array<int, D>& r) const\
    \ {\n        if constexpr (D == 2) {\n            int r1 = l[0], c1 = l[1], r2\
    \ = r[0], c2 = r[1];\n            assert(0 <= r1 && r1 <= r2 && r2 < shape[0]);\n\
    \            assert(0 <= c1 && c1 <= c2 && c2 < shape[1]);\n            size_t\
    \ st0 = strides[0];\n            size_t idx = static_cast<size_t>(r2) * st0 +\
    \ static_cast<size_t>(c2);\n            const T* p = s.data();\n            T\
    \ ans = p[idx];\n            if (r1) {\n                size_t dr = static_cast<size_t>(r2\
    \ - r1 + 1) * st0;\n                ans -= p[idx - dr];\n                if (c1)\
    \ {\n                    size_t dc = static_cast<size_t>(c2 - c1 + 1);\n     \
    \               ans += p[idx - dr - dc] - p[idx - dc];\n                }\n  \
    \          } else if (c1) {\n                ans -= p[idx - static_cast<size_t>(c2\
    \ - c1 + 1)];\n            }\n            return reduce_mod(ans);\n        } else\
    \ {\n            ptrdiff_t steps[D];\n            ptrdiff_t idx = 0;\n       \
    \     int m = 0;\n            for (int k = 0; k < D; ++k) {\n                int\
    \ lk = l[k], rk = r[k];\n                assert(0 <= lk && lk <= rk && rk < shape[k]);\n\
    \                ptrdiff_t st = static_cast<ptrdiff_t>(strides[k]);\n        \
    \        idx += static_cast<ptrdiff_t>(rk) * st;\n                if (lk) steps[m++]\
    \ = static_cast<ptrdiff_t>(lk - rk - 1) * st;\n            }\n            return\
    \ eval(idx, m, steps);\n        }\n    }\n\n  private:\n    template <int K, class\
    \ Node>\n    void infer_shape(const Node& node) {\n        shape[K] = static_cast<int>(node.size());\n\
    \        if constexpr (K + 1 < D) {\n            if (!node.empty()) infer_shape<K\
    \ + 1>(node[0]);\n        }\n    }\n\n    template <int K, class Node>\n    void\
    \ check_shape(const Node& node) const {\n        assert(static_cast<int>(node.size())\
    \ == shape[K]);\n        if constexpr (K + 1 < D) {\n            for (const auto&\
    \ sub : node) check_shape<K + 1>(sub);\n        }\n    }\n\n    template <int\
    \ K, class Node>\n    void fill_nomod(const Node& node, T* __restrict__ p, size_t&\
    \ pos) const {\n        assert(static_cast<int>(node.size()) == shape[K]);\n \
    \       if constexpr (K + 1 == D) {\n            T acc = T(0);\n            for\
    \ (const auto& x : node) {\n                acc += static_cast<T>(x);\n      \
    \          p[pos++] = acc;\n            }\n        } else {\n            for (const\
    \ auto& sub : node) fill_nomod<K + 1>(sub, p, pos);\n        }\n    }\n\n    template\
    \ <int K, class Node>\n    void fill_mod(const Node& node, T* __restrict__ p,\
    \ size_t& pos, long long m) const {\n        assert(static_cast<int>(node.size())\
    \ == shape[K]);\n        if constexpr (K + 1 == D) {\n            T acc = T(0);\n\
    \            for (const auto& x : node) {\n                T v = static_cast<T>(x)\
    \ % m;\n                if (v < 0) v += m;\n                acc += v;\n      \
    \          if (acc >= m) acc -= m;\n                p[pos++] = acc;\n        \
    \    }\n        } else {\n            for (const auto& sub : node) fill_mod<K\
    \ + 1>(sub, p, pos, m);\n        }\n    }\n\n    inline T reduce_mod(T ans) const\
    \ {\n        if constexpr (is_integral_v<T>) {\n            if (mod) {\n     \
    \           ans %= mod;\n                if (ans < 0) ans += mod;\n          \
    \  }\n        }\n        return ans;\n    }\n\n    inline T eval(ptrdiff_t idx,\
    \ int m, ptrdiff_t* steps) const {\n        const T* __restrict__ p = s.data();\n\
    \        T ans;\n        if (m == 0) {\n            ans = p[idx];\n        } else\
    \ if (m == 1) {\n            ans = p[idx] - p[idx + steps[0]];\n        } else\
    \ if (m == 2) {\n            ptrdiff_t s0 = steps[0], s1 = steps[1];\n       \
    \     ans = p[idx] - p[idx + s0] - p[idx + s1] + p[idx + s0 + s1];\n        }\
    \ else if (m == 3) {\n            ptrdiff_t s0 = steps[0], s1 = steps[1], s2 =\
    \ steps[2];\n            ptrdiff_t i0 = idx + s0, i1 = idx + s1;\n           \
    \ ans = p[idx] - p[i0] - p[i1] - p[idx + s2] + p[i0 + s1] + p[i0 + s2] + p[i1\
    \ + s2] -\n                  p[i0 + s1 + s2];\n        } else {\n            //\
    \ Gray code \u9806\u306B 2^m \u500B\u306E\u9802\u70B9\u3092 4 \u624B\u305A\u3064\
    \u5C55\u958B\u3057\u3066\u5DE1\u56DE\u3059\u308B\u3002\n            ans = p[idx];\n\
    \            ptrdiff_t s0 = steps[0], s1 = steps[1];\n            unsigned int\
    \ limit = 1u << m;\n            for (unsigned int t = 4; t < limit; t += 4) {\n\
    \                idx += s0;\n                s0 = -s0;\n                ans -=\
    \ p[idx];\n                idx += s1;\n                s1 = -s1;\n           \
    \     ans += p[idx];\n                idx += s0;\n                s0 = -s0;\n\
    \                ans -= p[idx];\n                int b = __builtin_ctz(t);\n \
    \               ptrdiff_t step = steps[b];\n                idx += step;\n   \
    \             steps[b] = -step;\n                ans += p[idx];\n            }\n\
    \            idx += s0;\n            ans -= p[idx];\n            idx += s1;\n\
    \            ans += p[idx];\n            ans -= p[idx - s0];\n        }\n    \
    \    return reduce_mod(ans);\n    }\n};\n\ntemplate <class Grid>\nMultiDimAccumulate(const\
    \ Grid&, long long = 0)\n    -> MultiDimAccumulate<mda_detail::GridTraits<Grid>::dim,\
    \ mda_detail::SumType<Grid>>;\n\n"
  code: "#ifndef CPP_FROM_PY_MULTI_DIM_ACCUMULATE\n#define CPP_FROM_PY_MULTI_DIM_ACCUMULATE\n\
    #include <bits/stdc++.h>\nusing namespace std;\n\nnamespace mda_detail {\ntemplate\
    \ <class T>\nstruct GridTraits {\n    static constexpr int dim = 0;\n    using\
    \ value_type = T;\n};\ntemplate <class T, class Alloc>\nstruct GridTraits<vector<T,\
    \ Alloc>> {\n    static constexpr int dim = 1 + GridTraits<T>::dim;\n    using\
    \ value_type = typename GridTraits<T>::value_type;\n};\ntemplate <class T, size_t\
    \ N>\nstruct GridTraits<array<T, N>> {\n    static constexpr int dim = 1 + GridTraits<T>::dim;\n\
    \    using value_type = typename GridTraits<T>::value_type;\n};\ntemplate <class\
    \ Grid>\nusing SumType = conditional_t<\n    is_integral_v<typename GridTraits<Grid>::value_type>,\n\
    \    long long,\n    typename GridTraits<Grid>::value_type>;\n}  // namespace\
    \ mda_detail\n\n// \u591A\u6B21\u5143\u7D2F\u7A4D\u548C\u30022 \u6B21\u5143\u4EE5\
    \u4E0A\u306E\u914D\u5217\u306B\u5BFE\u3057\u3066\u77E9\u5F62\u9818\u57DF\u306E\
    \u7DCF\u548C\u3092\u6C42\u3081\u308B\u3002\n// \u5EA7\u6A19 (coord, l, r) \u306F\
    \u5404\u8EF8\u306E 0-index \u3092\u4E26\u3079\u305F array<int, D> (\u4F8B: {i,\
    \ j}, {x, y, z})\u3002\n// query / prefix \u306E\u533A\u9593\u306F\u534A\u958B\
    \u533A\u9593 [l[k], r[k])\u3002\n// \u69CB\u7BC9 O(D * N), prefix O(D), query\
    \ O(D + 2^m) (m <= D), \u7A7A\u9593 O(N) (\u30D1\u30C7\u30A3\u30F3\u30B0\u306A\
    \u3057)\u3002\ntemplate <int D, class T = long long>\nstruct MultiDimAccumulate\
    \ {\n    static_assert(D >= 2, \"D must be at least 2\");\n\n    array<int, D>\
    \ shape{};\n    array<size_t, D> strides{};\n    size_t total = 0;\n    long long\
    \ mod = 0;\n    vector<T> s;\n\n    MultiDimAccumulate() = default;\n\n    template\
    \ <class Grid>\n    explicit MultiDimAccumulate(const Grid& grid, long long mod_\
    \ = 0) : mod(mod_) {\n        static_assert(mda_detail::GridTraits<Grid>::dim\
    \ == D, \"grid dimension mismatch\");\n        assert(mod >= 0);\n\n        infer_shape<0>(grid);\n\
    \        size_t stride = 1;\n        for (int k = D - 1; k >= 0; --k) {\n    \
    \        strides[k] = stride;\n            stride *= static_cast<size_t>(shape[k]);\n\
    \        }\n        total = stride;\n        s.resize(total);\n        if (total\
    \ == 0) {\n            check_shape<0>(grid);\n            return;\n        }\n\
    \n        T* __restrict__ p = s.data();\n        if (mod == 0) {\n           \
    \ size_t pos = 0;\n            fill_nomod<0>(grid, p, pos);\n            for (int\
    \ k = D - 2; k >= 0; --k) {\n                int nk = shape[k];\n            \
    \    if (nk <= 1) continue;\n                size_t step = strides[k];\n     \
    \           size_t block = step * static_cast<size_t>(nk);\n                if\
    \ (block == total) {\n                    for (size_t i = step; i < total; ++i)\
    \ p[i] += p[i - step];\n                } else {\n                    for (size_t\
    \ base = 0; base < total; base += block) {\n                        T* cur = p\
    \ + base;\n                        for (size_t i = step; i < block; ++i) cur[i]\
    \ += cur[i - step];\n                    }\n                }\n            }\n\
    \        } else {\n            if constexpr (is_integral_v<T>) {\n           \
    \     size_t pos = 0;\n                fill_mod<0>(grid, p, pos, mod);\n     \
    \           for (int k = D - 2; k >= 0; --k) {\n                    int nk = shape[k];\n\
    \                    if (nk <= 1) continue;\n                    size_t step =\
    \ strides[k];\n                    size_t block = step * static_cast<size_t>(nk);\n\
    \                    if (block == total) {\n                        for (size_t\
    \ i = step; i < total; ++i) {\n                            T v = p[i] + p[i -\
    \ step];\n                            if (v >= mod) v -= mod;\n              \
    \              p[i] = v;\n                        }\n                    } else\
    \ {\n                        for (size_t base = 0; base < total; base += block)\
    \ {\n                            T* cur = p + base;\n                        \
    \    for (size_t i = step; i < block; ++i) {\n                               \
    \ T v = cur[i] + cur[i - step];\n                                if (v >= mod)\
    \ v -= mod;\n                                cur[i] = v;\n                   \
    \         }\n                        }\n                    }\n              \
    \  }\n            } else {\n                assert(false && \"mod is only supported\
    \ for integral types\");\n            }\n        }\n    }\n\n    // 0-index \u306E\
    \u5EA7\u6A19 coord \u3092\u5185\u90E8\u306E 1 \u6B21\u5143\u30A4\u30F3\u30C7\u30C3\
    \u30AF\u30B9\u306B\u5909\u63DB\u3059\u308B\u3002\n    size_t index(const array<int,\
    \ D>& coord) const {\n        size_t idx = 0;\n        for (int k = 0; k < D;\
    \ ++k) {\n            int c = coord[k];\n            assert(0 <= c && c < shape[k]);\n\
    \            idx += static_cast<size_t>(c) * strides[k];\n        }\n        return\
    \ idx;\n    }\n\n    // \u534A\u958B\u9818\u57DF [0, r[0]) x ... x [0, r[D-1])\
    \ \u306E\u7DCF\u548C\u3092 O(D) \u3067\u8FD4\u3059\u3002\n    T prefix(const array<int,\
    \ D>& r) const {\n        size_t idx = 0;\n        for (int k = 0; k < D; ++k)\
    \ {\n            int rk = r[k];\n            assert(0 <= rk && rk <= shape[k]);\n\
    \            if (rk == 0) return T(0);\n            idx += static_cast<size_t>(rk\
    \ - 1) * strides[k];\n        }\n        return s[idx];\n    }\n\n    // \u534A\
    \u958B\u9818\u57DF [l[0], r[0]) x ... x [l[D-1], r[D-1]) \u306E\u7DCF\u548C\u3092\
    \u8FD4\u3059\u3002\n    T query(const array<int, D>& l, const array<int, D>& r)\
    \ const {\n        if constexpr (D == 2) {\n            int r1 = l[0], c1 = l[1],\
    \ r2 = r[0], c2 = r[1];\n            assert(0 <= r1 && r1 <= r2 && r2 <= shape[0]);\n\
    \            assert(0 <= c1 && c1 <= c2 && c2 <= shape[1]);\n            if (r1\
    \ == r2 || c1 == c2) return T(0);\n            size_t st0 = strides[0];\n    \
    \        size_t idx = static_cast<size_t>(r2 - 1) * st0 + static_cast<size_t>(c2\
    \ - 1);\n            const T* p = s.data();\n            T ans = p[idx];\n   \
    \         if (r1) {\n                size_t dr = static_cast<size_t>(r2 - r1)\
    \ * st0;\n                ans -= p[idx - dr];\n                if (c1) {\n   \
    \                 size_t dc = static_cast<size_t>(c2 - c1);\n                \
    \    ans += p[idx - dr - dc] - p[idx - dc];\n                }\n            }\
    \ else if (c1) {\n                ans -= p[idx - static_cast<size_t>(c2 - c1)];\n\
    \            }\n            return reduce_mod(ans);\n        } else {\n      \
    \      ptrdiff_t steps[D];\n            ptrdiff_t idx = 0;\n            int m\
    \ = 0;\n            for (int k = 0; k < D; ++k) {\n                int lk = l[k],\
    \ rk = r[k];\n                assert(0 <= lk && lk <= rk && rk <= shape[k]);\n\
    \                if (lk == rk) return T(0);\n                ptrdiff_t st = static_cast<ptrdiff_t>(strides[k]);\n\
    \                idx += static_cast<ptrdiff_t>(rk - 1) * st;\n               \
    \ if (lk) steps[m++] = static_cast<ptrdiff_t>(lk - rk) * st;\n            }\n\
    \            return eval(idx, m, steps);\n        }\n    }\n\n    // \u9589\u9818\
    \u57DF [l[0], r[0]] x ... x [l[D-1], r[D-1]] \u306E\u7DCF\u548C\u3092\u8FD4\u3059\
    \u3002\n    T query_closed(const array<int, D>& l, const array<int, D>& r) const\
    \ {\n        if constexpr (D == 2) {\n            int r1 = l[0], c1 = l[1], r2\
    \ = r[0], c2 = r[1];\n            assert(0 <= r1 && r1 <= r2 && r2 < shape[0]);\n\
    \            assert(0 <= c1 && c1 <= c2 && c2 < shape[1]);\n            size_t\
    \ st0 = strides[0];\n            size_t idx = static_cast<size_t>(r2) * st0 +\
    \ static_cast<size_t>(c2);\n            const T* p = s.data();\n            T\
    \ ans = p[idx];\n            if (r1) {\n                size_t dr = static_cast<size_t>(r2\
    \ - r1 + 1) * st0;\n                ans -= p[idx - dr];\n                if (c1)\
    \ {\n                    size_t dc = static_cast<size_t>(c2 - c1 + 1);\n     \
    \               ans += p[idx - dr - dc] - p[idx - dc];\n                }\n  \
    \          } else if (c1) {\n                ans -= p[idx - static_cast<size_t>(c2\
    \ - c1 + 1)];\n            }\n            return reduce_mod(ans);\n        } else\
    \ {\n            ptrdiff_t steps[D];\n            ptrdiff_t idx = 0;\n       \
    \     int m = 0;\n            for (int k = 0; k < D; ++k) {\n                int\
    \ lk = l[k], rk = r[k];\n                assert(0 <= lk && lk <= rk && rk < shape[k]);\n\
    \                ptrdiff_t st = static_cast<ptrdiff_t>(strides[k]);\n        \
    \        idx += static_cast<ptrdiff_t>(rk) * st;\n                if (lk) steps[m++]\
    \ = static_cast<ptrdiff_t>(lk - rk - 1) * st;\n            }\n            return\
    \ eval(idx, m, steps);\n        }\n    }\n\n  private:\n    template <int K, class\
    \ Node>\n    void infer_shape(const Node& node) {\n        shape[K] = static_cast<int>(node.size());\n\
    \        if constexpr (K + 1 < D) {\n            if (!node.empty()) infer_shape<K\
    \ + 1>(node[0]);\n        }\n    }\n\n    template <int K, class Node>\n    void\
    \ check_shape(const Node& node) const {\n        assert(static_cast<int>(node.size())\
    \ == shape[K]);\n        if constexpr (K + 1 < D) {\n            for (const auto&\
    \ sub : node) check_shape<K + 1>(sub);\n        }\n    }\n\n    template <int\
    \ K, class Node>\n    void fill_nomod(const Node& node, T* __restrict__ p, size_t&\
    \ pos) const {\n        assert(static_cast<int>(node.size()) == shape[K]);\n \
    \       if constexpr (K + 1 == D) {\n            T acc = T(0);\n            for\
    \ (const auto& x : node) {\n                acc += static_cast<T>(x);\n      \
    \          p[pos++] = acc;\n            }\n        } else {\n            for (const\
    \ auto& sub : node) fill_nomod<K + 1>(sub, p, pos);\n        }\n    }\n\n    template\
    \ <int K, class Node>\n    void fill_mod(const Node& node, T* __restrict__ p,\
    \ size_t& pos, long long m) const {\n        assert(static_cast<int>(node.size())\
    \ == shape[K]);\n        if constexpr (K + 1 == D) {\n            T acc = T(0);\n\
    \            for (const auto& x : node) {\n                T v = static_cast<T>(x)\
    \ % m;\n                if (v < 0) v += m;\n                acc += v;\n      \
    \          if (acc >= m) acc -= m;\n                p[pos++] = acc;\n        \
    \    }\n        } else {\n            for (const auto& sub : node) fill_mod<K\
    \ + 1>(sub, p, pos, m);\n        }\n    }\n\n    inline T reduce_mod(T ans) const\
    \ {\n        if constexpr (is_integral_v<T>) {\n            if (mod) {\n     \
    \           ans %= mod;\n                if (ans < 0) ans += mod;\n          \
    \  }\n        }\n        return ans;\n    }\n\n    inline T eval(ptrdiff_t idx,\
    \ int m, ptrdiff_t* steps) const {\n        const T* __restrict__ p = s.data();\n\
    \        T ans;\n        if (m == 0) {\n            ans = p[idx];\n        } else\
    \ if (m == 1) {\n            ans = p[idx] - p[idx + steps[0]];\n        } else\
    \ if (m == 2) {\n            ptrdiff_t s0 = steps[0], s1 = steps[1];\n       \
    \     ans = p[idx] - p[idx + s0] - p[idx + s1] + p[idx + s0 + s1];\n        }\
    \ else if (m == 3) {\n            ptrdiff_t s0 = steps[0], s1 = steps[1], s2 =\
    \ steps[2];\n            ptrdiff_t i0 = idx + s0, i1 = idx + s1;\n           \
    \ ans = p[idx] - p[i0] - p[i1] - p[idx + s2] + p[i0 + s1] + p[i0 + s2] + p[i1\
    \ + s2] -\n                  p[i0 + s1 + s2];\n        } else {\n            //\
    \ Gray code \u9806\u306B 2^m \u500B\u306E\u9802\u70B9\u3092 4 \u624B\u305A\u3064\
    \u5C55\u958B\u3057\u3066\u5DE1\u56DE\u3059\u308B\u3002\n            ans = p[idx];\n\
    \            ptrdiff_t s0 = steps[0], s1 = steps[1];\n            unsigned int\
    \ limit = 1u << m;\n            for (unsigned int t = 4; t < limit; t += 4) {\n\
    \                idx += s0;\n                s0 = -s0;\n                ans -=\
    \ p[idx];\n                idx += s1;\n                s1 = -s1;\n           \
    \     ans += p[idx];\n                idx += s0;\n                s0 = -s0;\n\
    \                ans -= p[idx];\n                int b = __builtin_ctz(t);\n \
    \               ptrdiff_t step = steps[b];\n                idx += step;\n   \
    \             steps[b] = -step;\n                ans += p[idx];\n            }\n\
    \            idx += s0;\n            ans -= p[idx];\n            idx += s1;\n\
    \            ans += p[idx];\n            ans -= p[idx - s0];\n        }\n    \
    \    return reduce_mod(ans);\n    }\n};\n\ntemplate <class Grid>\nMultiDimAccumulate(const\
    \ Grid&, long long = 0)\n    -> MultiDimAccumulate<mda_detail::GridTraits<Grid>::dim,\
    \ mda_detail::SumType<Grid>>;\n#endif\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/techniques/MultiDimAccumulate.cpp
  requiredBy: []
  timestamp: '2026-12-31 12:37:52+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/techniques/MultiDimAccumulate.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/techniques/MultiDimAccumulate.cpp
- /library/algorithm_library/cpp-from-py/techniques/MultiDimAccumulate.cpp.html
title: algorithm_library/cpp-from-py/techniques/MultiDimAccumulate.cpp
---
