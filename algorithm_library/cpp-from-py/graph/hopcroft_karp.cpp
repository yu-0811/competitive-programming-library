#include <bits/stdc++.h>
using namespace std;

// 右頂点の番号は [0,m)。左頂点ごとの相手を返す。未マッチは -1。
vector<int> hopcroft_karp(const vector<vector<int>>& g, int m) {
    int n = g.size();
    vector<int> left(n, -1), right(m, -1), dist(n), it(n), que, path;
    while (true) {
        que.clear();
        fill(dist.begin(), dist.end(), -1);
        fill(it.begin(), it.end(), 0);
        for (int u = 0; u < n; u++)
            if (left[u] < 0) {
                dist[u] = 0;
                que.push_back(u);
            }
        int limit = n + 1;
        for (int i = 0; i < (int)que.size(); ++i) {
            int u = que[i];
            if (dist[u] >= limit) break;
            for (int v : g[u]) {
                int w = right[v];
                if (w < 0)
                    limit = dist[u] + 1;
                else if (dist[w] < 0) {
                    dist[w] = dist[u] + 1;
                    que.push_back(w);
                }
            }
        }
        if (limit > n) return left;
        // 最短増加路を反復 DFS で探し、終点から順にマッチを反転する。
        for (int s = 0; s < n; s++)
            if (left[s] < 0) {
                path = {s};
                while (!path.empty()) {
                    int u = path.back();
                    if (it[u] == (int)g[u].size()) {
                        dist[u] = -1;
                        path.pop_back();
                        continue;
                    }
                    int v = g[u][it[u]++], w = right[v];
                    if (w < 0) {
                        if (dist[u] + 1 != limit) continue;
                        while (!path.empty()) {
                            int x = path.back();
                            path.pop_back();
                            right[v] = x;
                            swap(v, left[x]);
                        }
                    } else if (dist[w] == dist[u] + 1 && dist[w] < limit)
                        path.push_back(w);
                }
            }
    }
}
