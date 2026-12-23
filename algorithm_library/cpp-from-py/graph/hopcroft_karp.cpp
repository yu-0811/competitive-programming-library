#include <bits/stdc++.h>
using namespace std;

// 右頂点の番号は [0,m)。左頂点ごとの相手を返す。未マッチは -1。
vector<int> hopcroft_karp(const vector<vector<int>>& g, int m) {
    int n = (int)g.size();
    vector<int> left(n, -1), right(m, -1);
    vector<int> fhead(n + 1, 0), rhead(m + 1, 0);
    for (int u = 0; u < n; ++u) {
        fhead[u + 1] = fhead[u] + (int)g[u].size();
        for (int v : g[u]) {
            ++rhead[v + 1];
            if (left[u] < 0 && right[v] < 0) {
                left[u] = v;
                right[v] = u;
            }
        }
    }
    int E = fhead[n];
    if (!E) return left;
    vector<int> fto(E);
    for (int u = 0; u < n; ++u)
        copy(g[u].begin(), g[u].end(), fto.begin() + fhead[u]);
    for (int v = 0; v < m; ++v) rhead[v + 1] += rhead[v];
    vector<int> rto(E), ptr(rhead.begin(), rhead.end() - 1);
    for (int u = 0; u < n; ++u)
        for (int e = fhead[u]; e < fhead[u + 1]; ++e)
            rto[ptr[fto[e]]++] = u;

    vector<int> free_l, src_r;
    free_l.reserve(n);
    src_r.reserve(m);
    for (int u = 0; u < n; ++u)
        if (left[u] < 0 && fhead[u] < fhead[u + 1]) free_l.push_back(u);
    for (int v = 0; v < m; ++v)
        if (right[v] < 0 && rhead[v] < rhead[v + 1]) src_r.push_back(v);

    vector<int> dist(n), it(n), que(m), nxt_que(m), path_u(n + 1);
    while (!free_l.empty() && !src_r.empty()) {
        fill(dist.begin(), dist.end(), -1);
        int qn = 0;
        for (int v : src_r)
            if (right[v] < 0) que[qn++] = v;
        src_r.assign(que.begin(), que.begin() + qn);
        if (!qn) break;

        // 未マッチ右頂点から逆向き BFS で、右側の空きへ届く左頂点にだけ距離を振る。
        int d = 1;
        bool reached = false;
        while (qn > 0) {
            int nn = 0;
            for (int qi = 0; qi < qn; ++qi) {
                int v = que[qi];
                for (int e = rhead[v]; e < rhead[v + 1]; ++e) {
                    int u = rto[e];
                    if (dist[u] < 0) {
                        dist[u] = d;
                        int w = left[u];
                        if (w >= 0)
                            nxt_que[nn++] = w;
                        else
                            reached = true;
                    }
                }
            }
            que.swap(nxt_que);
            qn = nn;
            ++d;
        }
        if (!reached) break;

        copy(fhead.begin(), fhead.begin() + n, it.begin());
        int next_free = 0;
        for (int s : free_l) {
            if (dist[s] <= 0) continue;
            int sp = 0;
            path_u[0] = s;
            bool augmented = false;
            while (sp >= 0) {
                int u = path_u[sp];
                int want = dist[u] - 1;
                int e = it[u], end_e = fhead[u + 1];
                bool pushed = false;
                while (e < end_e) {
                    int v = fto[e++];
                    int w = right[v];
                    if (w < 0) {
                        if (want == 0) {
                            it[u] = e;
                            int cur_v = v;
                            for (int i = sp; i >= 0; --i) {
                                int x = path_u[i];
                                right[cur_v] = x;
                                swap(cur_v, left[x]);
                            }
                            augmented = true;
                            sp = -1;
                            pushed = true;
                            break;
                        }
                    } else if (dist[w] == want) {
                        it[u] = e;
                        path_u[++sp] = w;
                        pushed = true;
                        break;
                    }
                }
                if (!pushed) {
                    it[u] = end_e;
                    dist[u] = -1;
                    --sp;
                }
            }
            if (!augmented) free_l[next_free++] = s;
        }
        free_l.resize(next_free);
    }
    return left;
}
