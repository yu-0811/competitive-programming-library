from math import log, sqrt


def isqrt(n: int) -> int:
    r = int(sqrt(float(n)))
    if r and r > n // r:
        return r - 1
    return r + 1 if r + 1 <= n // (r + 1) else r


def _prime_mul(a: UInt[64], b: UInt[64], n: UInt[64]) -> UInt[64]:
    return UInt[64](UInt[128](a) * UInt[128](b) % UInt[128](n))


def _prime_pow(a: UInt[64], d: UInt[64], n: UInt[64]) -> UInt[64]:
    one = UInt[64](1)
    value = one
    while d:
        if d & one:
            value = _prime_mul(value, a, n)
        d >>= one
        if d:
            a = _prime_mul(a, a, n)
    return value


# 小さい整数用の試し割り O(√n)
def is_prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    for d in range(3, isqrt(n) + 1, 2):
        if n % d == 0:
            return False
    return True


# 64 ビット整数用の決定的 Miller–Rabin。
# 判定 1 回につき O(k log n) 回の剰余乗算（k は基数の個数、最大 7）。
def is_prime64(n: int) -> bool:
    return n >= 2 and is_prime_u64(UInt[64](n))


def is_prime_u64(n: UInt[64]) -> bool:
    one = UInt[64](1)
    if n <= one:
        return False
    for p in (2, 3, 5, 7):
        if n % UInt[64](p) == UInt[64](0):
            return n == UInt[64](p)
    d = n - one
    r = int(d).__cttz__()
    d >>= UInt[64](r)
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a = UInt[64](base) % n
        if not a:
            continue
        x = _prime_pow(a, d, n)
        if x == one:
            continue
        for _ in range(r):
            if x == n - one:
                break
            x = _prime_mul(x, x, n)
        else:
            return False
    return True


# 最小素因数表の前計算。時間 O(N log log N)、空間 O(N)。
# 参考 https://atcoder.jp/contests/abc177/editorial/82
def init_factorization(N: int) -> list[int]:
    # N 以下の整数に対して最小の素因数を求める
    # D[i] = i の最小の素因数
    D = list(range(N + 1))
    for i in range(2, isqrt(N) + 1):
        if D[i] == i:
            for j in range(i * i, N + 1, i):
                if D[j] == j:
                    D[j] = i
    return D


# 1 <= x <= N を素因数分解する。1 回あたり最悪 O(log x)。
# ループ回数は重複を含む素因数の個数。
def factorization(x: int, D: list[int]) -> dict[int, int]:
    res: dict[int, int] = {}
    while x != 1:
        res[D[x]] = res.get(D[x], 0) + 1
        x //= D[x]
    return res


# エラトステネスの篩
# O (N log log N)
def eratosthenes(N: int):
    # 素数
    isprime = [i >= 2 for i in range(N + 1)]
    for p in range(2, isqrt(N) + 1):
        if isprime[p]:
            for j in range(p * p, N + 1, p):
                isprime[j] = False
    return [p for p in range(2, N + 1) if isprime[p]], isprime


# M 以下の素数リストを返す
# O(M log log M)
def res_primeList(M: int) -> list[int]:
    if M < 2:
        return []
    if M < 30:
        return [p for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29) if p <= M]
    root = isqrt(M)
    small = res_primeList(root)[4:]  # 11 以上 √M 以下の奇素数
    limit = (M + 1) // 2
    width = 1 << 15  # L1 キャッシュに収まる区間幅
    # 3, 5, 7 の倍数は周期 105 の初期パターンで一括消去する。
    pat = [byte(1)] * 105
    for p in (3, 5, 7):
        for i in range(p // 2, 105, p):
            pat[i] = byte(0)
    pat_buf = [byte(0)] * (width + 105)
    for i in range(width + 105):
        pat_buf[i] = pat[i % 105]
    flags = [byte(0)] * width
    next_idx = [p * p // 2 for p in small]
    est = int(float(M) / max(1.0, log(float(M)) - 1.15)) + 64
    res = List[int](est)
    res.append(2)
    res.append(3)
    res.append(5)
    res.append(7)
    flags_ptr = flags.arr.ptr
    pat_ptr = pat_buf.arr.ptr
    nsmall = len(small)
    for lo in range(1, limit, width):
        n = min(width, limit - lo)
        str.memcpy(flags_ptr, pat_ptr + (lo % 105), n)
        hi = lo + n
        for idx in range(nsmall):
            p = small[idx]
            j = next_idx[idx]
            if j >= hi:
                if p * p // 2 >= hi:
                    break
                continue
            j -= lo
            while j < n:
                flags_ptr[j] = byte(0)
                j += p
            next_idx[idx] = j + lo
        base = 2 * lo + 1
        for i in range(n):
            if flags_ptr[i] != byte(0):
                res.append(base + 2 * i)
    return res
