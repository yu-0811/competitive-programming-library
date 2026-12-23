// problem: https://judge.yosupo.jp/problem/enumerate_primes
#include "algorithm_library/cpp-from-py/math/factorization.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, A, B;
    cin >> N >> A >> B;
    vector<int> primes;
    // 最小素因数表は N 以下の整数をすべて持つ。大きいケースは奇数だけの篩を使う。
    if (N <= 1000000) {
        auto factors = init_factorization(N);
        for (int i = 2; i <= N; i++) {
            if (factors[i] == i) primes.push_back(i);
        }
    } else {
        primes = res_primeList(N);
    }
    vector<int> selected;
    for (int i = B; i < (int)primes.size(); i += A) {
        selected.push_back(primes[i]);
    }
    cout << primes.size() << ' ' << selected.size() << '\n';
    for (int i = 0; i < (int)selected.size(); i++) {
        if (i) cout << ' ';
        cout << selected[i];
    }
    cout << '\n';
    return 0;
}
