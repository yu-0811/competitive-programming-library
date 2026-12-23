#include <bits/stdc++.h>
using namespace std;

// 後ろの成分から安定ソート。大きな整数列は 8 ビットずつ基数ソートする。
template <size_t I, class T> void tuple_sort_key(vector<T>& a, int k) {
    if (I < size_t(k)) {
        using K = tuple_element_t<I, T>;
        if constexpr (is_integral_v<K> && !is_same_v<K, bool>) {
            if (a.size() >= 1024) {
                using U = make_unsigned_t<K>;
                vector<T> tmp = a;
                for (int shift = 0; shift < int(sizeof(K) * 8); shift += 8) {
                    auto digit = [&](const T& x) {
                        U u = get<I>(x);
                        if constexpr (is_signed_v<K>) u ^= U(1) << (sizeof(K) * 8 - 1);
                        return (u >> shift) & 255;
                    };
                    array<size_t, 256> pos{};
                    for (auto& x : a)
                        ++pos[digit(x)];
                    size_t s = 0;
                    for (auto& count : pos) {
                        size_t c = count;
                        count = s;
                        s += c;
                    }
                    for (auto& x : a)
                        tmp[pos[digit(x)]++] = move(x);
                    a.swap(tmp);
                }
                if constexpr (I > 0) tuple_sort_key<I - 1>(a, k);
                return;
            }
        }
        stable_sort(a.begin(), a.end(),
                    [](const T& x, const T& y) { return get<I>(x) < get<I>(y); });
    }
    if constexpr (I > 0) tuple_sort_key<I - 1>(a, k);
}
template <class T> vector<T>& tuple_sort(vector<T>& a, int k = tuple_size_v<T>) {
    assert(1 <= k && k <= int(tuple_size_v<T>));
    tuple_sort_key<tuple_size_v<T> - 1>(a, k);
    return a;
}
