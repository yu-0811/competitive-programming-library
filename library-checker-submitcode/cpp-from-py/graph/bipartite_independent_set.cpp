// problem: https://judge.yosupo.jp/problem/bipartite_independent_set
#include "algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int l, r, m;
    cin >> l >> r >> m;
    vector<vector<int>> g(l);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        g[a].push_back(b);
    }

    auto match_l = hopcroft_karp(g, r);
    vector<int> match_r(r, -1);
    for (int u = 0; u < l; u++) {
        if (match_l[u] >= 0) match_r[match_l[u]] = u;
    }

    vector<char> vis_l(l, 0), vis_r(r, 0);
    vector<int> st;
    for (int u = 0; u < l; u++) {
        if (match_l[u] == -1) {
            vis_l[u] = 1;
            st.push_back(u);
        }
    }

    while (!st.empty()) {
        int u = st.back();
        st.pop_back();
        for (int v : g[u]) {
            if (!vis_r[v]) {
                vis_r[v] = 1;
                int nu = match_r[v];
                if (nu != -1 && !vis_l[nu]) {
                    vis_l[nu] = 1;
                    st.push_back(nu);
                }
            }
        }
    }

    vector<int> ans;
    ans.reserve(l + r);
    for (int u = 0; u < l; u++) {
        if (vis_l[u]) ans.push_back(u);
    }
    for (int v = 0; v < r; v++) {
        if (!vis_r[v]) ans.push_back(l + v);
    }
    cout << ans.size() << '\n';
    for (int i = 0; i < (int)ans.size(); i++) {
        if (i) cout << ' ';
        cout << ans[i];
    }
    cout << '\n';
    return 0;
}
