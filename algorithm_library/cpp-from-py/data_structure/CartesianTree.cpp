#include <bits/stdc++.h>
using namespace std;

template <class T> struct CartesianTree {
    int root = -1;
    vector<int> left, right, parent;
    explicit CartesianTree(const vector<T>& a) : left(a.size(), -1), right(left), parent(left) {
        for (int i = 0; i < (int)a.size(); i++) {
            int p = i - 1;
            while (p >= 0 && a[p] > a[i]) {
                left[i] = p;
                p = parent[p];
            }
            if (left[i] >= 0) parent[left[i]] = i;
            if (p >= 0) {
                right[p] = i;
                parent[i] = p;
            } else
                root = i;
        }
    }
};
