// problem: https://judge.yosupo.jp/problem/double_ended_priority_queue
#include "algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, Q;
    cin >> N >> Q;
    vector<long long> init(N);
    for (int i = 0; i < N; i++) cin >> init[i];
    SortedMultiset<long long> s(init);
    for (int i = 0; i < Q; i++) {
        int t;
        cin >> t;
        if (t == 0) {
            long long x;
            cin >> x;
            s.add(x);
        } else {
            cout << s.pop(t == 1 ? 0 : -1) << '\n';
        }
    }
    return 0;
}
