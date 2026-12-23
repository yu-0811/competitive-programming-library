// problem: https://judge.yosupo.jp/problem/suffixarray
#include "algorithm_library/cpp-from-py/string/SuffixArray.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string S;
    cin >> S;
    auto sa = suffix_array(S);
    for (int i = 0; i < (int)sa.size(); i++) {
        if (i) cout << ' ';
        cout << sa[i];
    }
    cout << '\n';
    return 0;
}
