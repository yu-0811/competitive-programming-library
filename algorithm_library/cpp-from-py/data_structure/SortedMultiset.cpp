#include <bits/stdc++.h>
#ifndef CPP_FROM_PY_SORTED_MULTISET
#define CPP_FROM_PY_SORTED_MULTISET
using namespace std;

// 平方分割バケット配列による順序付き集合 / 多重集合。
template <class T = long long, bool Multi = true> struct SortedBucketSet {
    static constexpr int BUCKET_RATIO = 16;
    static constexpr int SPLIT_RATIO = 24;
    vector<vector<T>> buckets;
    int n = 0;

    SortedBucketSet() = default;
    explicit SortedBucketSet(vector<T> a) {
        sort(a.begin(), a.end());
        if constexpr (!Multi) a.erase(unique(a.begin(), a.end()), a.end());
        n = (int)a.size();
        if (!n) return;
        int k = (int)ceil(sqrt(n / double(BUCKET_RATIO)));
        buckets.reserve(k);
        for (int i = 0; i < k; ++i) {
            int l = (int)(1LL * n * i / k), r = (int)(1LL * n * (i + 1) / k);
            buckets.emplace_back(make_move_iterator(a.begin() + l),
                                 make_move_iterator(a.begin() + r));
        }
    }

    struct const_iterator {
        const SortedBucketSet* owner;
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
        bool operator==(const const_iterator& other) const { return !(*this != other); }
    };
    const_iterator begin() const { return {this, 0, 0}; }
    const_iterator end() const { return {this, buckets.size(), 0}; }

    int size() const { return n; }
    bool empty() const { return !n; }

    int find_bucket(const T& x) const {
        int l = 0, r = (int)buckets.size() - 1;
        while (l < r) {
            int m = (l + r) >> 1;
            if (buckets[m].back() < x)
                l = m + 1;
            else
                r = m;
        }
        return l;
    }

    int index(const T& x) const {
        if (!n || buckets.back().back() < x) return n;
        int b = find_bucket(x), ans = 0;
        for (int i = 0; i < b; ++i) ans += (int)buckets[i].size();
        const auto& a = buckets[b];
        return ans + int(lower_bound(a.begin(), a.end(), x) - a.begin());
    }

    int index_right(const T& x) const {
        if (!n || !(x < buckets.back().back())) return n;
        int l = 0, r = (int)buckets.size() - 1;
        while (l < r) {
            int m = (l + r) >> 1;
            if (x < buckets[m].back())
                r = m;
            else
                l = m + 1;
        }
        int ans = 0;
        for (int i = 0; i < l; ++i) ans += (int)buckets[i].size();
        const auto& a = buckets[l];
        return ans + int(upper_bound(a.begin(), a.end(), x) - a.begin());
    }

    bool contains(const T& x) const {
        if (!n) return false;
        const auto& a = buckets[find_bucket(x)];
        auto it = lower_bound(a.begin(), a.end(), x);
        return it != a.end() && !(x < *it);
    }

    int count(const T& x) const {
        if constexpr (!Multi) return contains(x) ? 1 : 0;
        return index_right(x) - index(x);
    }

    bool add(const T& x) {
        if (!n) {
            buckets.push_back({x});
            n = 1;
            return true;
        }
        int b = find_bucket(x);
        auto& a = buckets[b];
        auto it = lower_bound(a.begin(), a.end(), x);
        if constexpr (!Multi) {
            if (it != a.end() && !(x < *it)) return false;
        }
        a.insert(it, x);
        ++n;
        if (a.size() > buckets.size() * SPLIT_RATIO) {
            size_t mid = a.size() >> 1;
            vector<T> right(make_move_iterator(a.begin() + mid), make_move_iterator(a.end()));
            a.erase(a.begin() + mid, a.end());
            buckets.insert(buckets.begin() + b + 1, move(right));
        }
        return true;
    }

    bool discard(const T& x) {
        if (!n) return false;
        int b = find_bucket(x);
        auto& a = buckets[b];
        auto it = lower_bound(a.begin(), a.end(), x);
        if (it == a.end() || x < *it) return false;
        a.erase(it);
        --n;
        if (a.empty()) buckets.erase(buckets.begin() + b);
        return true;
    }

    pair<int, int> locate(int i) const {
        if (i < 0) i += n;
        if (i < 0 || i >= n) throw out_of_range("SortedMultiset");
        if (i < n / 2) {
            for (int b = 0; b < (int)buckets.size(); ++b) {
                int sz = (int)buckets[b].size();
                if (i < sz) return {b, i};
                i -= sz;
            }
        } else {
            int rem = n - i;
            for (int b = (int)buckets.size() - 1; b >= 0; --b) {
                int sz = (int)buckets[b].size();
                if (rem <= sz) return {b, sz - rem};
                rem -= sz;
            }
        }
        throw out_of_range("SortedMultiset");
    }

    T operator[](int i) const {
        auto [b, j] = locate(i);
        return buckets[b][j];
    }

    T pop(int i = -1) {
        auto [b, j] = locate(i);
        auto& a = buckets[b];
        T res = move(a[j]);
        a.erase(a.begin() + j);
        --n;
        if (a.empty()) buckets.erase(buckets.begin() + b);
        return res;
    }

    optional<T> kth(int i) const {
        if (i < 0 || i >= n) return nullopt;
        return (*this)[i];
    }

    optional<T> lt(const T& x) const {
        if (!n || !(buckets[0][0] < x)) return nullopt;
        int l = 0, r = (int)buckets.size() - 1;
        while (l < r) {
            int m = (l + r + 1) >> 1;
            if (buckets[m][0] < x)
                l = m;
            else
                r = m - 1;
        }
        const auto& a = buckets[l];
        return *(lower_bound(a.begin(), a.end(), x) - 1);
    }

    optional<T> le(const T& x) const {
        if (!n || x < buckets[0][0]) return nullopt;
        int l = 0, r = (int)buckets.size() - 1;
        while (l < r) {
            int m = (l + r + 1) >> 1;
            if (!(x < buckets[m][0]))
                l = m;
            else
                r = m - 1;
        }
        const auto& a = buckets[l];
        return *(upper_bound(a.begin(), a.end(), x) - 1);
    }

    optional<T> gt(const T& x) const {
        if (!n || !(x < buckets.back().back())) return nullopt;
        int l = 0, r = (int)buckets.size() - 1;
        while (l < r) {
            int m = (l + r) >> 1;
            if (x < buckets[m].back())
                r = m;
            else
                l = m + 1;
        }
        const auto& a = buckets[l];
        return *upper_bound(a.begin(), a.end(), x);
    }

    optional<T> ge(const T& x) const {
        if (!n || buckets.back().back() < x) return nullopt;
        const auto& a = buckets[find_bucket(x)];
        return *lower_bound(a.begin(), a.end(), x);
    }
};

template <class T = long long> struct SortedMultiset : SortedBucketSet<T, true> {
    using SortedBucketSet<T, true>::SortedBucketSet;
};
#endif
