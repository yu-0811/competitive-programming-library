#ifndef CPP_FROM_PY_LINE
#define CPP_FROM_PY_LINE
#include "../../cpp/line.cpp"
using LineABC = tuple<double, double, double>;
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
Point mul(Point a, double k) {
    return a * k;
}
Point div(Point a, double k) {
    return a / k;
}
double length(Point a) {
    return hypot(a.x, a.y);
}
Line line_from_abc(double a, double b, double c) {
    assert(a != 0 || b != 0);
    if (abs(a) > abs(b)) {
        double x = -c / a, t = max(1., abs(x));
        return {{x, 0}, {x - b / a * t, t}};
    }
    double y = -c / b, t = max(1., abs(y));
    return {{0, y}, {t, y - a / b * t}};
}
Line perpendicular_bisector(Point p, Point q) {
    assert(p != q);
    auto m = (p + q) * 0.5;
    return {m, m + rotate90(q - p)};
}
LineABC perpendicular_bisector_abc(Point p, Point q) {
    assert(p != q);
    auto d = q - p;
    return {d.x, d.y, -dot(d, (p + q) * 0.5)};
}
bool line_intersect_abc(LineABC l, LineABC r) {
    auto [a, b, c] = l;
    auto [d, e, f] = r;
    double u = hypot(a, b), v = hypot(d, e);
    assert(u > 0 && v > 0);
    a /= u;
    b /= u;
    c /= u;
    d /= v;
    e /= v;
    f /= v;
    if (abs(a * e - b * d) >= eps) return true;
    return abs(a * d + b * e > 0 ? c - f : c + f) < eps;
}
#endif
