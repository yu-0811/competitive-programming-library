#include <bits/stdc++.h>
using namespace std;

// 半開区間どうしの多重集合を比較する。
template <class T> struct MultisetHash {
    static constexpr long long mod = (1LL << 61) - 1;
    vector<long long> hashA{0}, hashB{0};
    MultisetHash(const vector<T>& a, const vector<T>& b) {
        mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
        uniform_int_distribution<long long> dist(1, mod - 1);
        unordered_map<T, long long> h;
        auto build = [&](const vector<T>& values, vector<long long>& prefix) {
            for (auto& x : values) {
                auto& v = h[x];
                if (!v) v = dist(rng);
                prefix.push_back((prefix.back() + v) % mod);
            }
        };
        build(a, hashA);
        build(b, hashB);
    }
    bool isEqual(int al, int ar, int bl, int br) const {
        return (hashA[ar] - hashA[al] - hashB[br] + hashB[bl]) % mod == 0;
    }
};
