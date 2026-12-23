#include <bits/stdc++.h>
using namespace std;

// 両端の追加・削除と添字アクセス。負の添字は末尾から数える。
template <class T = long long> struct Deque {
    vector<T> a;
    int head = 0, len = 0;
    explicit Deque(const vector<T>& values = {}, int capacity = 0) : a(values), len(values.size()) {
        int n = 8;
        while (n < max(len, capacity))
            n *= 2;
        a.resize(n);
    }
    struct const_iterator {
        const Deque* owner;
        int i;
        const T& operator*() const { return (*owner)[i]; }
        const_iterator& operator++() {
            ++i;
            return *this;
        }
        bool operator!=(const const_iterator& other) const { return i != other.i; }
    };
    const_iterator begin() const { return {this, 0}; }
    const_iterator end() const { return {this, len}; }
    int size() const { return len; }
    bool empty() const { return !len; }
    int pos(int i) const { return (head + i) & (a.size() - 1); }
    int index(int i) const {
        if (i < 0) i += len;
        if (i < 0 || i >= len) throw out_of_range("Deque");
        return pos(i);
    }
    T& operator[](int i) { return a[index(i)]; }
    const T& operator[](int i) const { return a[index(i)]; }
    void grow() {
        if (len < (int)a.size()) return;
        rotate(a.begin(), a.begin() + head, a.end());
        head = 0;
        a.resize(2 * len);
    }
    void append(T x) {
        grow();
        a[pos(len++)] = move(x);
    }
    void appendleft(T x) {
        grow();
        head = pos(-1);
        a[head] = move(x);
        len++;
    }
    T pop() {
        int i = index(-1);
        --len;
        return exchange(a[i], T{});
    }
    T popleft() {
        int i = index(0);
        head = pos(1);
        --len;
        return exchange(a[i], T{});
    }
};
