// problem: https://judge.yosupo.jp/problem/matrix_product
#include "algorithm_library/cpp-from-py/math/MatrixPower.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, M, K;
    cin >> N >> M >> K;
    Matrix A(N, vector<long long>(M));
    Matrix B(M, vector<long long>(K));
    for (int i = 0; i < N; i++)
        for (int j = 0; j < M; j++) cin >> A[i][j];
    for (int i = 0; i < M; i++)
        for (int j = 0; j < K; j++) cin >> B[i][j];
    auto result = mat_mul(A, B, MOD);
    for (const auto& row : result) {
        for (int j = 0; j < (int)row.size(); j++) {
            if (j) cout << ' ';
            cout << row[j];
        }
        cout << '\n';
    }
    return 0;
}
