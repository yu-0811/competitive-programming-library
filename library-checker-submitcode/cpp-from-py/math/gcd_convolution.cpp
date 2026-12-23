// problem: https://judge.yosupo.jp/problem/gcd_convolution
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
    vector<long long> c(n + 1);
    for (int d = 1; d <= n; d++) {
        long long sa = 0, sb = 0;
        for (int j = d; j <= n; j += d) {
            sa += a[j];
            sb += b[j];
        }
        c[d] = (sa % MOD) * (sb % MOD) % MOD;
    }
    vector<long long> ans(n + 1);
    for (int i = 1; i <= n; i++) {
        long long ci = c[i];
        for (int d : sieve.divisors(i)) {
            ans[d] += (long long)sieve.mebius[i / d] * ci;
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
