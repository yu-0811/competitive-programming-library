// problem: https://judge.yosupo.jp/problem/unionfind_with_potential
#include "algorithm_library/cpp-from-py/graph/PotentialUnionFind.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    PotentialUnionFind uf(N);
    for (int i = 0; i < Q; i++) {
        int t, u, v;
        cin >> t >> u >> v;
        // Library Checker asks for a[u] - a[v]; dist(x, y) returns a[y] - a[x].
        long long distance = uf.dist(v, u);
        if (t == 0) {
            long long x;
            cin >> x;
            if (distance == uf.inf) {
                uf.union_(v, u, x);
                cout << 1 << '\n';
            } else {
                long long d = distance % MOD;
                if (d < 0) d += MOD;
                cout << (d == x ? 1 : 0) << '\n';
            }
        } else {
            if (distance == uf.inf) {
                cout << -1 << '\n';
            } else {
                long long d = distance % MOD;
                if (d < 0) d += MOD;
                cout << d << '\n';
            }
        }
    }
    return 0;
}
