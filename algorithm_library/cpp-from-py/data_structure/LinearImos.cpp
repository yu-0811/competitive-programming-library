#include <bits/stdc++.h>
using namespace std;

struct LinearImos {
    int n;
    long long mod;
    vector<__int128_t> delta;
    explicit LinearImos(int n, long long mod = 0) : n(n), mod(mod), delta(n + 2) {}
    void add_arithmetic(int l, int r, __int128_t start, __int128_t diff) {
        if (l >= r) return;
        auto stop = start + (r - l) * diff;
        delta[l] += start;
        delta[l + 1] += diff - start;
        delta[r] -= stop;
        delta[r + 1] += stop - diff;
    }
    void add_linear(int l, int r, long long a, long long b) {
        add_arithmetic(l, r, (__int128_t)a * l + b, a);
    }
    vector<long long> build() const {
        vector<long long> res(n);
        __int128_t slope = 0, value = 0;
        for (int i = 0; i < n; i++) {
            slope += delta[i];
            value += slope;
            res[i] = mod ? (value % mod + mod) % mod : value;
        }
        return res;
    }
};
