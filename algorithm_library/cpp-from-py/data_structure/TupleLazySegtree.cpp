#include "LazySegtree.cpp"
#include "TupleSegtree.cpp"

// 値 T と作用 F はそれぞれ整数でもタプルでもよい。Columns は両方とも省略できる。
// 成分数を明示する場合、値だけなら末尾に Columns2{}、作用だけなら {}, Columns2{} を渡す。
template <class T, class Op, class Map, class Compose, class F>
struct TupleLazySegtree : lazy_segtree<T, Op, Map, Compose, F> {
    template <size_t K = 0, size_t L = 0>
    TupleLazySegtree(const vector<T>& v, Op op, T e, Map mp, Compose comp, F ide,
                     integral_constant<size_t, K> = {}, integral_constant<size_t, L> = {})
        : lazy_segtree<T, Op, Map, Compose, F>(v, op, e, mp, comp, ide) {
        if constexpr (K != 0) static_assert(K == tuple_size_v<T>);
        if constexpr (L != 0) static_assert(L == tuple_size_v<F>);
    }
};
