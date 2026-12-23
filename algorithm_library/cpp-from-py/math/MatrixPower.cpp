#include <bits/stdc++.h>
#if defined(__x86_64__) && defined(__GNUC__)
#include <immintrin.h>
#endif
using namespace std;

using Matrix = vector<vector<long long>>;

inline uint64_t matrix_norm_mod(long long x, long long mod) {
    if (static_cast<unsigned long long>(x) < static_cast<unsigned long long>(mod))
        return static_cast<uint64_t>(x);
    x %= mod;
    return static_cast<uint64_t>(x < 0 ? x + mod : x);
}

namespace matrix_detail {
#if defined(__x86_64__) && defined(__GNUC__)
// 右行列の各行を一度読み、左の R 行に使い回す。1 行ならベクトル積と共通。
template <int R, class E>
__attribute__((target("avx2")))
bool multiply_avx2(const vector<long long>* a, const vector<vector<E>>& b, vector<long long>* c,
                   uint64_t mod, uint64_t* __restrict__ acc) {
    static_assert(is_same_v<E, long long> || is_same_v<E, uint32_t>);
    int cols = b.front().size(), k = b.size();
    // a < mod, b < 2^bits なら limit 個の積の和は threshold 未満。
    // threshold は mod の倍数で 2^63 以下。各バッチ後に 1 回引けばよい。
    int bits = mod <= (1ULL << 30) ? 30 : 31;
    int limit = 1 << (63 - 2 * bits);
    uint64_t threshold = mod << (63 - bits);
    __m256i bound = _mm256_set1_epi64x(threshold);
    __m256i seen = _mm256_setzero_si256();
    uint64_t tail = 0;
    fill_n(acc, R * cols, 0);
    int cnt = 0;
    for (int i = 0; i < k; ++i) {
        uint64_t x[R], any = 0;
        __m256i vx[R];
#pragma GCC unroll 4
        for (int t = 0; t < R; ++t) {
            x[t] = matrix_norm_mod(a[t][i], mod);
            any |= x[t];
            vx[t] = _mm256_set1_epi64x(x[t]);
        }
        if (!any) continue;
        const E* row = b[i].data();
        int j = 0;
        for (; j + 4 <= cols; j += 4) {
            __m256i y;
            if constexpr (is_signed_v<E>) {
                y = _mm256_loadu_si256((const __m256i*)(row + j));
                seen = _mm256_or_si256(seen, y);
            } else {
                y = _mm256_cvtepu32_epi64(_mm_loadu_si128((const __m128i*)(row + j)));
            }
#pragma GCC unroll 4
            for (int t = 0; t < R; ++t) {
                auto p = (__m256i*)(acc + t * cols + j);
                __m256i sum = _mm256_loadu_si256(p);
                _mm256_storeu_si256(p, _mm256_add_epi64(sum, _mm256_mul_epu32(vx[t], y)));
            }
        }
        for (; j < cols; ++j) {
            if constexpr (is_signed_v<E>) tail |= row[j];
#pragma GCC unroll 4
            for (int t = 0; t < R; ++t) acc[t * cols + j] += x[t] * row[j];
        }
        if (++cnt == limit) {
            j = 0;
            for (; j + 4 <= R * cols; j += 4) {
                auto p = (__m256i*)(acc + j);
                // 差は [-2^63, 2^63) に収まる。負の場合だけ戻す。
                __m256i d = _mm256_sub_epi64(_mm256_loadu_si256(p), bound);
                __m256i neg = _mm256_cmpgt_epi64(_mm256_setzero_si256(), d);
                _mm256_storeu_si256(p, _mm256_add_epi64(d, _mm256_and_si256(neg, bound)));
            }
            for (; j < R * cols; ++j)
                if (acc[j] >= threshold) acc[j] -= threshold;
            cnt = 0;
        }
    }
    // 負数や上限を超える値を含む場合は、正規化する汎用版で計算し直す。
    if constexpr (is_signed_v<E>) {
        __m256i high = _mm256_set1_epi64x(-(1LL << bits));
        if ((tail >> bits) || !_mm256_testz_si256(seen, high)) return false;
    }
    for (int t = 0; t < R; ++t)
        for (int j = 0; j < cols; ++j) c[t][j] = acc[t * cols + j] % mod;
    return true;
}
#endif

// 行列積では正規化した右行列を使い回す。ベクトル積では元の行を直接読む。
template <int R, class E, class Acc>
void multiply_rows(const vector<long long>* a, const vector<vector<E>>& b,
                   vector<long long>* c, uint64_t mod, Acc* __restrict__ acc) {
    int cols = b.front().size(), k = b.size();
#if defined(__x86_64__) && defined(__GNUC__)
    if constexpr (is_same_v<Acc, uint64_t>) {
        if (cols >= 4 && __builtin_cpu_supports("avx2") &&
            multiply_avx2<R>(a, b, c, mod, acc)) return;
    }
#endif
    int limit = mod <= (1ULL << 30) ? 8 : 2;
    Acc threshold = Acc(limit) * mod * mod;
    fill_n(acc, R * cols, 0);
    int cnt = 0;
    for (int i = 0; i < k; ++i) {
        uint64_t x[R], any = 0;
#pragma GCC unroll 4
        for (int t = 0; t < R; ++t) {
            x[t] = matrix_norm_mod(a[t][i], mod);
            any |= x[t];
        }
        if (!any) continue;
        const E* row = b[i].data();
        for (int j = 0; j < cols; ++j) {
            uint64_t y = row[j];
            if constexpr (is_signed_v<E>) y = matrix_norm_mod(row[j], mod);
#pragma GCC unroll 4
            for (int t = 0; t < R; ++t) acc[t * cols + j] += Acc(x[t]) * y;
        }
        if (++cnt == limit) {
            for (int j = 0; j < R * cols; ++j)
                acc[j] -= threshold & -Acc(acc[j] >= threshold);
            cnt = 0;
        }
    }
    for (int t = 0; t < R; ++t)
        for (int j = 0; j < cols; ++j) c[t][j] = acc[t * cols + j] % mod;
}

template <class E, class Acc>
void multiply(const Matrix& a, const Matrix& b, Matrix& c, uint64_t mod) {
    int rows = a.size(), k = b.size(), cols = b.front().size();
    vector<vector<E>> normalized(k);
    for (int i = 0; i < k; ++i) {
        normalized[i].resize(cols);
        for (int j = 0; j < cols; ++j) normalized[i][j] = matrix_norm_mod(b[i][j], mod);
    }
    vector<Acc> acc(4 * cols);
    int i = 0;
    for (; i + 4 <= rows; i += 4)
        multiply_rows<4>(&a[i], normalized, &c[i], mod, acc.data());
    for (; i < rows; ++i)
        multiply_rows<1>(&a[i], normalized, &c[i], mod, acc.data());
}
}  // namespace matrix_detail

vector<long long> vec_mul(const vector<long long>& v, const Matrix& m, long long mod) {
    assert(v.size() == m.size() && mod > 0);
    int n = m.empty() ? 0 : (int)m[0].size();
    vector<long long> ans(n);
    if (!n || mod == 1) return ans;
    if (mod <= (1LL << 31)) {
        vector<uint64_t> acc(n);
        matrix_detail::multiply_rows<1>(&v, m, &ans, mod, acc.data());
    } else {
        vector<__uint128_t> acc(n);
        matrix_detail::multiply_rows<1>(&v, m, &ans, mod, acc.data());
    }
    return ans;
}

Matrix mat_mul(const Matrix& a, const Matrix& b, long long mod) {
    assert(mod > 0);
    int cols = b.empty() ? 0 : (int)b.front().size();
    Matrix c(a.size(), vector<long long>(cols));
    if (a.empty() || !cols || mod == 1) return c;
    for (const auto& row : a) assert(row.size() == b.size());
    if (mod <= (1LL << 31))
        matrix_detail::multiply<uint32_t, uint64_t>(a, b, c, mod);
    else
        matrix_detail::multiply<uint64_t, __uint128_t>(a, b, c, mod);
    return c;
}

Matrix mat_pow(Matrix m, unsigned long long k, long long mod) {
    assert(mod > 0);
    Matrix res;
    if (!k) {
        res.assign(m.size(), vector<long long>(m.size(), 0));
        for (size_t i = 0; i < m.size(); i++)
            res[i][i] = 1 % mod;
        return res;
    }
    for (auto& row : m)
        for (auto& x : row)
            x = static_cast<long long>(matrix_norm_mod(x, mod));
    while (k) {
        if (k & 1) res = res.empty() ? m : mat_mul(m, res, mod);
        k >>= 1;
        if (k) m = mat_mul(m, m, mod);
    }
    return res;
}
