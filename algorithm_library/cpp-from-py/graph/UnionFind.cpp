#include <bits/stdc++.h>
using namespace std;

struct UnionFind {
    int n;
    int component_count;
    vector<int> p;

    UnionFind(int n_) : n(n_), component_count(n), p(n, -1) {}

    int root(int x) {
        int r = x;
        while (p[r] >= 0)
            r = p[r];
        while (x != r) {
            int next = p[x];
            p[x] = r;
            x = next;
        }
        return r;
    }

    int union_(int x, int y) {
        x = root(x);
        y = root(y);
        if (x == y) return x;
        if (p[x] > p[y]) swap(x, y);
        p[x] += p[y];
        p[y] = x;
        --component_count;
        return x;
    }

    int size(int x) { return -p[root(x)]; }
    bool isSame(int x, int y) { return root(x) == root(y); }
    vector<int> members(int x) {
        int r = root(x);
        vector<int> res;
        for (int i = 0; i < n; i++)
            if (root(i) == r) res.push_back(i);
        return res;
    }
    vector<int> roots() const {
        vector<int> res;
        for (int i = 0; i < n; i++)
            if (p[i] < 0) res.push_back(i);
        return res;
    }
    int group_count() const { return component_count; }
    vector<vector<int>> all_group_members() {
        vector<int> index(n, -1);
        vector<vector<int>> res;
        for (int i = 0; i < n; i++) {
            int r = root(i);
            if (index[r] < 0) {
                index[r] = res.size();
                res.emplace_back();
            }
            res[index[r]].push_back(i);
        }
        return res;
    }
};
