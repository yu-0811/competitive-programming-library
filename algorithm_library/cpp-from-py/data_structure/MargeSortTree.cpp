#include <bits/stdc++.h>
using namespace std;

template <class T> auto range_frequency(const vector<T>& data) {
    unordered_map<T, vector<int>> pos;
    for (int i = 0; i < (int)data.size(); i++)
        pos[data[i]].push_back(i);
    return [pos = move(pos)](int l, int r, const T& x) -> int {
        auto it = pos.find(x);
        if (it == pos.end()) return 0;
        const auto& a = it->second;
        return lower_bound(a.begin(), a.end(), r) - lower_bound(a.begin(), a.end(), l);
    };
}

// 親の先頭 k 要素に含まれる左の子の要素数を保持し、二分探索を根だけで行う。
template <class T> struct MergeSortTree {
    int size = 1;
    vector<vector<T>> tree;
    vector<vector<int>> link;
    explicit MergeSortTree(const vector<T>& a) {
        while (size < (int)a.size())
            size *= 2;
        tree.resize(2 * size);
        link.resize(size);
        for (int i = 0; i < (int)a.size(); i++)
            tree[size + i] = {a[i]};
        for (int i = size - 1; i; i--) {
            auto &l = tree[i * 2], &r = tree[i * 2 + 1];
            tree[i].reserve(l.size() + r.size());
            link[i].reserve(l.size() + r.size() + 1);
            link[i].push_back(0);
            int x = 0, y = 0;
            while (x < (int)l.size() || y < (int)r.size()) {
                if (y == (int)r.size() || (x < (int)l.size() && !(r[y] < l[x])))
                    tree[i].push_back(l[x++]);
                else
                    tree[i].push_back(r[y++]);
                link[i].push_back(x);
            }
        }
    }
    int prefix(int r, int k) const {
        if (r == size) return k;
        int ans = 0, v = 1;
        for (int w = size / 2; w && k; w /= 2) {
            int left = link[v][k];
            v *= 2;
            if (r & w) {
                ans += left;
                k -= left;
                v++;
            } else
                k = left;
        }
        return ans;
    }
    int query_leq(int l, int r, const T& x) const {
        if (l >= r) return 0;
        const auto& a = tree[1];
        int k = upper_bound(a.begin(), a.end(), x) - a.begin();
        return prefix(r, k) - prefix(l, k);
    }
    int query_range(int l, int r, const T& a, const T& b) const {
        if (l >= r || !(a < b)) return 0;
        const auto& v = tree[1];
        int lo = lower_bound(v.begin(), v.end(), a) - v.begin(),
            hi = lower_bound(v.begin(), v.end(), b) - v.begin();
        return prefix(r, hi) - prefix(l, hi) - prefix(r, lo) + prefix(l, lo);
    }
};
