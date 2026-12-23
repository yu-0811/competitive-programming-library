#include "Z_algo.cpp"
#include "../techniques/CmpSort.cpp"
// a+b と b+a を比較する。長い方の中央部分の比較には Z 配列を使う。
vector<string> sort_by_concat(const vector<string>& strings) {
    vector<vector<int>> z(strings.size());
    vector<int> idx(strings.size());
    iota(idx.begin(), idx.end(), 0);
    auto cmp = [&](int x, int y) {
        bool rev = strings[x].size() > strings[y].size();
        if (rev) swap(x, y);
        string_view a = strings[x], b = strings[y];
        int n = a.size(), m = b.size();
        if (!n) return m ? (rev ? 1 : -1) : 0;
        int f = a.compare(b.substr(0, n));
        if (!f && n < m) {
            if (z[y].empty()) z[y] = z_algo(b);
            int k = z[y][n];
            if (k < m - n) f = int((unsigned char)b[k]) - int((unsigned char)b[n + k]);
        }
        if (!f) f = b.substr(m - n).compare(a);
        return rev ? -f : f;
    };
    cmp_sort(idx, cmp);
    vector<string> res;
    res.reserve(idx.size());
    for (int i : idx)
        res.push_back(strings[i]);
    return res;
}
