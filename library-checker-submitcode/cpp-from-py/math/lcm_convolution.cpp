// problem: https://judge.yosupo.jp/problem/lcm_convolution
#include "algorithm_library/cpp-from-py/math/PIE.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<long long> a(n + 1), b(n + 1);
    for (int i = 1; i <= n; i++) cin >> a[i];
    for (int i = 1; i <= n; i++) cin >> b[i];
    PIE sieve(n);

    vector<long long> fa(n + 1), fb(n + 1);
    for (int d = 1; d <= n; d++) {
        long long ad = a[d], bd = b[d];
        if (ad) {
            for (int k = d; k <= n; k += d) fa[k] += ad;
        }
        if (bd) {
            for (int k = d; k <= n; k += d) fb[k] += bd;
        }
    }

    vector<long long> h(n + 1);
    for (int k = 1; k <= n; k++) {
        h[k] = (fa[k] % MOD) * (fb[k] % MOD) % MOD;
    }

    vector<long long> ans(n + 1);
    for (int m = 1; m <= n; m++) {
        int mum = sieve.mebius[m];
        if (!mum) continue;
        if (mum == 1) {
            for (int d = 1, dm = m; dm <= n; d++, dm += m) ans[dm] += h[d];
        } else {
            for (int d = 1, dm = m; dm <= n; d++, dm += m) ans[dm] -= h[d];
        }
    }

    for (int i = 1; i <= n; i++) {
        if (i > 1) cout << ' ';
        long long x = ans[i] % MOD;
        if (x < 0) x += MOD;
        cout << x;
    }
    cout << '\n';
    return 0;
}
