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
    Matrix result(N, vector<long long>(N, 0));
    for (int i = 0; i < N; i++) result[i][i] = 1;
    while (K) {
        if (K & 1) {
            Matrix nxt;
            nxt.reserve(N);
            for (const auto& row : result) nxt.push_back(vec_mul(row, A, MOD));
            result = move(nxt);
        }
        K >>= 1;
        if (K) {
            Matrix nxt;
            nxt.reserve(N);
            for (const auto& row : A) nxt.push_back(vec_mul(row, A, MOD));
            A = move(nxt);
        }
    }
    for (const auto& row : result) {
        for (int j = 0; j < (int)row.size(); j++) {
            if (j) cout << ' ';
            cout << row[j];
        }
        cout << '\n';
    }
    return 0;
}
