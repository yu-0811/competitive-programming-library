#include <bits/stdc++.h>
using namespace std;

// 先頭は符号付き 64 ビット、残りのビット幅の合計は 64 以下。
struct PackedTupleHeap {
    using Item = vector<long long>;
    using Key = __int128_t;
    vector<int> bits;
    priority_queue<Key, vector<Key>, greater<Key>> q;
    PackedTupleHeap(int arity, const vector<int>& bits, const vector<Item>& values = {})
        : bits(bits) {
        assert(arity >= 1 && int(bits.size()) == arity - 1);
        int width = 0;
        for (int b : bits) {
            assert(0 <= b && b <= 64 - width);
            width += b;
        }
        vector<Key> a;
        for (auto& x : values)
            a.push_back(pack(x));
        q = decltype(q)(greater<Key>(), move(a));
    }
    explicit PackedTupleHeap(int arity = 2, int bits = 20, const vector<Item>& values = {})
        : PackedTupleHeap(arity, vector<int>(arity - 1, bits), values) {}
    Key pack(const Item& x) const {
        assert(x.size() == bits.size() + 1);
        Key v = x[0];
        for (size_t i = 0; i < bits.size(); i++) {
            Key base = Key(1) << bits[i];
            assert(0 <= x[i + 1] && x[i + 1] < base);
            v = v * base + x[i + 1];
        }
        return v;
    }
    Item unpack(Key v) const {
        Item x(bits.size() + 1);
        for (int i = int(bits.size()) - 1; i >= 0; i--) {
            x[i + 1] = v & ((Key(1) << bits[i]) - 1);
            v >>= bits[i];
        }
        x[0] = v;
        return x;
    }
    int size() const { return q.size(); }
    bool empty() const { return q.empty(); }
    void push(const Item& x) { q.push(pack(x)); }
    Item top() const {
        if (empty()) throw out_of_range("PackedTupleHeap");
        return unpack(q.top());
    }
    Item pop() {
        auto x = top();
        q.pop();
        return x;
    }
};
