// problem: https://judge.yosupo.jp/problem/binomial_coefficient_prime_mod
#include "algorithm_library/cpp-from-py/math/modComb.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int T;
    long long mod;
    cin >> T >> mod;
    vector<pair<int, int>> queries(T);
    int max_n = 0;
    for (int i = 0; i < T; i++) {
        cin >> queries[i].first >> queries[i].second;
        max_n = max(max_n, queries[i].first);
    }
    Comb comb(max_n, mod);
    for (auto [n, k] : queries) {
        cout << comb.C(n, k) << '\n';
    }
    return 0;
}
