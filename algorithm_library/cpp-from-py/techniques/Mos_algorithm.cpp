#include <bits/stdc++.h>
using namespace std;

// 各コールバックに変更する半開区間を渡す。左への追加と右からの削除は逆順に処理する。
template <class T, class AL, class AR, class DL, class DR, class Answer>
auto mos_algorithm(const vector<T>& data, const vector<pair<int, int>>& que, AL add_left,
                   AR add_right, DL del_left, DR del_right, Answer answer) {
    int n = data.size(), q = que.size();
    vector<decay_t<invoke_result_t<Answer>>> res(q);
    if (!q) return res;
    int width = max(1, int(ceil(n * sqrt(1.5 / q))));
    vector<vector<int>> buckets(n / width + 1);
    for (int i = 0; i < q; i++)
        buckets[que[i].first / width].push_back(i);
    int L = 0, R = 0;
    for (int b = 0; b < (int)buckets.size(); b++) {
        auto& ids = buckets[b];
        sort(ids.begin(), ids.end(), [&](int i, int j) {
            return b % 2 ? que[i].second > que[j].second : que[i].second < que[j].second;
        });
        for (int i : ids) {
            auto [l, r] = que[i];
            if (L > l) add_left(l, L);
            if (R < r) add_right(R, r);
            if (L < l) del_left(L, l);
            if (R > r) del_right(r, R);
            L = l;
            R = r;
            res[i] = answer();
        }
    }
    return res;
}
