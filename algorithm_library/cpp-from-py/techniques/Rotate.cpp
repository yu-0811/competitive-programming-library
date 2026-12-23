#include <bits/stdc++.h>
using namespace std;

template <class T> vector<vector<T>> tention(const vector<vector<T>>& a) {
    if (a.empty()) return {};
    vector<vector<T>> b(a[0].size(), vector<T>(a.size()));
    for (size_t i = 0; i < a.size(); ++i)
        for (size_t j = 0; j < b.size(); ++j)
            b[j][i] = a[i][j];
    return b;
}
template <class T> vector<vector<T>> two_dimension_list_rotate_R90(const vector<vector<T>>& a) {
    auto b = tention(a);
    for (auto& row : b)
        reverse(row.begin(), row.end());
    return b;
}
template <class T> vector<vector<T>> two_dimension_list_rotate_L90(const vector<vector<T>>& a) {
    auto b = tention(a);
    reverse(b.begin(), b.end());
    return b;
}
