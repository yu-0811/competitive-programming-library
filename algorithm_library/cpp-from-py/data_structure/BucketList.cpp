#include <bits/stdc++.h>
using namespace std;

template <class T = long long> struct BucketList {
    vector<vector<T>> buckets;
    int n = 0;
    explicit BucketList(const vector<T>& a = {}) : n(a.size()) {
        int k = ceil(sqrt(n / 16.0));
        for (int i = 0; i < k; i++)
            buckets.emplace_back(a.begin() + 1LL * n * i / k, a.begin() + 1LL * n * (i + 1) / k);
    }
    struct const_iterator {
        const BucketList* owner;
        size_t b, i;
        const T& operator*() const { return owner->buckets[b][i]; }
        const_iterator& operator++() {
            if (++i == owner->buckets[b].size()) {
                ++b;
                i = 0;
            }
            return *this;
        }
        bool operator!=(const const_iterator& other) const { return b != other.b || i != other.i; }
    };
    const_iterator begin() const { return {this, 0, 0}; }
    const_iterator end() const { return {this, buckets.size(), 0}; }
    int size() const { return n; }
    bool empty() const { return !n; }
    pair<int, int> locate(int i) const {
        if (i < 0) {
            for (int b = int(buckets.size()) - 1; b >= 0; b--) {
                i += buckets[b].size();
                if (i >= 0) return {b, i};
            }
        } else {
            for (int b = 0; b < (int)buckets.size(); b++) {
                if (i < (int)buckets[b].size()) return {b, i};
                i -= buckets[b].size();
            }
        }
        throw out_of_range("BucketList");
    }
    const T& operator[](int i) const {
        auto [b, j] = locate(i);
        return buckets[b][j];
    }
    void insert(int i, T x) {
        int b, j;
        if (i == n || (!n && i == -1)) {
            if (!n) buckets.emplace_back();
            b = buckets.size() - 1;
            j = buckets[b].size();
        } else
            tie(b, j) = locate(i);
        auto& a = buckets[b];
        a.insert(a.begin() + j, move(x));
        n++;
        if (a.size() > 24 * buckets.size()) {
            auto mid = a.begin() + a.size() / 2;
            vector<T> tail(mid, a.end());
            a.erase(mid, a.end());
            buckets.insert(buckets.begin() + b + 1, move(tail));
        }
    }
    void append(T x) { insert(n, move(x)); }
    void extend(const vector<T>& a) {
        for (auto& x : a)
            append(x);
    }
    T pop(int i = -1) {
        auto [b, j] = locate(i);
        auto& a = buckets[b];
        T x = move(a[j]);
        a.erase(a.begin() + j);
        --n;
        if (a.empty()) buckets.erase(buckets.begin() + b);
        return x;
    }
    int count(const T& x) const {
        int k = 0;
        for (auto& a : buckets)
            k += std::count(a.begin(), a.end(), x);
        return k;
    }
    bool contains(const T& x) const { return count(x) > 0; }
    int index(const T& x) const {
        int i = 0;
        for (auto& a : buckets)
            for (auto& y : a) {
                if (x == y) return i;
                ++i;
            }
        throw invalid_argument("BucketList");
    }
    void remove(const T& x) { pop(index(x)); }
    void clear() {
        n = 0;
        buckets.clear();
    }
    void reverse() {
        std::reverse(buckets.begin(), buckets.end());
        for (auto& a : buckets)
            std::reverse(a.begin(), a.end());
    }
    BucketList copy() const { return *this; }
};
