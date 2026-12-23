// problem: https://judge.yosupo.jp/problem/scc
#include "algorithm_library/cpp-from-py/graph/SCC.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, M;
    cin >> N >> M;
    vector<pair<int, int>> edges(M);
    for (int i = 0; i < M; i++) {
        cin >> edges[i].first >> edges[i].second;
    }
    auto [groups, dag] = scc_dag(N, edges);
    cout << groups.size() << '\n';
    for (const auto& group : groups) {
        cout << group.size();
        for (int v : group) {
            cout << ' ' << v;
        }
        cout << '\n';
    }
    return 0;
}
