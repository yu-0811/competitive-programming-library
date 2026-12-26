// problem: https://judge.yosupo.jp/problem/jump_on_tree
#include "algorithm_library/cpp-from-py/graph/LCA.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<pair<int, int>> edges(N - 1);
    for (int i = 0; i < N - 1; i++) {
        cin >> edges[i].first >> edges[i].second;
    }
    LCA tree(N, edges);
    for (int i = 0; i < Q; i++) {
        int u, v, k;
        cin >> u >> v >> k;
        cout << tree.jump(u, v, k) << '\n';
    }
    return 0;
}
