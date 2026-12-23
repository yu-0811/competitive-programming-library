// problem: https://judge.yosupo.jp/problem/tree_path_composite_sum
#include "algorithm_library/cpp-from-py/graph/Rerooting.cpp"

constexpr long long MOD = 998244353;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;
    vector<long long> values(N);
    for (int i = 0; i < N; i++) {
        cin >> values[i];
    }
    using State = pair<long long, int>;
    using Edge = pair<long long, long long>;
    vector<vector<pair<int, Edge>>> g(N);
    for (int i = 0; i < N - 1; i++) {
        int u, v;
        long long b, c;
        cin >> u >> v >> b >> c;
        g[u].push_back({v, {b, c}});
        g[v].push_back({u, {b, c}});
    }

    auto merge = [](State a, State b) -> State {
        long long s = a.first + b.first;
        if (s >= MOD) s -= MOD;
        return {s, a.second + b.second};
    };
    auto add_vertex = [&](State x, int v) -> State {
        long long s = x.first + values[v];
        if (s >= MOD) s -= MOD;
        return {s, x.second + 1};
    };
    auto add_edge = [](State x, Edge weight) -> State {
        return {(weight.first * x.first + weight.second * x.second) % MOD, x.second};
    };

    auto ans = rerooting<false>(g, State{0, 0}, merge, add_vertex, add_edge);
    for (int i = 0; i < N; i++) {
        if (i) cout << ' ';
        cout << ans[i].first;
    }
    cout << '\n';
    return 0;
}
