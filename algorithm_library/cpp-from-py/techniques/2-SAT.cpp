#include "../graph/SCC.cpp"
// (x[i] == f) または (x[j] == g)。解がなければ nullopt。
optional<vector<bool>> two_sat(int n, const vector<tuple<int, bool, int, bool>>& clause) {
    vector<pair<int, int>> edges;
    edges.reserve(2 * clause.size());
    for (auto [i, f, j, g] : clause) {
        int a = 2 * i + f, b = 2 * j + g;
        edges.emplace_back(a ^ 1, b);
        edges.emplace_back(b ^ 1, a);
    }
    auto groups = scc_dag(2 * n, edges).first;
    vector<int> id(2 * n);
    for (int i = 0; i < (int)groups.size(); ++i)
        for (int v : groups[i])
            id[v] = i;
    vector<bool> ans(n);
    for (int i = 0; i < n; ++i) {
        if (id[2 * i] == id[2 * i + 1]) return nullopt;
        ans[i] = id[2 * i] < id[2 * i + 1];
    }
    return ans;
}
