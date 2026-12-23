#include "Segtree.cpp"
#ifndef CPP_FROM_PY_TUPLE_SEGTREE
#define CPP_FROM_PY_TUPLE_SEGTREE
// C++ では各成分を std::tuple 等に直接保持する。Columns は成分数の指定に使う。
using Columns2 = integral_constant<size_t, 2>;
using Columns3 = integral_constant<size_t, 3>;
using Columns4 = integral_constant<size_t, 4>;

template <class T, class Op> struct TupleSegtree : segtree<T, Op> {
    template <size_t K = tuple_size_v<T>>
    TupleSegtree(const vector<T>& v, Op op, T e, integral_constant<size_t, K> = {})
        : segtree<T, Op>(v, op, e) {
        static_assert(K == tuple_size_v<T>);
    }
    template <size_t... I> static T sum(const T& a, const T& b, index_sequence<I...>) {
        return {(std::get<I>(a) + std::get<I>(b))...};
    }
    void add(int p, const T& x) {
        this->set(p, sum(this->get(p), x, make_index_sequence<tuple_size_v<T>>{}));
    }
};
#endif
