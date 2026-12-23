#include <bits/stdc++.h>
#ifndef CPP_FROM_PY_SEGTREE
#define CPP_FROM_PY_SEGTREE
using namespace std;

// 0-index、半開区間 [l,r)。check(e) は真で単調とする。
template <class T, class Op> struct segtree {
    int n, z = 1;
    Op op;
    T e;
    vector<T> d;
    segtree(const vector<T>& v, Op op, T e) : n(v.size()), op(op), e(e) {
        while (z < n)
            z *= 2;
        d.assign(2 * z, e);
        copy(v.begin(), v.end(), d.begin() + z);
        for (int i = z - 1; i; i--)
            pull(i);
    }
    void pull(int i) { d[i] = op(d[2 * i], d[2 * i + 1]); }
    void set(int p, T x) {
        assert(0 <= p && p < n);
        p += z;
        d[p] = x;
        while (p > 1)
            pull(p >>= 1);
    }
    T get(int p) const {
        assert(0 <= p && p < n);
        return d[z + p];
    }
    void add(int p, T x) { set(p, get(p) + x); }
    T prod(int l, int r) const {
        assert(0 <= l && l <= r && r <= n);
        T a = e, b = e;
        for (l += z, r += z; l < r; l /= 2, r /= 2) {
            if (l & 1) a = op(a, d[l++]);
            if (r & 1) b = op(d[--r], b);
        }
        return op(a, b);
    }
    T all_prod() const { return d[1]; }
    template <class Check> int max_right(int l, Check check) const {
        assert(0 <= l && l <= n && check(e));
        if (l == n) return n;
        T acc = e;
        l += z;
        do {
            while (!(l & 1))
                l /= 2;
            T next = op(acc, d[l]);
            if (!check(next)) {
                while (l < z) {
                    l *= 2;
                    next = op(acc, d[l]);
                    if (check(next)) {
                        acc = next;
                        ++l;
                    }
                }
                return l - z;
            }
            acc = next;
            ++l;
        } while ((l & -l) != l);
        return n;
    }
    template <class Check> int min_left(int r, Check check) const {
        assert(0 <= r && r <= n && check(e));
        if (!r) return 0;
        T acc = e;
        r += z;
        do {
            --r;
            while (r > 1 && (r & 1))
                r /= 2;
            T next = op(d[r], acc);
            if (!check(next)) {
                while (r < z) {
                    r = 2 * r + 1;
                    next = op(d[r], acc);
                    if (check(next)) {
                        acc = next;
                        --r;
                    }
                }
                return r + 1 - z;
            }
            acc = next;
        } while ((r & -r) != r);
        return 0;
    }
};
#endif
