// problem: https://judge.yosupo.jp/problem/number_of_substrings
#include "algorithm_library/cpp-from-py/string/SuffixArray.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string S;
    cin >> S;
    auto sa = suffix_array(S);
    auto lcp = lcp_array(S, sa);
    long long n = (long long)S.size();
    long long ans = n * (n + 1) / 2;
    for (int x : lcp) ans -= x;
    cout << ans << '\n';
    return 0;
}
