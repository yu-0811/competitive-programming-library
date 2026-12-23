// problem: https://judge.yosupo.jp/problem/binomial_coefficient_prime_mod
#include "algorithm_library/cpp-from-py/math/modComb.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    long long mod;
    cin >> T >> mod;
    vector<pair<int, int>> queries(T);
    int N = 0;
    for (int i = 0; i < T; i++) {
        cin >> queries[i].first >> queries[i].second;
        N = max(N, queries[i].first);
    }
    int limit = min(N, 64);
    Comb small(limit, mod);
    Comb table(N, mod);
    for (auto [n, k] : queries) {
        // 小さい k の版は O(k)。大きい k の公式ケースには階乗表を使う。
        if (k < 0 || k > n || min(k, n - k) <= limit) {
            cout << small.nCk(n, k) << '\n';
        } else {
            cout << table.H(n - k + 1, k) << '\n';
        }
    }
    return 0;
}
