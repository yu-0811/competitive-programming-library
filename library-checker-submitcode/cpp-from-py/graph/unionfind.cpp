// problem: https://judge.yosupo.jp/problem/unionfind
#include "algorithm_library/cpp-from-py/graph/UnionFind.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    UnionFind uf(N);
    for (int i = 0; i < Q; i++) {
        int t, u, v;
        cin >> t >> u >> v;
        if (t == 0) {
            uf.union_(u, v);
        } else {
            cout << (uf.isSame(u, v) ? 1 : 0) << '\n';
        }
    }
    return 0;
}
