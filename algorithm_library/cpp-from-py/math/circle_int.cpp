#include "line_int.cpp"
// 参考 https://github.com/KentaroMatsushita/icpc_library/tree/main/src/geometry
struct circle {
    point C;
    ll r;

    circle() {}
    circle(point C, ll r) : C(C), r(r) { assert(r >= 0); }
};

i128 radius2(circle C) {
    assert(C.r >= 0);
    return (i128)C.r * C.r;
}

// 点 P と円 C の位置関係。-1: 内部, 0: 円周上, 1: 外部
int point_circle_relation(point P, circle C) {
    return sgn(dist2(P, C.C) - radius2(C));
}

// 点 P が円 C の円周上にあるか
bool point_on_circle(point P, circle C) {
    return point_circle_relation(P, C) == 0;
}

// 点 P が円 C の内部または円周上にあるか
bool point_in_circle(point P, circle C) {
    return point_circle_relation(P, C) <= 0;
}

// 直線 L と円 C の交点数。ゼロ長直線の場合は assert で落とす
int line_circle_intersection_count(line L, circle C) {
    i128 v2 = norm(vec(L));
    assert(v2 > 0);
    i128 cr = cross(C.C - L.A, vec(L));
    i128 x = cr * cr - radius2(C) * v2;
    if (x > 0) return 0;
    return x == 0 ? 1 : 2;
}

// 直線 L と円 C が交わるか。接する場合も true
bool line_circle_intersect(line L, circle C) {
    return line_circle_intersection_count(L, C) > 0;
}

// 線分 L と円 C の円周が交わるか。端点で接する場合も true
bool segment_circle_intersect(line L, circle C) {
    i128 r2 = radius2(C);
    i128 dA = dist2(L.A, C.C);
    i128 dB = dist2(L.B, C.C);
    if (L.A == L.B) return dA == r2;
    if (dA == r2 || dB == r2) return true;
    if (dA < r2 && dB < r2) return false;
    if ((dA < r2) != (dB < r2)) return true;

    point v = vec(L);
    i128 v2 = norm(v);
    assert(v2 > 0);
    if (dot(C.C - L.A, v) < 0 || dot(C.C - L.B, -v) < 0) return false;
    i128 cr = cross(C.C - L.A, v);
    return cr * cr <= r2 * v2;
}

// 2円 C1, C2 の交点数。完全に一致する場合は -1 を返す
int circle_intersection_count(circle C1, circle C2) {
    assert(C1.r >= 0 && C2.r >= 0);
    i128 d2 = dist2(C1.C, C2.C);
    if (d2 == 0) return C1.r == C2.r ? -1 : 0;

    i128 rd = C1.r > C2.r ? (i128)C1.r - C2.r : (i128)C2.r - C1.r;
    i128 rs = (i128)C1.r + C2.r;
    i128 diff2 = rd * rd;
    i128 sum2 = rs * rs;
    if (d2 < diff2 || sum2 < d2) return 0;
    if (d2 == diff2 || d2 == sum2) return 1;
    return 2;
}

// 2円 C1, C2 の円周が交わるか。完全に一致する場合も true
bool circle_intersect(circle C1, circle C2) {
    return circle_intersection_count(C1, C2) != 0;
}

// 2円 C1, C2 の共通接線の本数。完全に一致する場合は -1 を返す
int common_tangent_count(circle C1, circle C2) {
    assert(C1.r >= 0 && C2.r >= 0);
    i128 d2 = dist2(C1.C, C2.C);
    if (d2 == 0 && C1.r == C2.r) return -1;

    i128 rd = C1.r > C2.r ? (i128)C1.r - C2.r : (i128)C2.r - C1.r;
    i128 rs = (i128)C1.r + C2.r;
    i128 diff2 = rd * rd;
    i128 sum2 = rs * rs;
    if (d2 < diff2) return 0;
    if (d2 == diff2) return 1;
    if (d2 < sum2) return 2;
    if (d2 == sum2) return 3;
    return 4;
}

using Circle = circle;
