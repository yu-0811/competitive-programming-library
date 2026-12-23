#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> doubling(const vector<int>& nxt, unsigned long long max_steps) {
    vector<vector<int>> dp{nxt};
    for (max_steps >>= 1; max_steps; max_steps >>= 1) {
        const auto& prev = dp.back();
        vector<int> row;
        row.reserve(nxt.size());
        for (int u : prev)
            row.push_back(prev[u]);
        dp.push_back(move(row));
    }
    return dp;
}
int query(const vector<vector<int>>& dp, int j, unsigned long long k) {
    for (; k; k &= k - 1)
        j = dp[__builtin_ctzll(k)][j];
    return j;
}
