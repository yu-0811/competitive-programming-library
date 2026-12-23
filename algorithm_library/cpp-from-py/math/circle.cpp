#include "line.cpp"
// 参考 https://github.com/KentaroMatsushita/icpc_library/tree/main/src/geometry
struct circle {
    point C;  // 中心
    double r; // 半径

    circle() {}
    circle(point C, double r) : C(C), r(r) {}
};

// 直線 L と円 C の交点。交点がない場合は assert で落とす
pair<point, point> line_circle_intersection(line L, circle C) {
    point P = projection(C.C, L);
    double d = point_line_distance(C.C, L);
    assert(d <= C.r + eps);
    double h = sqrt(max(0.0, C.r * C.r - d * d));
    point A = P + vec(L) / abs(vec(L)) * h;
    point B = P - vec(L) / abs(vec(L)) * h;
    return make_pair(A, B);
}

// 2円 C1, C2 の交点。交点がない場合や同心円の場合は assert で落とす
pair<point, point> circle_intersection(circle C1, circle C2) {
    double d = dist(C1.C, C2.C);
    assert(d > eps);
    assert(abs(C1.r - C2.r) <= d + eps && d <= C1.r + C2.r + eps);
    double m = (C1.r * C1.r - C2.r * C2.r + d * d) / (d * 2);
    point M = C1.C + (C2.C - C1.C) / d * m;
    double h = sqrt(max(0.0, C1.r * C1.r - m * m));
    point H = rotate90(C2.C - C1.C) / d * h;
    return make_pair(M - H, M + H);
}

// 点 P から円 C へ引いた 2 本の接線の接点。P が円の内側にある場合は assert で落とす
pair<point, point> circle_tangent(point P, circle C) {
    double d = dist(P, C.C);
    assert(C.r <= d + eps);
    double r = sqrt(max(0.0, d * d - C.r * C.r));
    return circle_intersection(C, circle(P, r));
}

// 2円 C1, C2 の共通接線
vector<line> common_tangent(circle C1, circle C2) {
    if (C1.r < C2.r) {
        swap(C1, C2);
    }
    double d = dist(C1.C, C2.C);
    vector<line> L;
    if (C1.r - C2.r <= d + eps) {
        if (C1.r - C2.r <= eps) {
            assert(d > eps);
            point D = rotate90(C2.C - C1.C) / d * C1.r;
            L.push_back(line(C1.C + D, C2.C + D));
            L.push_back(line(C1.C - D, C2.C - D));
        } else {
            double m = (C1.r - C2.r) * (C1.r - C2.r) / d;
            point M = C1.C + (C2.C - C1.C) / d * m;
            double h = sqrt(max(0.0, (C1.r - C2.r) * (C1.r - C2.r) - m * m));
            point H1 = M + rotate90(C2.C - C1.C) / d * h;
            point D1 = (H1 - C1.C) / dist(H1, C1.C) * C2.r;
            L.push_back(line(H1 + D1, C2.C + D1));
            point H2 = M - rotate90(C2.C - C1.C) / d * h;
            point D2 = (H2 - C1.C) / dist(H2, C1.C) * C2.r;
            L.push_back(line(H2 + D2, C2.C + D2));
        }
    }
    if (C1.r + C2.r <= d + eps) {
        assert(d > eps);
        double m = (C1.r + C2.r) * (C1.r + C2.r) / d;
        point M = C1.C + (C2.C - C1.C) / d * m;
        double h = sqrt(max(0.0, (C1.r + C2.r) * (C1.r + C2.r) - m * m));
        point H1 = M + rotate90(C2.C - C1.C) / d * h;
        point D1 = (H1 - C1.C) / dist(H1, C1.C) * C2.r;
        L.push_back(line(H1 - D1, C2.C - D1));
        point H2 = M - rotate90(C2.C - C1.C) / d * h;
        point D2 = (H2 - C1.C) / dist(H2, C1.C) * C2.r;
        L.push_back(line(H2 - D2, C2.C - D2));
    }
    return L;
}

using Circle = circle;
