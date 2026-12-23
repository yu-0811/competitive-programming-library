#include <bits/stdc++.h>
using namespace std;

// 正方費用行列に対し最小費用と各行に割り当てた列番号を返す。O(n^3)。
pair<long long, vector<int>> hungarian(const vector<vector<long long>>& a) {
    int n = a.size();
    vector<__int128_t> v(n), dist(n);
    vector<int> p(n, -1), prev(n), ans(n);
    for (int j = 0; j < n; j++) {
        v[j] = a[0][j];
        for (auto& row : a)
            v[j] = min<__int128_t>(v[j], row[j]);
    }
    for (int s = 0; s < n; s++) {
        vector<bool> used(n);
        fill(prev.begin(), prev.end(), -1);
        for (int j = 0; j < n; j++)
            dist[j] = a[s][j] - v[j];
        int j = min_element(dist.begin(), dist.end()) - dist.begin();
        while (p[j] >= 0) {
            used[j] = true;
            auto& row = a[p[j]];
            auto shift = dist[j] - row[j] + v[j];
            int next = -1;
            for (int k = 0; k < n; k++)
                if (!used[k]) {
                    auto x = row[k] - v[k] + shift;
                    if (x < dist[k]) {
                        dist[k] = x;
                        prev[k] = j;
                    }
                    if (next < 0 || dist[k] < dist[next] || (dist[k] == dist[next] && p[k] < 0))
                        next = k;
                }
            j = next;
        }
        for (int k = 0; k < n; k++)
            if (dist[k] < dist[j]) v[k] += dist[k] - dist[j];
        while (prev[j] >= 0) {
            p[j] = p[prev[j]];
            j = prev[j];
        }
        p[j] = s;
    }
    long long cost = 0;
    for (int j = 0; j < n; j++) {
        ans[p[j]] = j;
        cost += a[p[j]][j];
    }
    return {cost, move(ans)};
}
