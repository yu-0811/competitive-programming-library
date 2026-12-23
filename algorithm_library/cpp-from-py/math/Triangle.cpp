#include <bits/stdc++.h>
using namespace std;

using TrianglePoint = pair<long long, long long>;
__int128_t triangle_area2(TrianglePoint a, TrianglePoint b, TrianglePoint c) {
    auto [x, y] = a;
    auto [u, v] = b;
    auto [s, t] = c;
    auto area =
        (__int128_t(u) - x) * (__int128_t(t) - y) - (__int128_t(v) - y) * (__int128_t(s) - x);
    return area >= 0 ? area : -area;
}
long double triangle_area(TrianglePoint a, TrianglePoint b, TrianglePoint c) {
    return triangle_area2(a, b, c) / 2.0L;
}
