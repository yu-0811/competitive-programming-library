#include <bits/stdc++.h>
using namespace std;

// 値は重複不可。負の値も番兵と衝突しない。
struct TwoWayList {
    using T = long long;
    unordered_map<T, optional<T>> front, back;
    optional<T> head, tail;
    explicit TwoWayList(const vector<T>& values = {}) {
        for (T v : values)
            insert_back(tail, v);
    }
    void insert_back(optional<T> x, T y) {
        auto next = x ? back.at(*x) : head;
        front[y] = x;
        back[y] = next;
        if (x)
            back[*x] = y;
        else
            head = y;
        if (next)
            front[*next] = y;
        else
            tail = y;
    }
    void insert_front(optional<T> x, T y) { insert_back(x ? front.at(*x) : tail, y); }
    void del_x(T x) {
        auto a = front.at(x), b = back.at(x);
        if (a)
            back[*a] = b;
        else
            head = b;
        if (b)
            front[*b] = a;
        else
            tail = a;
        front.erase(x);
        back.erase(x);
    }
    vector<T> res_LIST() const {
        vector<T> res;
        for (auto x = head; x; x = back.at(*x))
            res.push_back(*x);
        return res;
    }
};
