#include <bits/stdc++.h>
using namespace std;

// 出次数がすべて 1 の有向グラフの閉路を O(n) で列挙。始点は末尾に重ねない。
vector<vector<int>> functional_graph_cycles(const vector<vector<int>>& g) {
    vector<int> seen(g.size(), -1);
    vector<vector<int>> cycles;
    for (int s = 0; s < (int)g.size(); s++) {
        if (seen[s] >= 0) continue;
        int v = s;
        while (seen[v] < 0) {
            seen[v] = s;
            v = g[v][0];
        }
        if (seen[v] != s) continue;
        auto& cycle = cycles.emplace_back();
        int u = v;
        do {
            cycle.push_back(u);
            u = g[u][0];
        } while (u != v);
    }
    return cycles;
}
