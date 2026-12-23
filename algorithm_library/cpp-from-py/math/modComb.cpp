#ifndef CPP_FROM_PY_COMB
#define CPP_FROM_PY_COMB
#include "extGCD.cpp"
// n! が mod と互いに素であること。C は O(1)、nCk は n が上限を超えても min(k,n-k)
// が上限内なら使える。
struct Comb {
    long long mod;
    vector<long long> fact, inv;
    Comb(int n, long long mod) : mod(mod), fact(n + 1, 1), inv(n + 1, 1) {
        for (int i = 2; i <= n; i++)
            fact[i] = __int128_t(fact[i - 1]) * i % mod;
        inv[n] = modinv(fact[n], mod);
        for (int i = n; i > 0; i--)
            inv[i - 1] = __int128_t(inv[i]) * i % mod;
    }
    long long C(int n, int k) const {
        if (k < 0 || k > n) return 0;
        assert(n < (int)fact.size());
        return __int128_t(fact[n]) * inv[k] % mod * inv[n - k] % mod;
    }
    long long H(int n, int r) const { return n ? C(n + r - 1, r) : r == 0; }
    long long nCk(long long n, long long k) const {
        if (k < 0 || k > n) return 0;
        k = min(k, n - k);
        assert(k < (long long)inv.size());
        n %= mod;
        if (n < k) return 0;
        long long res = inv[k];
        for (int i = 0; i < k; i++)
            res = __int128_t(res) * (n - i) % mod;
        return res;
    }
};
using CombAll = Comb;

struct PascalsTriangle {
    long long mod;
    vector<vector<long long>> binom;

    PascalsTriangle(int N, long long mod_) : mod(mod_), binom(N + 1, vector<long long>(N + 1, 0)) {
        for (int i = 0; i <= N; i++) {
            binom[i][0] = 1;
            for (int j = 1; j <= i; j++)
                binom[i][j] = (binom[i - 1][j - 1] + binom[i - 1][j]) % mod;
        }
    }

    long long C(int n, int k) const {
        assert(0 <= k && k <= n);
        return binom[n][k];
    }

    long long H(int n, int k) const {
        assert(n >= 0 && k >= 0);
        return n ? C(n + k - 1, k) : k == 0;
    }
};
#endif
