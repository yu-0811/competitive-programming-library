// problem: https://judge.yosupo.jp/problem/static_range_count_distinct
#include "algorithm_library/cpp-from-py/data_structure/WaveletMatrix.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    unordered_map<int, int> last;
    last.reserve(N);
    vector<int> prev(N);
    for (int i = 0; i < N; i++) {
        int x;
        cin >> x;
        auto it = last.find(x);
        prev[i] = (it == last.end() ? -1 : it->second);
        last[x] = i;
    }
    WaveletMatrix<int> wm(prev);
    for (int i = 0; i < Q; i++) {
        int l, r;
        cin >> l >> r;
        // 直前の出現位置が l 未満なら、この区間での最初の出現。
        cout << wm.count_lt(l, r, l) << '\n';
    }
    return 0;
}
