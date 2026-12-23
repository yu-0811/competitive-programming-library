#include "CSR.cpp"
#ifndef CPP_FROM_PY_SCC
#define CPP_FROM_PY_SCC
// 反復 DFS。pos は探索中なら active での位置、確定したら n 以上の成分番号。
pair<vector<vector<int>>, vector<vector<int>>> scc_dag(int n, const vector<pair<int, int>>& edges) {
    auto [start, to] = csr(n, edges);
    vector<int> pos(n, -1), active, roots, st;
    vector<vector<int>> groups;
    for (int r = 0; r < n; r++) {
        if (pos[r] != -1) continue;
        st.push_back(r);
        while (!st.empty()) {
            int v = st.back();
            st.pop_back();
            if (v < 0) {
                v = ~v;
                if (roots.back() != pos[v]) continue;
                int i = roots.back();
                roots.pop_back();
                groups.emplace_back(active.begin() + i, active.end());
                active.resize(i);
                for (int u : groups.back())
                    pos[u] = n + groups.size() - 1;
            } else if (pos[v] < 0) {
                pos[v] = active.size();
                active.push_back(v);
                roots.push_back(pos[v]);
                st.push_back(~v);
                st.insert(st.end(), to.begin() + start[v], to.begin() + start[v + 1]);
            } else {
                while (roots.back() > pos[v])
                    roots.pop_back();
            }
        }
    }
    reverse(groups.begin(), groups.end());
    vector<vector<int>> dag(groups.size());
    int last = n + int(groups.size()) - 1;
    for (auto [u, v] : edges)
        if (pos[u] != pos[v]) dag[last - pos[u]].push_back(last - pos[v]);
    return {move(groups), move(dag)};
}
#endif
