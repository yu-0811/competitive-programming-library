// problem: https://judge.yosupo.jp/problem/two_sat
#include "algorithm_library/cpp-from-py/techniques/2-SAT.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string p, cnf;
    int n, m;
    cin >> p >> cnf >> n >> m;
    vector<tuple<int, bool, int, bool>> clauses;
    clauses.reserve(m);
    for (int i = 0; i < m; i++) {
        int a, b, zero;
        cin >> a >> b >> zero;
        clauses.emplace_back(abs(a) - 1, a > 0, abs(b) - 1, b > 0);
    }
    auto answer = two_sat(n, clauses);
    if (!answer) {
        cout << "s UNSATISFIABLE\n";
    } else {
        cout << "s SATISFIABLE\nv";
        for (int i = 0; i < n; i++) {
            cout << ' ' << ((*answer)[i] ? (i + 1) : -(i + 1));
        }
        cout << " 0\n";
    }
    return 0;
}
