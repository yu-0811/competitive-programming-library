#include "LazySegtree.cpp"
#include "TupleSegtree.cpp"

template <class T, class Op, class Map, class Compose, class F>
struct TupleLazySegtree : lazy_segtree<T, Op, Map, Compose, F> {
    template <size_t K = tuple_size_v<T>, size_t L = tuple_size_v<F>>
    TupleLazySegtree(const vector<T>& v, Op op, T e, Map mp, Compose comp, F ide,
                     integral_constant<size_t, K> = {}, integral_constant<size_t, L> = {})
        : lazy_segtree<T, Op, Map, Compose, F>(v, op, e, mp, comp, ide) {
        static_assert(K == tuple_size_v<T> && L == tuple_size_v<F>);
    }
};
