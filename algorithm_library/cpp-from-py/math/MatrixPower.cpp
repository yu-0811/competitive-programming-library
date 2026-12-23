#include <bits/stdc++.h>
using namespace std;

using Matrix = vector<vector<long long>>;
// 行ベクトルと長方形行列の積。4 行ずつまとめて剰余を取る。
vector<long long> vec_mul(const vector<long long>& v, const Matrix& m, long long mod) {
    assert(v.size() == m.size() && mod > 0);
    int n = m.empty() ? 0 : m[0].size();
    vector<long long> ans(n);
    for (int i = 0; i < (int)v.size();) {
        int end = min<int>(i + (mod <= INT_MAX ? 4 : 1), v.size());
        for (int j = 0; j < n; j++) {
            __int128_t x = ans[j];
            for (int k = i; k < end; k++)
                x += __int128_t(v[k]) * m[k][j];
            x %= mod;
            ans[j] = x < 0 ? x + mod : x;
        }
        i = end;
    }
    return ans;
}
Matrix mat_mul(const Matrix& a, const Matrix& b, long long mod) {
    Matrix c;
    c.reserve(a.size());
    for (auto& row : a)
        c.push_back(vec_mul(row, b, mod));
    return c;
}
Matrix mat_pow(Matrix m, unsigned long long k, long long mod) {
    Matrix res;
    if (!k) {
        res.assign(m.size(), vector<long long>(m.size()));
        for (size_t i = 0; i < m.size(); i++)
            res[i][i] = 1 % mod;
        return res;
    }
    for (auto& row : m)
        for (auto& x : row) {
            x %= mod;
            if (x < 0) x += mod;
        }
    while (k) {
        if (k & 1) res = res.empty() ? m : mat_mul(m, res, mod);
        k >>= 1;
        if (k) m = mat_mul(m, m, mod);
    }
    return res;
}
