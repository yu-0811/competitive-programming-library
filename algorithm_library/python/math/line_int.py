from math import gcd
from typing import Optional

Point = tuple[int, int]
Line = tuple[Point, Point]
LineABC = tuple[int, int, int]  # ax + by + c = 0


# 符号を返す。正: 1, 負: -1, 0: 0
def sgn(x: int) -> int:
    return (x > 0) - (x < 0)


# 2点・2ベクトルが等しいか
def point_eq(p: Point, q: Point) -> bool:
    return p[0] == q[0] and p[1] == q[1]


# set/sort 用の辞書順比較
def point_lt(p: Point, q: Point) -> bool:
    if p[0] != q[0]:
        return p[0] < q[0]
    return p[1] < q[1]


# ベクトル p + q
def add(p: Point, q: Point) -> Point:
    return p[0] + q[0], p[1] + q[1]


# ベクトル p - q
def sub(p: Point, q: Point) -> Point:
    return p[0] - q[0], p[1] - q[1]


# ベクトル p の整数 k 倍
def mul(p: Point, k: int) -> Point:
    return p[0] * k, p[1] * k


# 直線・線分 l の方向ベクトル B - A
def vec(l: Line) -> Point:
    return sub(l[1], l[0])


# 内積
def dot(p: Point, q: Point) -> int:
    return p[0] * q[0] + p[1] * q[1]


# 外積
def cross(p: Point, q: Point) -> int:
    return p[0] * q[1] - p[1] * q[0]


# ベクトルの長さの 2 乗
def norm(p: Point) -> int:
    return dot(p, p)


# 2点間距離の 2 乗
def dist2(p: Point, q: Point) -> int:
    return norm(sub(p, q))


# 反時計回りに 90 度回転
def rotate90(p: Point) -> Point:
    return -p[1], p[0]


# 点 c が有向線分 ab に対してどの位置にあるか
# 1: 反時計回り, -1: 時計回り, 2: a-b-c, -2: c-a-b, 0: a-c-b
def ccw(a: Point, b: Point, c: Point) -> int:
    ab = sub(b, a)
    ac = sub(c, a)
    cr = cross(ab, ac)
    if cr > 0:
        return 1
    if cr < 0:
        return -1
    if dot(ab, ac) < 0:
        return 2
    if norm(ab) < norm(ac):
        return -2
    return 0


# 異なる 2 点を通る直線を係数形式に変換する
def line_to_abc(l: Line) -> LineABC:
    assert not point_eq(*l)
    dx, dy = vec(l)
    return dy, -dx, -cross(l[0], l[1])


# 同一直線が同じタプルになるよう、係数を互いに素にして最初の非零係数を正にする
def normalize_line_abc(l: LineABC) -> LineABC:
    a, b, c = l
    assert a != 0 or b != 0
    g = gcd(a, b, c)
    if a < 0 or (a == 0 and b < 0):
        g = -g
    return a // g, b // g, c // g


# ax + by + c = 0 を直線上の 2 格子点に変換する。格子点がなければ None
def line_from_abc(a: int, b: int, c: int) -> Optional[Line]:
    g = gcd(a, b)
    assert g != 0
    if c % g != 0:
        return None
    a, b, c = a // g, b // g, c // g
    if b == 0:
        x = -c // a
        return (x, 0), (x, 1)
    # ax ≡ -c (mod |b|) を解き、方向ベクトル (b, -a) だけ移動する
    x = -c * pow(a, -1, abs(b)) % abs(b)
    y = (-c - a * x) // b
    return (x, y), (x + b, y - a)


# 点 p が直線 l 上にあるか
def point_on_line(p: Point, l: Line) -> bool:
    return cross(sub(p, l[0]), vec(l)) == 0


# 点 p が係数形式の直線 l 上にあるか
def point_on_line_abc(p: Point, l: LineABC) -> bool:
    a, b, c = l
    return a * p[0] + b * p[1] + c == 0


# 点 p が線分 l 上にあるか
def point_on_segment(p: Point, l: Line) -> bool:
    return point_on_line(p, l) and dot(sub(p, l[0]), sub(p, l[1])) <= 0


# 異なる 2 点 p, q を結ぶ線分の垂直二等分線 ax + by + c = 0 の (a, b, c) を返す
# 直線上に格子点がない場合もあるため、整数係数で表す
def perpendicular_bisector_abc(p: Point, q: Point) -> LineABC:
    assert not point_eq(p, q)
    dx, dy = sub(q, p)
    return 2 * dx, 2 * dy, norm(p) - norm(q)


# 2直線が平行か
def is_parallel(l1: Line, l2: Line) -> bool:
    return cross(vec(l1), vec(l2)) == 0


# 係数形式の 2 直線が平行か
def is_parallel_abc(l1: LineABC, l2: LineABC) -> bool:
    return l1[0] * l2[1] == l1[1] * l2[0]


# 2直線が直交するか
def is_orthogonal(l1: Line, l2: Line) -> bool:
    return dot(vec(l1), vec(l2)) == 0


# 係数形式の 2 直線が直交するか
def is_orthogonal_abc(l1: LineABC, l2: LineABC) -> bool:
    return l1[0] * l2[0] + l1[1] * l2[1] == 0


# 2直線が共通点を持つか。一致する場合も True
def line_intersect(l1: Line, l2: Line) -> bool:
    return not is_parallel(l1, l2) or point_on_line(l1[0], l2)


# 係数形式の 2 直線が共通点を持つか。一致する場合も True
def line_intersect_abc(l1: LineABC, l2: LineABC) -> bool:
    if not is_parallel_abc(l1, l2): # 同一直線なら
        return True
    a, b, c = l1
    d, e, f = l2
    return a * f == c * d and b * f == c * e


# 2線分が交差するか。端点で接する場合も True
def segment_intersect(l1: Line, l2: Line) -> bool:
    return (
        ccw(l1[0], l1[1], l2[0]) * ccw(l1[0], l1[1], l2[1]) <= 0
        and ccw(l2[0], l2[1], l1[0]) * ccw(l2[0], l2[1], l1[1]) <= 0
    )
