#include <bits/stdc++.h>
#ifndef CPP_FROM_PY_Z_ALGO
#define CPP_FROM_PY_Z_ALGO
using namespace std;
// z[i] は S と S[i:] の最長共通接頭辞の長さ。
template <class T> vector<int> z_algo(const T& s) {
    int n = s.size();
    vector<int> z(n, n);
    for (int i = 1, l = 0, r = 0; i < n; i++) {
        if (i < r && z[i - l] < r - i) {
            z[i] = z[i - l];
            continue;
        }
        l = i;
        r = max(i, r);
        while (r < n && s[r - l] == s[r])
            ++r;
        z[i] = r - l;
    }
    return z;
}
#endif
