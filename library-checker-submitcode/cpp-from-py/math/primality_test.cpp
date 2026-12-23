// problem: https://judge.yosupo.jp/problem/primality_test
#include "algorithm_library/cpp-from-py/math/factorization.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int Q;
    cin >> Q;
    for (int i = 0; i < Q; i++) {
        long long n;
        cin >> n;
        bool prime = n < 1024 ? is_prime(n) : is_prime64((uint64_t)n);
        cout << (prime ? "Yes\n" : "No\n");
    }
    return 0;
}
