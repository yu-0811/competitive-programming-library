// problem: https://judge.yosupo.jp/problem/cartesian_tree
#include "algorithm_library/cpp-from-py/data_structure/CartesianTree.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;
    vector<long long> a(N);
    for (int i = 0; i < N; i++) cin >> a[i];
    CartesianTree<long long> tree(a);
    vector<int> parents = tree.parent;
    parents[tree.root] = tree.root;
    for (int i = 0; i < N; i++) {
        if (i) cout << ' ';
        cout << parents[i];
    }
    cout << '\n';
    return 0;
}
