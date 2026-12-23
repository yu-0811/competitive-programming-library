// problem: https://judge.yosupo.jp/problem/enumerate_primes
#include "algorithm_library/cpp-from-py/math/factorization.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, A, B;
    cin >> N >> A >> B;
    vector<int> primes;
    int count = 0;
    // bool の表を返す版は小さいケース、奇数だけの篩は大きいケースに使う。
    if (N <= 1000000) {
        auto [p, isprime] = eratosthenes(N);
        primes = move(p);
        for (bool flag : isprime) {
            if (flag) count++;
        }
    } else {
        primes = res_primeList(N);
        count = (int)primes.size();
    }
    vector<int> selected;
    for (int i = B; i < (int)primes.size(); i += A) {
        selected.push_back(primes[i]);
    }
    cout << count << ' ' << selected.size() << '\n';
    for (int i = 0; i < (int)selected.size(); i++) {
        if (i) cout << ' ';
        cout << selected[i];
    }
    cout << '\n';
    return 0;
}
