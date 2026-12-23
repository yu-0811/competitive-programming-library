#include <bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
#ifndef CPP_FROM_PY_SORTED_MULTISET
#define CPP_FROM_PY_SORTED_MULTISET
using namespace std;

// GNU PBDS の順序統計木。挿入順の番号で重複を区別する。
template <class T = long long> struct SortedMultiset {
    using Key = pair<T, size_t>;
    __gnu_pbds::tree<Key, __gnu_pbds::null_type, less<Key>, __gnu_pbds::rb_tree_tag,
                     __gnu_pbds::tree_order_statistics_node_update>
        tree;
    size_t serial = 0;
    explicit SortedMultiset(const vector<T>& a = {}) {
        for (auto& x : a)
            add(x);
    }
    struct const_iterator {
        typename decltype(tree)::const_iterator it;
        const T& operator*() const { return it->first; }
        const_iterator& operator++() {
            ++it;
            return *this;
        }
        bool operator!=(const const_iterator& other) const { return it != other.it; }
    };
    const_iterator begin() const { return {tree.begin()}; }
    const_iterator end() const { return {tree.end()}; }
    int size() const { return tree.size(); }
    bool empty() const { return tree.empty(); }
    int index(const T& x) const { return tree.order_of_key({x, 0}); }
    int index_right(const T& x) const { return tree.order_of_key({x, serial}); }
    int count(const T& x) const { return index_right(x) - index(x); }
    bool contains(const T& x) const { return count(x) != 0; }
    bool add(const T& x) {
        tree.insert({x, serial++});
        return true;
    }
    bool discard(const T& x) {
        auto it = tree.lower_bound({x, 0});
        if (it == tree.end() || it->first != x) return false;
        tree.erase(it);
        return true;
    }
    auto at(int i) const {
        if (i < 0) i += size();
        if (i < 0 || i >= size()) throw out_of_range("SortedMultiset");
        return tree.find_by_order(i);
    }
    T operator[](int i) const { return at(i)->first; }
    T pop(int i = -1) {
        auto key = *at(i);
        tree.erase(key);
        return key.first;
    }
    optional<T> kth(int i) const {
        if (i < 0 || i >= size()) return nullopt;
        return (*this)[i];
    }
    optional<T> lt(const T& x) const { return kth(index(x) - 1); }
    optional<T> le(const T& x) const { return kth(index_right(x) - 1); }
    optional<T> gt(const T& x) const { return kth(index_right(x)); }
    optional<T> ge(const T& x) const { return kth(index(x)); }
};
#endif
