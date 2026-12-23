#include <bits/stdc++.h>
#ifndef CPP_FROM_PY_CMP_SORT
#define CPP_FROM_PY_CMP_SORT
using namespace std;
// cmp は負、0、正で順序を返す。
template <class T, class Compare> vector<T>& cmp_sort(vector<T>& a, Compare cmp) {
    if (a.size() < 2) return a;
    bool desc = cmp(a[0], a[1]) > 0;
    for (size_t i = 2; i < a.size(); i++) {
        if ((cmp(a[i - 1], a[i]) > 0) != desc) {
            stable_sort(a.begin(), a.end(), [&](const T& x, const T& y) { return cmp(x, y) < 0; });
            return a;
        }
    }
    if (desc) reverse(a.begin(), a.end());
    return a;
}
#endif
