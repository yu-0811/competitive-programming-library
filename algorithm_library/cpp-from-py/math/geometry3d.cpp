#include "../../cpp/geometry3d.cpp"
// Python 版と同じ名前で、3 次元の演算とオーバーロードを呼び分ける。
using Point3D = point3d;
using Line3D = line3d;
using Plane3D = plane3d;
using Sphere3D = sphere3d;
using Circle3D = circle3d;
bool point_eq(Point3D p, Point3D q) {
    return p == q;
}
bool point_lt(Point3D p, Point3D q) {
    return p < q;
}
Point3D add(Point3D a, Point3D b) {
    return a + b;
}
Point3D sub(Point3D a, Point3D b) {
    return a - b;
}
Point3D mul(Point3D p, double k) {
    return p * k;
}
Point3D div(Point3D p, double k) {
    return p / k;
}
double length(Point3D p) {
    return abs(p);
}
Plane3D make_plane(Point3D a, Point3D b, Point3D c) {
    return {a, b, c};
}
Point3D projection_on_line(Point3D p, Line3D l) {
    return projection(p, l);
}
Point3D reflection_about_line(Point3D p, Line3D l) {
    return reflection(p, l);
}
Point3D projection_on_plane(Point3D p, Plane3D h) {
    return projection(p, h);
}
Point3D reflection_about_plane(Point3D p, Plane3D h) {
    return reflection(p, h);
}
bool is_parallel_lines(Line3D a, Line3D b) {
    return is_parallel(a, b);
}
bool is_orthogonal_lines(Line3D a, Line3D b) {
    return is_orthogonal(a, b);
}
bool is_parallel_line_plane(Line3D l, Plane3D h) {
    return is_parallel(l, h);
}
bool is_orthogonal_line_plane(Line3D l, Plane3D h) {
    return is_orthogonal(l, h);
}
bool is_parallel_planes(Plane3D a, Plane3D b) {
    return is_parallel(a, b);
}
bool is_orthogonal_planes(Plane3D a, Plane3D b) {
    return is_orthogonal(a, b);
}
