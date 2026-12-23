// problem: https://judge.yosupo.jp/problem/lca
#include "algorithm_library/cpp-from-py/graph/EulerTour.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    EulerTour tree(N);
    for (int v = 1; v < N; v++) {
        int p;
        cin >> p;
        tree.add_edge(p, v, 1);
    }
    tree.build(0, true, false);
    for (int i = 0; i < Q; i++) {
        int u, v;
        cin >> u >> v;
        cout << tree.lca(u, v) << '\n';
    }
    return 0;
}
