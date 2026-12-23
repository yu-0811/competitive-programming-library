#include <bits/stdc++.h>
using namespace std;

long long ceilDiv(long long p, long long q) {
    assert(q != 0);
    return p / q + (p % q != 0 && ((p > 0) == (q > 0)));
}
// 初項 a1、項数 n、公差 d の等差数列の和。
long long cal(long long a1, long long n, long long d) {
    return __int128_t(n) * (2 * __int128_t(a1) + (__int128_t(n) - 1) * d) / 2;
}
template <class T> bool c_is_buween_a_to_b(T a, T b, T c) {
    return (a < b && b < c) || (b < c && c < a) || (c < a && a < b);
}
