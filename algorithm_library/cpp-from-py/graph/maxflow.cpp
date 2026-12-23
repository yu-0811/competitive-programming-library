#include <bits/stdc++.h>
using namespace std;

struct maxflow_edge {
    int to, rev_idx;
    long long cap;
};
// Dinic 法。CSR と非再帰マルチパス DFS でブロッキングフローをまとめて流す。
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
    long long maxflow(int start, int goal) {
        assert(start != goal);
        int n = N + 1;
        vector<int> head(n + 1, 0);
        for (int u = 0; u < n; ++u) head[u + 1] = head[u] + (int)G[u].size();
        int m = head[n];
        vector<int> to(m), rev(m);
        vector<long long> cap(m);
        for (int u = 0; u < n; ++u) {
            int base = head[u];
            for (int j = 0; j < (int)G[u].size(); ++j) {
                const auto& e = G[u][j];
                to[base + j] = e.to;
                cap[base + j] = e.cap;
                rev[base + j] = head[e.to] + e.rev_idx;
            }
        }

        long long total = 0;
        vector<int> que(n), st_v(n + 1), st_e(n + 1);
        vector<long long> st_lim(n + 1), st_pushed(n + 1);

        while (true) {
            // start から BFS して層化し、goal に到達したら探索を打ち切る。
            fill(level.begin(), level.end(), -1);
            level[start] = 0;
            int qh = 0, qt = 0;
            que[qt++] = start;
            while (qh < qt) {
                int v = que[qh++];
                int lv = level[v] + 1;
                for (int e = head[v]; e < head[v + 1]; ++e) {
                    if (cap[e] > 0) {
                        int u = to[e];
                        if (level[u] < 0) {
                            level[u] = lv;
                            if (u == goal) break;
                            que[qt++] = u;
                        }
                    }
                }
                if (level[goal] >= 0) break;
            }
            if (level[goal] < 0) break;

            // goal から start へ逆向き非再帰マルチパス DFS でブロッキングフローを流す。
            copy(head.begin(), head.begin() + n, it.begin());
            int sp = 0;
            st_v[0] = goal;
            st_lim[0] = LLONG_MAX;
            st_pushed[0] = 0;
            while (sp >= 0) {
                int v = st_v[sp];
                if (v == start) {
                    long long f = st_lim[sp];
                    --sp;
                    int e = st_e[sp], re = rev[e];
                    cap[re] -= f;
                    cap[e] += f;
                    st_pushed[sp] += f;
                    if (cap[re] == 0) it[st_v[sp]] = e + 1;
                    continue;
                }
                long long rem = st_lim[sp] - st_pushed[sp];
                if (rem == 0) {
                    long long f = st_pushed[sp];
                    --sp;
                    if (sp >= 0) {
                        int e = st_e[sp], re = rev[e];
                        cap[re] -= f;
                        cap[e] += f;
                        st_pushed[sp] += f;
                        if (cap[re] == 0) it[st_v[sp]] = e + 1;
                    }
                    continue;
                }
                int e = it[v], end_e = head[v + 1], lv = level[v] - 1;
                while (e < end_e && (level[to[e]] != lv || cap[rev[e]] == 0)) ++e;
                if (e < end_e) {
                    it[v] = e;
                    st_e[sp] = e;
                    ++sp;
                    st_v[sp] = to[e];
                    st_lim[sp] = min(rem, cap[rev[e]]);
                    st_pushed[sp] = 0;
                } else {
                    it[v] = end_e;
                    level[v] = n;
                    long long f = st_pushed[sp];
                    --sp;
                    if (sp >= 0) {
                        int pe = st_e[sp], re = rev[pe];
                        if (f > 0) {
                            cap[re] -= f;
                            cap[pe] += f;
                            st_pushed[sp] += f;
                        }
                        it[st_v[sp]] = pe + 1;
                    }
                }
            }
            total += st_pushed[0];
        }

        for (int u = 0; u < n; ++u) {
            int base = head[u];
            for (int j = 0; j < (int)G[u].size(); ++j) G[u][j].cap = cap[base + j];
        }
        return total;
    }
};
