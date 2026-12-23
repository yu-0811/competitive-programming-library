#ifndef CPP_FROM_PY_TUPLE_SORT
#define CPP_FROM_PY_TUPLE_SORT
#include <bits/stdc++.h>
using namespace std;

namespace tuple_sort_detail {
// 各桁の度数は並べ替えても変わらない。1 回の走査でまとめて数える。
template <size_t I, class T> void radix_sort(vector<T>& a, vector<T>& tmp) {
    using K = tuple_element_t<I, T>;
    using U = make_unsigned_t<K>;
    auto key = [](const T& x) -> U {
        U u = get<I>(x);
        if constexpr (is_signed_v<K>) u ^= U(1) << (sizeof(K) * 8 - 1);
        return u;
    };
    array<array<size_t, 256>, sizeof(K)> hist{};
    for (const auto& x : a) {
        U u = key(x);
        for (size_t j = 0; j < sizeof(K); ++j)
            ++hist[j][(u >> (j * 8)) & 255];
    }
    for (size_t j = 0; j < sizeof(K); ++j) {
        auto& pos = hist[j];
        auto digit = [&](const T& x) { return (key(x) >> (j * 8)) & 255; };
        if (pos[digit(a.front())] == a.size()) continue;
        size_t s = 0;
        for (auto& count : pos) {
            size_t c = count;
            count = s;
            s += c;
        }
        if (tmp.empty()) tmp = a;
        for (auto& x : a) tmp[pos[digit(x)]++] = move(x);
        a.swap(tmp);
    }
}

// 後ろの成分から安定ソート。全成分で同じ作業領域を使う。
template <size_t I, class T> void sort_keys(vector<T>& a, int k, vector<T>& tmp) {
    if (I < size_t(k)) {
        using K = tuple_element_t<I, T>;
        auto less = [](const T& x, const T& y) { return get<I>(x) < get<I>(y); };
        if constexpr (is_integral_v<K> && !is_same_v<K, bool>) {
            if (a.size() >= 1024)
                radix_sort<I>(a, tmp);
            else
                stable_sort(a.begin(), a.end(), less);
        } else {
            stable_sort(a.begin(), a.end(), less);
        }
    }
    if constexpr (I > 0) sort_keys<I - 1>(a, k, tmp);
}
}  // namespace tuple_sort_detail

template <size_t I, class T> void tuple_sort_key(vector<T>& a, int k) {
    vector<T> tmp;
    tuple_sort_detail::sort_keys<I>(a, k, tmp);
}
template <class T> vector<T>& tuple_sort(vector<T>& a, int k = tuple_size_v<T>) {
    assert(1 <= k && k <= int(tuple_size_v<T>));
    tuple_sort_key<tuple_size_v<T> - 1>(a, k);
    return a;
}
#endif
