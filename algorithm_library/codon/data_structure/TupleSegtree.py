# template.py の bit_length を使う。
# Segtree.py を写経済みの場合の変更手順:
# 1. 使う成分数の Columns クラスを1つ追加する（2成分なら Columns2）。
# 2. segtree の __init__ 全体を、下の __init__ に差し替える。
# 3. add も使う場合は、下の「変更」と付けた2行を反映する。
# ほかのメソッドはそのまま使える。
# 呼び出し: segtree(v, op, (0, 0), Columns2)  # op に合う単位元を渡す


class Columns2:
    def add_items(s, a, b):
        return a[0] + b[0], a[1] + b[1]

    def __init__(self, n, e):
        self.a = [e[0]] * n
        self.b = [e[1]] * n

    def __getitem__(s, i):
        return s.a[i], s.b[i]

    def __setitem__(s, i, x):
        s.a[i], s.b[i] = x


class Columns3:
    def add_items(s, a, b):
        return a[0] + b[0], a[1] + b[1], a[2] + b[2]

    def __init__(self, n, e):
        self.a = [e[0]] * n
        self.b = [e[1]] * n
        self.c = [e[2]] * n

    def __getitem__(s, i):
        return s.a[i], s.b[i], s.c[i]

    def __setitem__(s, i, x):
        s.a[i], s.b[i], s.c[i] = x


class TupleSegtree:  # すべて 0-index
    # 変更: __init__ 全体を差し替える。
    # columns に使うクラスを直接指定する。
    def __init__(self, v, op, e, columns):
        self.n = len(v)
        z = self.z = 1 << bit_length(max(1, self.n) - 1)
        self.e = e
        self.op = op
        d = self.d = columns(2 * z, e)  # [e] のリストを Columns に置き換える
        for i, value in enumerate(v, z):  # Columns はスライス代入できないので1点ずつ
            d[i] = value
        for i in range(z - 1, 0, -1):
            d[i] = op(d[2 * i], d[2 * i + 1])

    def _rebuild(s, p):
        d, op = s.d, s.op
        while p > 1:
            p >>= 1
            d[p] = op(d[2 * p], d[2 * p + 1])

    # 1 点更新
    def set(s, p, x):
        assert 0 <= p < s.n
        p += s.z
        s.d[p] = x
        s._rebuild(p)

    # 1 点加算（タプルの成分ごとに加算）
    def add(s, p, x):
        assert 0 <= p < s.n
        assert len(x) == len(s.e)  # 変更: この行を追加
        p += s.z
        s.d[p] = s.d.add_items(s.d[p], x)
        s._rebuild(p)

    # 元の配列の p 番目の要素を取得
    def get(s, p):
        assert 0 <= p < s.n
        return s.d[p + s.z]

    # [l,r) の演算結果を返す
    def prod(s, l, r):
        assert 0 <= l <= r <= s.n
        if l == r:
            return s.e
        d, op = s.d, s.op
        sml = smr = s.e
        l += s.z
        r += s.z
        while l < r:
            if l & 1:
                sml = op(sml, d[l])
                l += 1
            if r & 1:
                smr = op(d[r - 1], smr)
            l >>= 1
            r >>= 1
        return op(sml, smr)

    # 全区間の演算結果を返す
    def all_prod(s):
        return s.d[1]

    def max_right(s, l, check):
        """check(prod(l, r)) を満たす最大の r。check(e) が真で単調であること。"""
        assert 0 <= l <= s.n
        assert check(s.e)
        if l == s.n:
            return s.n
        d, op, z = s.d, s.op, s.z
        l += z
        sm = s.e
        while True:
            while l % 2 == 0:
                l >>= 1
            nxt = op(sm, d[l])
            if not check(nxt):
                while l < z:
                    l *= 2
                    nxt = op(sm, d[l])
                    if check(nxt):
                        sm = nxt
                        l += 1
                return l - z
            sm = nxt
            l += 1
            if (l & -l) == l:
                return s.n

    def min_left(s, r, check):
        """check(prod(l, r)) を満たす最小の l。check(e) が真で単調であること。"""
        assert 0 <= r <= s.n
        assert check(s.e)
        if r == 0:
            return 0
        d, op, z = s.d, s.op, s.z
        r += z
        sm = s.e
        while True:
            r -= 1
            while r > 1 and r % 2:
                r >>= 1
            nxt = op(d[r], sm)
            if not check(nxt):
                while r < z:
                    r = 2 * r + 1
                    nxt = op(d[r], sm)
                    if check(nxt):
                        sm = nxt
                        r -= 1
                return r + 1 - z
            sm = nxt
            if (r & -r) == r:
                return 0

    # print(seg) で葉の値（元の配列）を表示する
    def __str__(s):
        return str([s.get(i) for i in range(s.n)])
