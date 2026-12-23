#include <bits/stdc++.h>
using namespace std;

// 部分木 v は行きがけ順の [tin[v],tout[v])。
tuple<vector<int>, vector<int>, vector<int>> euler_tour(const vector<vector<int>>& g, int r = 0) {
    vector<int> tin(g.size(), -1), tout(g.size(), -1), ord, st{r};
    while (!st.empty()) {
        int v = st.back();
        st.pop_back();
        if (v < 0) {
            tout[~v] = ord.size();
            continue;
        }
        tin[v] = ord.size();
        ord.push_back(v);
        st.push_back(~v);
        for (int u : g[v])
            if (tin[u] < 0) st.push_back(u);
    }
    return {move(tin), move(tout), move(ord)};
}
