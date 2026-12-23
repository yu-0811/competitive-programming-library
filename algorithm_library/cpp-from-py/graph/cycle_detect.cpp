#include <bits/stdc++.h>
using namespace std;

// 無向グラフの閉路を頂点列・辺 ID 列で返す。自己ループ、多重辺に対応。
pair<vector<int>, vector<int>> cycle_detect(int n, const vector<pair<int, int>>& edges) {
    vector<vector<pair<int, int>>> g(n);
    for (int i = 0; i < (int)edges.size(); i++) {
        auto [u, v] = edges[i];
        g[u].emplace_back(v, i);
        g[v].emplace_back(u, i);
    }
    vector<int> pos(n, -1);
    for (int r = 0; r < n; r++) {
        if (pos[r] != -1) continue;
        vector<int> vs{r}, es{-1};
        pos[r] = 0;
        while (!vs.empty()) {
            int v = vs.back();
            if (g[v].empty()) {
                pos[v] = -2;
                vs.pop_back();
                es.pop_back();
                continue;
            }
            auto [u, i] = g[v].back();
            g[v].pop_back();
            if (i == es.back()) continue;
            if (pos[u] >= 0) {
                es.push_back(i);
                return {vector<int>(vs.begin() + pos[u], vs.end()),
                        vector<int>(es.begin() + pos[u] + 1, es.end())};
            }
            if (pos[u] == -1) {
                pos[u] = vs.size();
                vs.push_back(u);
                es.push_back(i);
            }
        }
    }
    return {};
}
