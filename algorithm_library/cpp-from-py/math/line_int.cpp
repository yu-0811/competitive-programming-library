#ifndef CPP_FROM_PY_LINE_INT
#define CPP_FROM_PY_LINE_INT
#include "../../cpp/line_int.cpp"
using LineABC = tuple<i128, i128, i128>;
using Point = point;
using Line = line;
bool point_eq(Point a, Point b) {
    return a == b;
}
bool point_lt(Point a, Point b) {
    return a < b;
}
Point add(Point a, Point b) {
    return a + b;
}
Point sub(Point a, Point b) {
    return a - b;
}
bool line_intersect(Line a, Line b) {
    return !is_parallel(a, b) || point_on_line(a.A, b);
}
LineABC line_to_abc(Line l) {
    assert(l.A != l.B);
    auto d = vec(l);
    return {d.y, -d.x, -cross(l.A, l.B)};
}
Point mul(Point a, ll k) {
    return a * k;
}
LineABC normalize_line_abc(LineABC l) {
    auto [a, b, c] = l;
    assert(a || b);
    auto g = gcd(gcd(a, b), c);
    if (a < 0 || (!a && b < 0)) g = -g;
    return {a / g, b / g, c / g};
}
// 格子点を通らなければ nullopt。返す 2 点の座標は long long に収まること。
optional<Line> line_from_abc(i128 a, i128 b, i128 c) {
    assert(a || b);
    auto g = gcd(a, b);
    if (c % g) return nullopt;
    a /= g;
    b /= g;
    c /= g;
    if (!b) {
        ll x = -c / a;
        return Line{{x, 0}, {x, 1}};
    }
    i128 m = b < 0 ? -b : b, u = (a % m + m) % m, v = m, x = 1, y = 0;
    while (v) {
        auto q = u / v;
        u -= q * v;
        swap(u, v);
        x -= q * y;
        swap(x, y);
    }
    x = (-(c % m) * x % m + m) % m;
    y = (-c - a * x) / b;
    return Line{{ll(x), ll(y)}, {ll(x + b), ll(y - a)}};
}
bool point_on_line_abc(Point p, LineABC l) {
    auto [a, b, c] = l;
    return a * p.x + b * p.y + c == 0;
}
LineABC perpendicular_bisector_abc(Point p, Point q) {
    assert(p != q);
    return {2 * (i128(q.x) - p.x), 2 * (i128(q.y) - p.y), norm(p) - norm(q)};
}
bool is_parallel_abc(LineABC l, LineABC r) {
    auto [a, b, c] = l;
    auto [d, e, f] = r;
    return a * e == b * d;
}
bool is_orthogonal_abc(LineABC l, LineABC r) {
    auto [a, b, c] = l;
    auto [d, e, f] = r;
    return a * d + b * e == 0;
}
bool line_intersect_abc(LineABC l, LineABC r) {
    return !is_parallel_abc(l, r) || normalize_line_abc(l) == normalize_line_abc(r);
}
#endif
