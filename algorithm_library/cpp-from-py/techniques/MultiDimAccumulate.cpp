#ifndef CPP_FROM_PY_MULTI_DIM_ACCUMULATE
#define CPP_FROM_PY_MULTI_DIM_ACCUMULATE
#include <bits/stdc++.h>
using namespace std;

namespace mda_detail {
template <class T>
struct GridTraits {
    static constexpr int dim = 0;
    using value_type = T;
};
template <class T, class Alloc>
struct GridTraits<vector<T, Alloc>> {
    static constexpr int dim = 1 + GridTraits<T>::dim;
    using value_type = typename GridTraits<T>::value_type;
};
template <class T, size_t N>
struct GridTraits<array<T, N>> {
    static constexpr int dim = 1 + GridTraits<T>::dim;
    using value_type = typename GridTraits<T>::value_type;
};
template <class Grid>
using SumType = conditional_t<
    is_integral_v<typename GridTraits<Grid>::value_type>,
    long long,
    typename GridTraits<Grid>::value_type>;
}  // namespace mda_detail

// 多次元累積和。2 次元以上の配列に対して矩形領域の総和を求める。
// 座標 (coord, l, r) は各軸の 0-index を並べた array<int, D> (例: {i, j}, {x, y, z})。
// query / prefix の区間は半開区間 [l[k], r[k])。
// 構築 O(D * N), prefix O(D), query O(D + 2^m) (m <= D), 空間 O(N) (パディングなし)。
template <int D, class T = long long>
struct MultiDimAccumulate {
    static_assert(D >= 2, "D must be at least 2");

    array<int, D> shape{};
    array<size_t, D> strides{};
    size_t total = 0;
    long long mod = 0;
    vector<T> s;

    MultiDimAccumulate() = default;

    template <class Grid>
    explicit MultiDimAccumulate(const Grid& grid, long long mod_ = 0) : mod(mod_) {
        static_assert(mda_detail::GridTraits<Grid>::dim == D, "grid dimension mismatch");
        assert(mod >= 0);

        infer_shape<0>(grid);
        size_t stride = 1;
        for (int k = D - 1; k >= 0; --k) {
            strides[k] = stride;
            stride *= static_cast<size_t>(shape[k]);
        }
        total = stride;
        s.resize(total);
        if (total == 0) {
            check_shape<0>(grid);
            return;
        }

        T* __restrict__ p = s.data();
        if (mod == 0) {
            size_t pos = 0;
            fill_nomod<0>(grid, p, pos);
            for (int k = D - 2; k >= 0; --k) {
                int nk = shape[k];
                if (nk <= 1) continue;
                size_t step = strides[k];
                size_t block = step * static_cast<size_t>(nk);
                if (block == total) {
                    for (size_t i = step; i < total; ++i) p[i] += p[i - step];
                } else {
                    for (size_t base = 0; base < total; base += block) {
                        T* cur = p + base;
                        for (size_t i = step; i < block; ++i) cur[i] += cur[i - step];
                    }
                }
            }
        } else {
            if constexpr (is_integral_v<T>) {
                size_t pos = 0;
                fill_mod<0>(grid, p, pos, mod);
                for (int k = D - 2; k >= 0; --k) {
                    int nk = shape[k];
                    if (nk <= 1) continue;
                    size_t step = strides[k];
                    size_t block = step * static_cast<size_t>(nk);
                    if (block == total) {
                        for (size_t i = step; i < total; ++i) {
                            T v = p[i] + p[i - step];
                            if (v >= mod) v -= mod;
                            p[i] = v;
                        }
                    } else {
                        for (size_t base = 0; base < total; base += block) {
                            T* cur = p + base;
                            for (size_t i = step; i < block; ++i) {
                                T v = cur[i] + cur[i - step];
                                if (v >= mod) v -= mod;
                                cur[i] = v;
                            }
                        }
                    }
                }
            } else {
                assert(false && "mod is only supported for integral types");
            }
        }
    }

    // 0-index の座標 coord を内部の 1 次元インデックスに変換する。
    size_t index(const array<int, D>& coord) const {
        size_t idx = 0;
        for (int k = 0; k < D; ++k) {
            int c = coord[k];
            assert(0 <= c && c < shape[k]);
            idx += static_cast<size_t>(c) * strides[k];
        }
        return idx;
    }

    // 半開領域 [0, r[0]) x ... x [0, r[D-1]) の総和を O(D) で返す。
    T prefix(const array<int, D>& r) const {
        size_t idx = 0;
        for (int k = 0; k < D; ++k) {
            int rk = r[k];
            assert(0 <= rk && rk <= shape[k]);
            if (rk == 0) return T(0);
            idx += static_cast<size_t>(rk - 1) * strides[k];
        }
        return s[idx];
    }

    // 半開領域 [l[0], r[0]) x ... x [l[D-1], r[D-1]) の総和を返す。
    T query(const array<int, D>& l, const array<int, D>& r) const {
        if constexpr (D == 2) {
            int r1 = l[0], c1 = l[1], r2 = r[0], c2 = r[1];
            assert(0 <= r1 && r1 <= r2 && r2 <= shape[0]);
            assert(0 <= c1 && c1 <= c2 && c2 <= shape[1]);
            if (r1 == r2 || c1 == c2) return T(0);
            size_t st0 = strides[0];
            size_t idx = static_cast<size_t>(r2 - 1) * st0 + static_cast<size_t>(c2 - 1);
            const T* p = s.data();
            T ans = p[idx];
            if (r1) {
                size_t dr = static_cast<size_t>(r2 - r1) * st0;
                ans -= p[idx - dr];
                if (c1) {
                    size_t dc = static_cast<size_t>(c2 - c1);
                    ans += p[idx - dr - dc] - p[idx - dc];
                }
            } else if (c1) {
                ans -= p[idx - static_cast<size_t>(c2 - c1)];
            }
            return reduce_mod(ans);
        } else {
            ptrdiff_t steps[D];
            ptrdiff_t idx = 0;
            int m = 0;
            for (int k = 0; k < D; ++k) {
                int lk = l[k], rk = r[k];
                assert(0 <= lk && lk <= rk && rk <= shape[k]);
                if (lk == rk) return T(0);
                ptrdiff_t st = static_cast<ptrdiff_t>(strides[k]);
                idx += static_cast<ptrdiff_t>(rk - 1) * st;
                if (lk) steps[m++] = static_cast<ptrdiff_t>(lk - rk) * st;
            }
            return eval(idx, m, steps);
        }
    }

    // 閉領域 [l[0], r[0]] x ... x [l[D-1], r[D-1]] の総和を返す。
    T query_closed(const array<int, D>& l, const array<int, D>& r) const {
        if constexpr (D == 2) {
            int r1 = l[0], c1 = l[1], r2 = r[0], c2 = r[1];
            assert(0 <= r1 && r1 <= r2 && r2 < shape[0]);
            assert(0 <= c1 && c1 <= c2 && c2 < shape[1]);
            size_t st0 = strides[0];
            size_t idx = static_cast<size_t>(r2) * st0 + static_cast<size_t>(c2);
            const T* p = s.data();
            T ans = p[idx];
            if (r1) {
                size_t dr = static_cast<size_t>(r2 - r1 + 1) * st0;
                ans -= p[idx - dr];
                if (c1) {
                    size_t dc = static_cast<size_t>(c2 - c1 + 1);
                    ans += p[idx - dr - dc] - p[idx - dc];
                }
            } else if (c1) {
                ans -= p[idx - static_cast<size_t>(c2 - c1 + 1)];
            }
            return reduce_mod(ans);
        } else {
            ptrdiff_t steps[D];
            ptrdiff_t idx = 0;
            int m = 0;
            for (int k = 0; k < D; ++k) {
                int lk = l[k], rk = r[k];
                assert(0 <= lk && lk <= rk && rk < shape[k]);
                ptrdiff_t st = static_cast<ptrdiff_t>(strides[k]);
                idx += static_cast<ptrdiff_t>(rk) * st;
                if (lk) steps[m++] = static_cast<ptrdiff_t>(lk - rk - 1) * st;
            }
            return eval(idx, m, steps);
        }
    }

  private:
    template <int K, class Node>
    void infer_shape(const Node& node) {
        shape[K] = static_cast<int>(node.size());
        if constexpr (K + 1 < D) {
            if (!node.empty()) infer_shape<K + 1>(node[0]);
        }
    }

    template <int K, class Node>
    void check_shape(const Node& node) const {
        assert(static_cast<int>(node.size()) == shape[K]);
        if constexpr (K + 1 < D) {
            for (const auto& sub : node) check_shape<K + 1>(sub);
        }
    }

    template <int K, class Node>
    void fill_nomod(const Node& node, T* __restrict__ p, size_t& pos) const {
        assert(static_cast<int>(node.size()) == shape[K]);
        if constexpr (K + 1 == D) {
            T acc = T(0);
            for (const auto& x : node) {
                acc += static_cast<T>(x);
                p[pos++] = acc;
            }
        } else {
            for (const auto& sub : node) fill_nomod<K + 1>(sub, p, pos);
        }
    }

    template <int K, class Node>
    void fill_mod(const Node& node, T* __restrict__ p, size_t& pos, long long m) const {
        assert(static_cast<int>(node.size()) == shape[K]);
        if constexpr (K + 1 == D) {
            T acc = T(0);
            for (const auto& x : node) {
                T v = static_cast<T>(x) % m;
                if (v < 0) v += m;
                acc += v;
                if (acc >= m) acc -= m;
                p[pos++] = acc;
            }
        } else {
            for (const auto& sub : node) fill_mod<K + 1>(sub, p, pos, m);
        }
    }

    inline T reduce_mod(T ans) const {
        if constexpr (is_integral_v<T>) {
            if (mod) {
                ans %= mod;
                if (ans < 0) ans += mod;
            }
        }
        return ans;
    }

    inline T eval(ptrdiff_t idx, int m, ptrdiff_t* steps) const {
        const T* __restrict__ p = s.data();
        T ans;
        if (m == 0) {
            ans = p[idx];
        } else if (m == 1) {
            ans = p[idx] - p[idx + steps[0]];
        } else if (m == 2) {
            ptrdiff_t s0 = steps[0], s1 = steps[1];
            ans = p[idx] - p[idx + s0] - p[idx + s1] + p[idx + s0 + s1];
        } else if (m == 3) {
            ptrdiff_t s0 = steps[0], s1 = steps[1], s2 = steps[2];
            ptrdiff_t i0 = idx + s0, i1 = idx + s1;
            ans = p[idx] - p[i0] - p[i1] - p[idx + s2] + p[i0 + s1] + p[i0 + s2] + p[i1 + s2] -
                  p[i0 + s1 + s2];
        } else {
            // Gray code 順に 2^m 個の頂点を 4 手ずつ展開して巡回する。
            ans = p[idx];
            ptrdiff_t s0 = steps[0], s1 = steps[1];
            unsigned int limit = 1u << m;
            for (unsigned int t = 4; t < limit; t += 4) {
                idx += s0;
                s0 = -s0;
                ans -= p[idx];
                idx += s1;
                s1 = -s1;
                ans += p[idx];
                idx += s0;
                s0 = -s0;
                ans -= p[idx];
                int b = __builtin_ctz(t);
                ptrdiff_t step = steps[b];
                idx += step;
                steps[b] = -step;
                ans += p[idx];
            }
            idx += s0;
            ans -= p[idx];
            idx += s1;
            ans += p[idx];
            ans -= p[idx - s0];
        }
        return reduce_mod(ans);
    }
};

template <class Grid>
MultiDimAccumulate(const Grid&, long long = 0)
    -> MultiDimAccumulate<mda_detail::GridTraits<Grid>::dim, mda_detail::SumType<Grid>>;
#endif
