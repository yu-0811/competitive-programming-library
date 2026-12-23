#include <bits/stdc++.h>
using namespace std;

// (x[i] == f) または (x[j] == g)。解がなければ nullopt。
optional<vector<bool>> two_sat(int n, const vector<tuple<int, bool, int, bool>>& clause) {
    int N = 2 * n;
    vector<int> start(N + 1, 0);
    for (auto [i, f, j, g] : clause) {
        ++start[(2 * i + f) ^ 1];
        ++start[(2 * j + g) ^ 1];
    }
    for (int i = 0; i < N; ++i) start[i + 1] += start[i];
    vector<int> to(start[N]);
    for (auto [i, f, j, g] : clause) {
        int a = 2 * i + f, b = 2 * j + g;
        to[--start[a ^ 1]] = b;
        to[--start[b ^ 1]] = a;
    }
    // 反復 DFS で強連結成分を直接求め、矛盾を見つけ次第打ち切る。
    vector<int> pos(N, -1), active, roots, st;
    active.reserve(N);
    roots.reserve(N);
    st.reserve(N);
    int comp = N;
    for (int r = 0; r < N; ++r) {
        if (pos[r] != -1) continue;
        if (start[r] == start[r + 1]) {
            pos[r] = comp++;
            continue;
        }
        st.push_back(r);
        while (!st.empty()) {
            int v = st.back();
            st.pop_back();
            if (v < 0) {
                v = ~v;
                if (roots.back() != pos[v]) continue;
                int i = roots.back();
                roots.pop_back();
                while ((int)active.size() > i) {
                    int u = active.back();
                    active.pop_back();
                    pos[u] = comp;
                    if (pos[u ^ 1] == comp) return nullopt;
                }
                ++comp;
            } else if (pos[v] < 0) {
                pos[v] = (int)active.size();
                active.push_back(v);
                roots.push_back(pos[v]);
                st.push_back(~v);
                for (int e = start[v]; e < start[v + 1]; ++e) {
                    int u = to[e];
                    if (pos[u] < N) st.push_back(u);
                }
            } else if (pos[v] < N) {
                while (roots.back() > pos[v]) roots.pop_back();
            }
        }
    }
    vector<bool> ans(n);
    for (int i = 0; i < n; ++i) ans[i] = pos[2 * i] > pos[2 * i + 1];
    return ans;
}
