#include "TupleSort.cpp"

// 元の添字を一緒に並べ、同じ値には同じ順位を直接書き戻す。
template <class T>
vector<int> compression(const vector<T>& A) {
    vector<pair<T, int>> items;
    items.reserve(A.size());
    for (int i = 0; i < (int)A.size(); ++i) items.emplace_back(A[i], i);
    tuple_sort(items, 1);
    vector<int> ranks(A.size());
    int rank = 0;
    for (size_t i = 0; i < items.size(); ++i) {
        if (i && items[i - 1].first < items[i].first) ++rank;
        ranks[items[i].second] = rank;
    }
    return ranks;
}
