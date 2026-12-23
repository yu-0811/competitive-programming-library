#include "line_int.cpp"
using Polygon = vector<Point>;
constexpr int _OUT = 0, _ON = 1, _IN = 2;
int contains(const Polygon& Q, const point& p) {
    bool in = false;
    for (size_t i = 0; i < Q.size(); i++) {
        point a = Q[i] - p, b = Q[(i + 1) % Q.size()] - p;
        if (a.y > b.y) swap(a, b);
        if (a.y <= 0 && 0 < b.y && cross(a, b) < 0) in = !in;
        if (cross(a, b) == 0 && dot(a, b) <= 0) return _ON;
    }
    return in ? _IN : _OUT;
}
