# Codon の % は負の余りを返し得るので [0, mod) にそろえる。
def _matrix_mod(x: int, mod: int):
    if 0 <= x < mod:
        return x
    r = x % mod
    return r + mod if r < 0 else r


# 右辺は各要素が 30 ビットに収まればそのまま使う。
# それ以外は剰余を取る。行列同士の積では全行で使い回す。
def _matrix_rhs(M: list[list[int]], mod: int):
    if mod > 1 << 30:
        return M
    mask = 0
    for row in M:
        assert len(row) == len(M[0])
        for x in row:
            mask |= x
    if 0 <= mask < 1 << 30:
        return M
    return [[_matrix_mod(x, mod) for x in row] for row in M]


def _vec_mul(v: list[int], M: list[list[int]], mod: int):
    k = len(v)
    assert k == len(M)
    n = len(M[0]) if M else 0
    res = [0] * n
    if mod > 1 << 30:
        # 64 ビットに積和が収まらない場合も、入力を狭い型に切り詰めない。
        for i in range(k):
            if v[i]:
                a, row = Int[128](v[i]), M[i]
                for j in range(n):
                    t = Int[128](res[j]) + a * Int[128](row[j])
                    r = int(t % Int[128](mod))
                    res[j] = r + mod if r < 0 else r
        return res

    # 4 項の和は bound 未満。累積値も bound 未満に保つと、
    # 加算直後でも 2**63 未満になり、剰余演算を最後の 1 回にできる。
    bound = mod << 32
    out = res.arr.ptr
    rem = k & 3
    for i in range(rem):
        a = _matrix_mod(v[i], mod)
        row = M[i].arr.ptr
        for j in range(n):
            out[j] += a * row[j]
    for i in range(rem, k, 4):
        a, b = _matrix_mod(v[i], mod), _matrix_mod(v[i + 1], mod)
        c, d = _matrix_mod(v[i + 2], mod), _matrix_mod(v[i + 3], mod)
        if a or b or c or d:
            A, B = M[i].arr.ptr, M[i + 1].arr.ptr
            C, D = M[i + 2].arr.ptr, M[i + 3].arr.ptr
            for j in range(n):
                t = out[j] + a*A[j] + b*B[j] + c*C[j] + d*D[j]
                out[j] = t - bound if t >= bound else t
    for j in range(n):
        out[j] %= mod
    return res


# 行ベクトル v と行列 M の積。M は長方形でもよい。
def vec_mul(v: list[int], M: list[list[int]], mod: int):
    assert mod > 0
    return _vec_mul(v, _matrix_rhs(M, mod), mod)


# 行列 A と行列 B の積を返す
def mat_mul(A: list[list[int]], B: list[list[int]], mod: int):
    assert mod > 0
    rhs = _matrix_rhs(B, mod)
    return [_vec_mul(row, rhs, mod) for row in A]


# 行列累乗 M^K
def mat_pow(M: list[list[int]], K: int, mod: int):
    assert mod > 0
    res = []
    while K > 0:
        if K & 1:
            if not res:
                # 最初の単位行列との積は、剰余を取ったコピーで置き換える
                res = [[_matrix_mod(x, mod) for x in row] for row in M]
            else:
                res = mat_mul(M, res, mod)
        K >>= 1
        if K:
            M = mat_mul(M, M, mod)

    if not res:
        res = [[0] * len(M) for _ in range(len(M))]
        for i in range(len(M)):
            res[i][i] = 1 % mod
    return res
