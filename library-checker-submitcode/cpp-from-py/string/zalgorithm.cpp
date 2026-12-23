// problem: https://judge.yosupo.jp/problem/zalgorithm
#include "algorithm_library/cpp-from-py/string/Z_algo.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string S;
    cin >> S;
    auto res = z_algo(S);
    for (int i = 0; i < (int)res.size(); i++) {
        if (i) cout << ' ';
        cout << res[i];
    }
    cout << '\n';
    return 0;
}
