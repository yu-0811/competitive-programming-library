// problem: https://judge.yosupo.jp/problem/cycle_detection_undirected
#include "algorithm_library/cpp-from-py/graph/cycle_detect.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, M;
    cin >> N >> M;
    vector<pair<int, int>> edges(M);
    for (int i = 0; i < M; i++) {
        cin >> edges[i].first >> edges[i].second;
    }
    auto [vertices, edge_ids] = cycle_detect(N, edges);
    if (vertices.empty()) {
        cout << -1 << '\n';
        return 0;
    }
    cout << vertices.size() << '\n';
    for (int i = 0; i < (int)vertices.size(); i++) {
        if (i) cout << ' ';
        cout << vertices[i];
    }
    cout << '\n';
    for (int i = 0; i < (int)edge_ids.size(); i++) {
        if (i) cout << ' ';
        cout << edge_ids[i];
    }
    cout << '\n';
    return 0;
}
