// problem: https://judge.yosupo.jp/problem/vertex_add_subtree_sum
#include "algorithm_library/cpp-from-py/graph/VertexAddSubtreeSum.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<long long> values(n);
    for (int i = 0; i < n; i++) {
        cin >> values[i];
    }
    vector<int> parents(n, -1);
    for (int i = 1; i < n; i++) {
        cin >> parents[i];
    }
    VertexAddSubtreeSum tree(parents, values);
    for (int i = 0; i < q; i++) {
        int t, v;
        cin >> t >> v;
        if (t == 0) {
            long long x;
            cin >> x;
            tree.add(v, x);
        } else {
            cout << tree.subtree_sum(v) << '\n';
        }
    }
    return 0;
}
