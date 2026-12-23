#include <bits/stdc++.h>
using namespace std;

struct maxflow_edge {
    int to, rev_idx;
    long long cap;
};
// Dinic 法。深いパスでも再帰を使わない。
struct maximum_flow {
    int N;
    vector<vector<maxflow_edge>> G;
    vector<int> level, it;
    explicit maximum_flow(int n) : N(n), G(n + 1), level(n + 1), it(n + 1) {}
    void add_edge(int a, int b, long long c) {
        int i = G[a].size(), j = G[b].size();
        G[a].push_back({b, j + (a == b), c});
        G[b].push_back({a, i, 0});
    }
    long long dfs(int v, int goal, long long f) {
        vector<int> path{v};
        vector<long long> limit{f};
        while (!path.empty()) {
            v = path.back();
            if (v == goal) {
                long long flow = limit.back();
                path.pop_back();
                for (int x : path) {
                    auto& e = G[x][it[x]];
                    e.cap -= flow;
                    G[e.to][e.rev_idx].cap += flow;
                }
                return flow;
            }
            int& i = it[v];
            while (i < (int)G[v].size() && (!G[v][i].cap || level[G[v][i].to] != level[v] + 1))
                ++i;
            if (i == (int)G[v].size()) {
                level[v] = -1;
                path.pop_back();
                limit.pop_back();
                if (!path.empty()) ++it[path.back()];
            } else {
                auto& e = G[v][i];
                path.push_back(e.to);
                limit.push_back(min(limit.back(), e.cap));
            }
        }
        return 0;
    }
    long long maxflow(int start, int goal) {
        assert(start != goal);
        long long total = 0;
        while (true) {
            fill(level.begin(), level.end(), -1);
            level[start] = 0;
            vector<int> q{start};
            for (int i = 0; i < (int)q.size() && level[goal] < 0; i++) {
                int v = q[i];
                for (auto& e : G[v])
                    if (e.cap > 0 && level[e.to] < 0) {
                        level[e.to] = level[v] + 1;
                        q.push_back(e.to);
                    }
            }
            if (level[goal] < 0) return total;
            fill(it.begin(), it.end(), 0);
            while (long long flow = dfs(start, goal, LLONG_MAX))
                total += flow;
        }
    }
};
