// problem: https://judge.yosupo.jp/problem/vertex_add_path_sum
#include "algorithm_library/cpp-from-py/graph/EulerTour.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<long long> values(N);
    for (int i = 0; i < N; i++) {
        cin >> values[i];
    }
    EulerTour tree(N);
    for (int i = 0; i < N - 1; i++) {
        int u, v;
        cin >> u >> v;
        tree.add_edge(u, v, -(values[u] + values[v]));
    }
    int root = N - 1;
    tree.build(root);
    auto& bit = tree.fen;
    for (int i = 0; i < Q; i++) {
        int t, u;
        long long v;
        cin >> t >> u >> v;
        if (t == 0) {
            values[u] += v;
            if (u == root) {
                if (N > 1) bit.add(1, -v);
            } else {
                int l = tree._in[u], r = tree._out[u] + 1;
                bit.add(l, -v);
                bit.add(l + 1, -v);
                bit.add(r, 2 * v);
            }
        } else {
            int w = (int)v;
            cout << (-tree.get_distance(u, w) + values[u] + values[w]) / 2 << '\n';
        }
    }
    return 0;
}
