// problem: https://judge.yosupo.jp/problem/bitwise_and_convolution
#include "algorithm_library/cpp-from-py/math/mobius.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;
    int size = 1 << N;
    vector<long long> a(size), b(size);
    for (int i = 0; i < size; i++) cin >> a[i];
    for (int i = 0; i < size; i++) cin >> b[i];
    for (int i = 0; i < N; i++) {
        int bit = 1 << i;
        for (int start = 0; start < size; start += 2 * bit) {
            for (int mask = start; mask < start + bit; mask++) {
                a[mask] += a[mask + bit];
                b[mask] += b[mask + bit];
            }
        }
    }
    vector<long long> result(size);
    for (int i = 0; i < size; i++) {
        result[i] = (a[i] % MOD) * (b[i] % MOD) % MOD;
    }
    mobius(result);
    for (int i = 0; i < size; i++) {
        if (i) cout << ' ';
        long long x = result[i] % MOD;
        if (x < 0) x += MOD;
        cout << x;
    }
    cout << '\n';
    return 0;
}
