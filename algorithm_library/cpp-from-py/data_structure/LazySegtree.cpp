#include "Segtree.cpp"
#ifndef CPP_FROM_PY_LAZY_SEGTREE
#define CPP_FROM_PY_LAZY_SEGTREE
using namespace std;

// comp(f,g) は g の後に f を適用する。mp(f,x) は区間の集約値への作用。
template <class T, class Op, class Map, class Compose, class F> struct lazy_segtree {
    int n, z = 1, height = 0;
    Op op;
    T e;
    Map mp;
    Compose comp;
    F ide;
    vector<T> d;
    vector<F> lz;
    vector<bool> pending;
    lazy_segtree(const vector<T>& v, Op op, T e, Map mp, Compose comp, F ide)
        : n(v.size()), op(op), e(e), mp(mp), comp(comp), ide(ide) {
        while (z < n) {
            z *= 2;
            height++;
        }
        d.assign(2 * z, e);
        lz.assign(z, ide);
        pending.resize(z);
        copy(v.begin(), v.end(), d.begin() + z);
        for (int i = z - 1; i; i--)
            pull(i);
    }
    void pull(int i) { d[i] = op(d[2 * i], d[2 * i + 1]); }
    void act(int i, const F& f) {
        d[i] = mp(f, d[i]);
        if (i < z) {
            lz[i] = comp(f, lz[i]);
            pending[i] = true;
        }
    }
    void push(int i) {
        if (!pending[i]) return;
        act(2 * i, lz[i]);
        act(2 * i + 1, lz[i]);
        lz[i] = ide;
        pending[i] = false;
    }
    void push_path(int p) {
        for (int h = height; h; h--)
            push(p >> h);
    }
    void set(int p, T x) {
        assert(0 <= p && p < n);
        p += z;
        push_path(p);
        d[p] = x;
        while (p > 1)
            pull(p >>= 1);
    }
    T get(int p) {
        assert(0 <= p && p < n);
        push_path(p + z);
        return d[p + z];
    }
    void apply_point(int p, F f) {
        assert(0 <= p && p < n);
        p += z;
        push_path(p);
        act(p, f);
        while (p > 1) pull(p >>= 1);
    }
    T all_prod() const { return d[1]; }
    void push_bounds(int l, int r) {
        // 端点が揃っている段では伝播しない。
        int left = __builtin_ctz(l), right = __builtin_ctz(r);
        for (int h = height; h; --h) {
            if (h > left) push(l >> h);
            if (h > right) push(r >> h);
        }
    }
    void apply(int l, int r, F f) {
        assert(0 <= l && l <= r && r <= n);
        if (l == r) return;
        l += z;
        r += z;
        push_bounds(l, r);
        auto update = [&](int i) { act(i, f); };
        segtree_detail::cover(l, r, update, update);
        int left = __builtin_ctz(l), right = __builtin_ctz(r);
        for (int h = 1; h <= height; ++h) {
            if (h > left) pull(l >> h);
            if (h > right) pull(r >> h);
        }
    }
    T prod(int l, int r) {
        assert(0 <= l && l <= r && r <= n);
        if (l == r) return e;
        if (l == 0 && r == n) return all_prod();
        l += z;
        r += z;
        push_bounds(l, r);
        T a = e, b = e;
        segtree_detail::cover(l, r, [&](int i) { a = op(a, d[i]); },
                              [&](int i) { b = op(d[i], b); });
        return op(a, b);
    }
    template <class Check> int max_right(int l, Check check) {
        assert(0 <= l && l <= n && check(e));
        if (l == n) return n;
        T acc = e;
        l += z;
        push_path(l);
        do {
            while (!(l & 1))
                l /= 2;
            T next = op(acc, d[l]);
            if (!check(next)) {
                while (l < z) {
                    push(l);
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
    template <class Check> int min_left(int r, Check check) {
        assert(0 <= r && r <= n && check(e));
        if (!r) return 0;
        T acc = e;
        r += z;
        push_path(r - 1);
        do {
            --r;
            while (r > 1 && (r & 1))
                r /= 2;
            T next = op(d[r], acc);
            if (!check(next)) {
                while (r < z) {
                    push(r);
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
