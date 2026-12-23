// problem: https://judge.yosupo.jp/problem/longest_common_substring
#include "algorithm_library/cpp-from-py/string/RollingHash.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string S, T;
    cin >> S >> T;
    RollingHash left(S), right(T);
    int n = (int)S.size(), m = (int)T.size();

    struct SplitMix64 {
        size_t operator()(uint64_t x) const {
            x += 0x9e3779b97f4a7c15ULL;
            x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
            x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
            return x ^ (x >> 31);
        }
    };

    auto find_match = [&](int length) -> pair<int, int> {
        unordered_map<long long, int, SplitMix64> positions;
        positions.max_load_factor(0.7f);
        positions.reserve(n - length + 1);
        for (int i = 0; i <= n - length; i++) {
            positions[left.get_hash(i, i + length)] = i;
        }
        for (int j = 0; j <= m - length; j++) {
            auto it = positions.find(right.get_hash(j, j + length));
            if (it != positions.end()) {
                return {it->second, j};
            }
        }
        return {-1, -1};
    };

    int lo = 0, hi = min(n, m) + 1;
    int a = 0, b = 0;
    while (hi - lo > 1) {
        int length = (lo + hi) / 2;
        auto [pa, pb] = find_match(length);
        if (pa == -1) {
            hi = length;
        } else {
            lo = length;
            a = pa;
            b = pb;
        }
    }
    cout << a << ' ' << a + lo << ' ' << b << ' ' << b + lo << '\n';
    return 0;
}
