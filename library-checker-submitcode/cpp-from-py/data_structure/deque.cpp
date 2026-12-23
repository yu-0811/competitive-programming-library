// problem: https://judge.yosupo.jp/problem/deque
#include "algorithm_library/cpp-from-py/data_structure/Deque.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int Q;
    cin >> Q;
    Deque<long long> a;
    for (int i = 0; i < Q; i++) {
        int t;
        cin >> t;
        if (t == 0) {
            long long x;
            cin >> x;
            a.appendleft(x);
        } else if (t == 1) {
            long long x;
            cin >> x;
            a.append(x);
        } else if (t == 2) {
            a.popleft();
        } else if (t == 3) {
            a.pop();
        } else {
            int idx;
            cin >> idx;
            cout << a[idx] << '\n';
        }
    }
    return 0;
}
