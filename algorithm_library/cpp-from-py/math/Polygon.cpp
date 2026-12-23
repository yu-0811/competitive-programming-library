#include "line.cpp"
using Polygon = vector<Point>;
constexpr int _OUT = 0, _ON = 1, _IN = 2;
int contains(const Polygon& Q, const Point& p) {
    bool in = false;
    for (size_t i = 0; i < Q.size(); i++) {
        Point a = Q[i] - p, b = Q[(i + 1) % Q.size()] - p;
        if (a.y > b.y) swap(a, b);
        if (a.y <= eps && eps < b.y && cross(a, b) < -eps) in = !in;
        if (abs(cross(a, b)) < eps && dot(a, b) <= eps) return _ON;
    }
    return in ? _IN : _OUT;
}
