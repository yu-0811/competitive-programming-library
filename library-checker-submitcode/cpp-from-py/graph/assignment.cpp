// problem: https://judge.yosupo.jp/problem/assignment
#include "algorithm_library/cpp-from-py/graph/hungarian.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<vector<long long>> a(n, vector<long long>(n));
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            cin >> a[i][j];
        }
    }
    auto [cost, p] = hungarian(a);
    cout << cost << '\n';
    for (int i = 0; i < n; i++) {
        if (i) cout << ' ';
        cout << p[i];
    }
    cout << '\n';
    return 0;
}
