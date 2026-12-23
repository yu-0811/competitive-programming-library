// problem: https://judge.yosupo.jp/problem/longest_common_substring
#include "algorithm_library/cpp-from-py/string/SuffixArray.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string S, T;
    cin >> S >> T;
    int split = (int)S.size();
    string text = S + "$" + T;
    auto sa = suffix_array(text);
    auto lcp = lcp_array(text, sa);
    int best = 0, a = 0, c = 0;
    for (int i = 0; i < (int)lcp.size(); i++) {
        int u = sa[i], v = sa[i + 1];
        if (u > v) swap(u, v);
        if (u < split && split < v && lcp[i] > best) {
            best = lcp[i];
            a = u;
            c = v - split - 1;
        }
    }
    cout << a << ' ' << a + best << ' ' << c << ' ' << c + best << '\n';
    return 0;
}
