// problem: https://judge.yosupo.jp/problem/pow_of_matrix
#include "algorithm_library/cpp-from-py/math/MatrixPower.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    unsigned long long K;
    cin >> N >> K;
    Matrix A(N, vector<long long>(N));
    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++) cin >> A[i][j];
    auto result = mat_pow(move(A), K, MOD);
    for (const auto& row : result) {
        for (int j = 0; j < (int)row.size(); j++) {
            if (j) cout << ' ';
            cout << row[j];
        }
        cout << '\n';
    }
    return 0;
}
