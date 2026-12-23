// problem: https://judge.yosupo.jp/problem/static_range_inversions_query
#include "algorithm_library/cpp-from-py/data_structure/BIT.cpp"
#include "algorithm_library/cpp-from-py/techniques/Compression.cpp"
#include "algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<int> raw(N);
    for (int i = 0; i < N; i++) cin >> raw[i];
    vector<pair<int, int>> que(Q);
    for (int i = 0; i < Q; i++) cin >> que[i].first >> que[i].second;

    vector<int> data = compression(raw);
    int max_val = data.empty() ? -1 : *max_element(data.begin(), data.end());
    BIT bit(max_val + 1);
    long long inversions = 0, size = 0;

    auto add_left = [&](int left, int right) {
        for (int i = right - 1; i >= left; i--) {
            int x = data[i];
            inversions += bit.prod0(x);
            bit.add(x, 1);
            size++;
        }
    };
    auto add_right = [&](int left, int right) {
        for (int i = left; i < right; i++) {
            int x = data[i];
            inversions += size - bit.prod0(x + 1);
            bit.add(x, 1);
            size++;
        }
    };
    auto del_left = [&](int left, int right) {
        for (int i = left; i < right; i++) {
            int x = data[i];
            inversions -= bit.prod0(x);
            bit.add(x, -1);
            size--;
        }
    };
    auto del_right = [&](int left, int right) {
        for (int i = right - 1; i >= left; i--) {
            int x = data[i];
            inversions -= size - bit.prod0(x + 1);
            bit.add(x, -1);
            size--;
        }
    };
    auto answer = [&]() { return inversions; };

    auto ans = mos_algorithm(data, que, add_left, add_right, del_left, del_right, answer);
    for (long long x : ans) cout << x << '\n';
    return 0;
}
