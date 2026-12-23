#include <bits/stdc++.h>
#include "Barrett.cpp"
using namespace std;

struct FFT {
    int mod, g;
    Barrett barrett;

    using T = long long;
    static int bsf(unsigned x) { return __builtin_ctz(x); }
    int rank2;
    vector<T> root, iroot, rate2, irate2, rate3, irate3;
    explicit FFT(int m)
        : mod(m), g(primitive_root_constexpr(m)), barrett(m), rank2(bsf(m - 1)), root(rank2 + 1),
          iroot(rank2 + 1), rate2(rank2), irate2(rank2), rate3(rank2), irate3(rank2) {
        root[rank2] = modpow(g, (mod - 1) >> rank2);
        iroot[rank2] = modpow(root[rank2], mod - 2);
        for (int i = rank2; i > 0; --i) {
            root[i - 1] = root[i] * root[i] % mod;
            iroot[i - 1] = iroot[i] * iroot[i] % mod;
        }
        for (int k : {2, 3}) {
            T w = 1, iw = 1;
            for (int i = k; i <= rank2; i++) {
                (k == 2 ? rate2 : rate3)[i - k] = root[i] * w % mod;
                (k == 2 ? irate2 : irate3)[i - k] = iroot[i] * iw % mod;
                w = w * iroot[i] % mod;
                iw = iw * root[i] % mod;
            }
        }
    }

    long long modpow(long long a, long long e) const {
        long long r = 1;
        while (e) {
            if (e & 1) r = r * a % mod;
            a = a * a % mod;
            e >>= 1;
        }
        return r;
    }

    static int primitive_root_constexpr(int m) {
        if (m == 2) return 1;
        if (m == 167772161) return 3;
        if (m == 469762049) return 3;
        if (m == 754974721) return 11;
        if (m == 998244353) return 3;
        vector<int> divs;
        int x = (m - 1) / 2;
        divs.push_back(2);
        while (x % 2 == 0)
            x /= 2;
        for (long long i = 3; i * i <= x; i += 2) {
            if (x % i == 0) {
                divs.push_back((int)i);
                while (x % i == 0)
                    x /= i;
            }
        }
        if (x > 1) divs.push_back(x);
        for (int g = 2;; g++) {
            bool ok = true;
            for (int d : divs) {
                long long r = 1, a = g, e = (m - 1) / d;
                while (e) {
                    if (e & 1) r = r * a % m;
                    a = a * a % m;
                    e >>= 1;
                }
                if (r == 1) {
                    ok = false;
                    break;
                }
            }
            if (ok) return g;
        }
    }

    T mul_mod(T a, T b) const { return barrett.reduce(a * b); }
    T plus_mod(T a, T b) const { return a + b >= mod ? a + b - mod : a + b; }
    T minus_mod(T a, T b) const { return a < b ? a + mod - b : a - b; }

    // 4 点ずつまとめて計算し、段数が奇数のときだけ 2 点の段を使う。
    template <bool Inv> void transform(vector<T>& a) const {
        int n = a.size();
        assert(n > 0 && !(n & (n - 1)) && bsf(n) <= rank2);
        int h = bsf(n);
        for (int done = 0; done < h;) {
            int step = min(2, h - done), groups = 1 << (Inv ? h - done - step : done),
                p = n / groups >> step;
            const auto& rate = step == 1 ? (Inv ? irate2 : rate2) : (Inv ? irate3 : rate3);
            T w = 1;
            for (int s = 0; s < groups; s++) {
                T* b = a.data() + (s * p << step);
                if (step == 1) {
                    for (int i = 0; i < p; i++) {
                        T x = b[i], y = b[i + p];
                        if (!Inv) y = mul_mod(y, w);
                        b[i] = plus_mod(x, y);
                        b[i + p] = minus_mod(x, y);
                        if (Inv) b[i + p] = mul_mod(b[i + p], w);
                    }
                } else {
                    T w2 = mul_mod(w, w), w3 = mul_mod(w2, w), imag = Inv ? iroot[2] : root[2];
                    for (int i = 0; i < p; i++) {
                        T x = b[i], y = b[i + p], z = b[i + 2 * p], t = b[i + 3 * p];
                        if constexpr (Inv) {
                            T a0 = plus_mod(x, y), a1 = minus_mod(x, y);
                            T a2 = plus_mod(z, t), a3 = mul_mod(minus_mod(z, t), imag);
                            b[i] = plus_mod(a0, a2);
                            b[i + p] = mul_mod(plus_mod(a1, a3), w);
                            b[i + 2 * p] = mul_mod(minus_mod(a0, a2), w2);
                            b[i + 3 * p] = mul_mod(minus_mod(a1, a3), w3);
                        } else {
                            y = mul_mod(y, w);
                            z = mul_mod(z, w2);
                            t = mul_mod(t, w3);
                            T a0 = plus_mod(x, z), a1 = minus_mod(x, z);
                            T a2 = plus_mod(y, t), a3 = mul_mod(minus_mod(y, t), imag);
                            b[i] = plus_mod(a0, a2);
                            b[i + p] = minus_mod(a0, a2);
                            b[i + 2 * p] = plus_mod(a1, a3);
                            b[i + 3 * p] = minus_mod(a1, a3);
                        }
                    }
                }
                if (s + 1 < groups) w = mul_mod(w, rate[bsf(~s)]);
            }
            done += step;
        }
    }
    void butterfly(vector<T>& a) const { transform<false>(a); }
    void butterfly_inv(vector<T>& a) const { transform<true>(a); }
    void ntt(vector<T>& a, bool inverse) const {
        if (!inverse) return butterfly(a);
        butterfly_inv(a);
        T inv = modpow(a.size(), mod - 2);
        for (T& x : a)
            x = mul_mod(x, inv);
    }

    vector<long long> convolution(vector<long long> a, vector<long long> b) const {
        int n = (int)a.size(), m = (int)b.size();
        if (n == 0 || m == 0) return {};
        auto normalize = [&](T& x) {
            if (uint64_t(x) < uint64_t(mod)) return;
            x %= mod;
            if (x < 0) x += mod;
        };
        for (auto& x : a) normalize(x);
        for (auto& x : b) normalize(x);
        if (min(n, m) <= 40) {
            vector<long long> res(n + m - 1);
            for (int i = 0; i < n; i++)
                for (int j = 0; j < m; j++)
                    res[i + j] = barrett.reduce(res[i + j] + a[i] * b[j]);
            return res;
        }
        int z = 1;
        while (z < n + m - 1)
            z <<= 1;
        a.resize(z);
        b.resize(z);
        ntt(a, false);
        ntt(b, false);
        for (int i = 0; i < z; i++)
            a[i] = mul_mod(a[i], b[i]);
        ntt(a, true);
        a.resize(n + m - 1);
        return a;
    }
};
