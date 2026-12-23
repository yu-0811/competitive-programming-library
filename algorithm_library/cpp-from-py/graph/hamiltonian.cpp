#include <bits/stdc++.h>
using namespace std;

// トーナメントのハミルトン路。各頂点を出辺の先が最初に現れる位置に挿入。
vector<int> hamiltonian_path(const vector<vector<int>>& g) {
    vector<int> path, mark(g.size(), -1);
    for (int v = 0; v < (int)g.size(); ++v) {
        for (int u : g[v])
            mark[u] = v;
        auto it = find_if(path.begin(), path.end(), [&](int u) { return mark[u] == v; });
        path.insert(it, v);
    }
    return path;
}
