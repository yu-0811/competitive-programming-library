#include <bits/stdc++.h>
using namespace std;

// 右下を含む閉区間に加算する。
struct imos {
    vector<vector<long long>> grid;
    imos(int h, int w) : grid(h, vector<long long>(w)) {}
    void add(int i, int j, int u, int v, long long x) {
        int h = grid.size(), w = grid[0].size();
        assert(0 <= i && i <= u && u < h && 0 <= j && j <= v && v < w);
        grid[i][j] += x;
        if (++u < h) grid[u][j] -= x;
        if (++v < w) grid[i][v] -= x;
        if (u < h && v < w) grid[u][v] += x;
    }
    const vector<vector<long long>>& cross_accumulate() {
        for (int i = 0; i < (int)grid.size(); ++i) {
            long long total = 0;
            for (int j = 0; j < (int)grid[i].size(); ++j) {
                total += grid[i][j];
                grid[i][j] = total + (i ? grid[i - 1][j] : 0);
            }
        }
        return grid;
    }
};
