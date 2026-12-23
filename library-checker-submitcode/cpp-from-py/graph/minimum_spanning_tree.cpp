// problem: https://judge.yosupo.jp/problem/minimum_spanning_tree
#include "algorithm_library/cpp-from-py/graph/UnionFind.cpp"
#include "algorithm_library/cpp-from-py/techniques/TupleSort.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;
    vector<tuple<int, int, int, int>> edges;
    edges.reserve(m);
    for (int i = 0; i < m; i++) {
        int u, v, c;
        cin >> u >> v >> c;
        edges.emplace_back(c, u, v, i);
    }

    UnionFind uf(n);
    long long total = 0;
    vector<int> chosen;
    chosen.reserve(n - 1);
    for (const auto& [c, u, v, idx] : tuple_sort(edges, 1)) {
        if (!uf.isSame(u, v)) {
            uf.union_(u, v);
            total += c;
            chosen.push_back(idx);
            if ((int)chosen.size() == n - 1) break;
        }
    }

    cout << total << '\n';
    for (int i = 0; i < (int)chosen.size(); i++) {
        if (i) cout << ' ';
        cout << chosen[i];
    }
    cout << '\n';
    return 0;
}
