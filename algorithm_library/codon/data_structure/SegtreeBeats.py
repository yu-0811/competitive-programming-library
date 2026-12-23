# template.py の bit_length を使う。
from bisect import bisect_left, bisect_right

# 区間 chmin / chmax / 加算 / 代入と区間 sum / min / max。0-index、半開区間 [l, r)。
# seg = SegtreeBeats(a)
# seg.range_chmin(l, r, x); seg.range_chmax(l, r, x); seg.range_add(l, r, x)
# seg.range_update(l, r, x); seg.range_sum(l, r); seg.range_min(l, r); seg.range_max(l, r)
# seg.set(i, x); seg.get(i); seg.all_sum(); seg.all_min(); seg.all_max()
# 要素と更新値は (-inf, inf) に収める。区間和と遅延加算は符号付き 64 ビットの範囲で扱う。


# 木の各節点は [l, r) を担当し、葉だけが raw の値を直接参照する。
# add が未伝播ならまず足し、clip が立っていれば次に [lo, hi] に収める。
# lo == hi のときは子や raw の状態を無視して区間全体がその値になる。
class _BeatsNode:
    l: int
    r: int
    left: Optional[_BeatsNode]
    right: Optional[_BeatsNode]
    inf: int
    lo: int
    hi: int
    lo2: int
    hi2: int
    nlo: int
    nhi: int
    total: int
    add: int
    clip: bool

    def __init__(self, l: int, r: int, inf: int,
                 left: Optional[_BeatsNode] = None, right: Optional[_BeatsNode] = None):
        self.l, self.r, self.inf = l, r, inf
        self.left, self.right = left, right
        self.add = 0
        self.clip = False

    # lo, hi は常に正確。nlo > 0 は第2極値まで確定、-1 は和まで、0 は和も未確定。
    def flat(s, x):
        n = s.r - s.l
        s.lo = s.hi = x
        s.lo2, s.hi2 = s.inf, -s.inf
        s.nlo = s.nhi = n
        s.total = x * n
        s.add = 0
        s.clip = False

    def shift(s, x):
        if s.lo == s.hi:
            s.flat(s.lo + x)
            return
        s.lo += x
        s.hi += x
        if s.nlo:
            s.total += (s.r - s.l) * x
            if s.nlo > 0:
                s.lo2 += x
                s.hi2 += x
        s.add += x

    def cap(s, x):
        if s.hi <= x:
            return
        if x <= s.lo:
            s.flat(x)
            return
        if s.nlo > 0 and x > s.hi2:
            s.total += (x - s.hi) * s.nhi
            if s.lo2 == s.hi:
                s.lo2 = x
        elif s.nlo > 0 and x <= s.lo2:
            s.nhi = s.r - s.l - s.nlo
            s.total = s.lo * s.nlo + x * s.nhi
            s.lo2, s.hi2 = x, s.lo
        else:
            s.nlo = 0
        s.hi = x
        s.clip = True

    def floor(s, x):
        if s.lo >= x:
            return
        if x >= s.hi:
            s.flat(x)
            return
        if s.nlo > 0 and x < s.lo2:
            s.total += (x - s.lo) * s.nlo
            if s.hi2 == s.lo:
                s.hi2 = x
        elif s.nlo > 0 and x >= s.hi2:
            s.nlo = s.r - s.l - s.nhi
            s.total = x * s.nlo + s.hi * s.nhi
            s.lo2, s.hi2 = s.hi, x
        else:
            s.nlo = 0
        s.lo = x
        s.clip = True

    # 部分更新の境界でのみ使う。加算と上下限を一度に合成し、集約は後回しにする。
    def fuse(s, d, lo, hi):
        a, b = s.lo + d, s.hi + d
        if b <= lo:
            s.flat(lo)
        elif a >= hi:
            s.flat(hi)
        elif a == b:
            s.flat(a)
        else:
            if a < lo:
                a = lo
            if b > hi:
                b = hi
            s.lo, s.hi = a, b
            s.add += d
            s.clip = True
            s.nlo = 0

    def clamp(s, lo, hi):
        # 上位1種類だけが残る場合は下限から処理し、個数を失わない。
        if s.nlo > 0 and s.hi2 <= lo:
            s.floor(lo)
            s.cap(hi)
        else:
            s.cap(hi)
            s.floor(lo)

    def push(s, updating):
        lo, hi, d, clip = s.lo, s.hi, s.add, s.clip
        for c in (unwrap(s.left), unwrap(s.right)):
            if lo == hi:
                c.flat(lo)
            elif updating and clip:
                c.fuse(d, lo, hi)
            else:
                if d:
                    c.shift(d)
                if clip:
                    c.clamp(lo, hi)
        s.add = 0
        s.clip = False

    def pull(s):
        a, b = unwrap(s.left), unwrap(s.right)
        s.total = a.total + b.total
        if a.lo < b.lo:
            s.lo = a.lo
            s.nlo = a.nlo
            s.lo2 = a.lo2 if a.lo2 < b.lo else b.lo
        elif a.lo > b.lo:
            s.lo = b.lo
            s.nlo = b.nlo
            s.lo2 = b.lo2 if b.lo2 < a.lo else a.lo
        else:
            s.lo = a.lo
            s.nlo = a.nlo + b.nlo
            s.lo2 = a.lo2 if a.lo2 < b.lo2 else b.lo2
        if a.hi > b.hi:
            s.hi = a.hi
            s.nhi = a.nhi
            s.hi2 = a.hi2 if a.hi2 > b.hi else b.hi
        elif a.hi < b.hi:
            s.hi = b.hi
            s.nhi = b.nhi
            s.hi2 = b.hi2 if b.hi2 > a.hi else a.hi
        else:
            s.hi = a.hi
            s.nhi = a.nhi + b.nhi
            s.hi2 = a.hi2 if a.hi2 > b.hi2 else b.hi2

    # 末端ブロックの完全な要約を復元する。raw 自体は書き換えない。
    def finish(s, raw):
        lo, hi, d = s.lo, s.hi, s.add
        lo2, hi2 = s.inf, -s.inf
        nlo = nhi = total = 0
        for i in range(s.l, s.r):
            v = raw[i] + d
            if v < lo:
                v = lo
            elif v > hi:
                v = hi
            if v == lo:
                nlo += 1
            elif v < lo2:
                lo2 = v
            if v == hi:
                nhi += 1
            elif v > hi2:
                hi2 = v
            total += v
        s.lo2, s.hi2 = lo2, hi2
        s.nlo, s.nhi = nlo, nhi
        s.total = total

    # 部分更新するブロックだけ遅延を反映し、第2極値の計算を省く。
    def edit(s, raw, l, r, x, op):
        lo, hi, d = s.lo, s.hi, s.add
        mn, mx, total = s.inf, -s.inf, 0
        for i in range(s.l, s.r):
            v = raw[i] + d
            if v < lo:
                v = lo
            elif v > hi:
                v = hi
            if l <= i < r:
                if op == 2:
                    v += x
                elif op == 3 or (op == 0 and v > x) or (op == 1 and v < x):
                    v = x
            if v < mn:
                mn = v
            if v > mx:
                mx = v
            raw[i] = v
            total += v
        if mn == mx:
            s.flat(mn)
        else:
            s.lo, s.hi, s.total = mn, mx, total
            s.add = 0
            s.clip = False
            s.nlo = -1


class _BeatsTree:
    _BLOCK: ClassVar[int] = 32
    _RUN_LIMIT: ClassVar[int] = 256
    raw: list[int]
    ends: list[int]
    vals: list[int]
    lower: int
    upper: int
    until: int
    todo: list[_BeatsNode]
    up: list[_BeatsNode]
    fix: list[_BeatsNode]
    root: _BeatsNode

    def __init__(self, raw: list[int], inf: int):
        self.raw = raw
        self.ends = []
        self.vals = []
        self.lower = self.upper = 0
        self.until = 1
        self.todo = []
        self.up = []
        self.fix = []
        n = len(raw)
        block = self._BLOCK
        level: list[_BeatsNode] = []
        for l in range(0, n, block):
            r = min(n, l + block)
            p = _BeatsNode(l, r, inf)
            a = raw[l:r]
            p.lo, p.hi = min(a), max(a)
            if p.lo == p.hi:
                p.flat(p.lo)
            else:
                p.finish(raw)
            level.append(p)
        while len(level) > 1:
            parents = []
            for i in range(1, len(level), 2):
                a, b = level[i - 1], level[i]
                p = _BeatsNode(a.l, b.r, inf, a, b)
                p.pull()
                parents.append(p)
            if len(level) & 1:
                parents.append(level[-1])
            level = parents
        self.root = level[0] if n else _BeatsNode(0, 0, inf)

    def _segments(s):
        # 左から (区間の右端, 値) を返す。隣り合う区間が同値でもよい。
        if s.ends:
            yield from zip(s.ends, s.vals)
            return
        if not s.raw:
            return
        todo = [s.root]
        while todo:
            p = todo.pop()
            if p.lo == p.hi:
                yield p.r, p.lo
            elif p.left is None:
                for i in range(p.l, p.r):
                    yield i + 1, min(p.hi, max(p.lo, s.raw[i] + p.add))
            else:
                if p.clip or p.add:
                    p.push(False)
                todo.append(unwrap(p.right))
                todo.append(unwrap(p.left))

    def _compress(s):
        # 同値の連続区間が少ないときだけ、木の代わりに短いリストを使う。
        # 数が多いと分かった時点で走査を打ち切る。
        ends, vals = [], []
        for r, v in s._segments():
            if vals and vals[-1] == v:
                ends[-1] = r
            else:
                if len(ends) == s._RUN_LIMIT:
                    return
                ends.append(r)
                vals.append(v)
        s.ends, s.vals = ends, vals
        s.lower, s.upper = s.root.lo, s.root.hi

    # 更新の op は 0: chmin, 1: chmax, 2: add, 3: 代入。
    # 安定分割を継続するか判断するため、部分更新の有無を返す。
    def change(s, l, r, x, op):
        if l == r:
            return False
        if not s.ends:
            s.until -= 1
            if s.until == 0:
                s._compress()
                s.until = 2 * s._RUN_LIMIT
            if not s.ends:
                return s._change_tree(l, r, x, op)
        # リスト使用中の lower, upper は全要素を含む保守的な上下界。
        # 片方の部分列が変化しない場合は二分探索も不要。
        if op == 0:
            if x >= s.upper:
                return False
            if x < s.lower:
                s.lower = x
        elif op == 1:
            if x <= s.lower:
                return False
            if x > s.upper:
                s.upper = x
        elif op == 2:
            if x > 0:
                s.upper = min(s.root.inf, s.upper + x)
            else:
                s.lower = max(-s.root.inf, s.lower + x)
        else:
            s.lower, s.upper = min(s.lower, x), max(s.upper, x)
        ends, vals = s.ends, s.vals
        i = bisect_right(ends, l)
        j = bisect_left(ends, r, i)
        if i == j:
            y = vals[i]
            if (op == 0 and y <= x) or (op == 1 and y >= x) or (op == 3 and y == x):
                return False
        # [l, r) の両端で分割。右端を先に処理すると i は変わらない。
        if ends[j] > r:
            ends.insert(j, r)
            vals.insert(j, vals[j])
        if l and (i == 0 or ends[i - 1] < l):
            ends.insert(i, l)
            vals.insert(i, vals[i])
            i += 1
            j += 1
        # 左の隣も含めて同値区間をまとめ、最後に右の隣との境界を確認。
        w = i
        changed = False
        for k in range(i, j + 1):
            v = vals[k]
            if op == 2:
                v += x
                changed = True
            elif op == 3 or (op == 0 and v > x) or (op == 1 and v < x):
                v = x
                changed = True
            if w and v == vals[w - 1]:
                ends[w - 1] = ends[k]
            else:
                ends[w], vals[w] = ends[k], v
                w += 1
        if j + 1 < len(ends) and vals[w - 1] == vals[j + 1]:
            w -= 1
        if w <= j:
            del vals[w : j + 1]
            del ends[w : j + 1]
        if len(ends) > 2 * s._RUN_LIMIT:
            # 更新で増えた変化点だけ木に復元する。長さ N の再構築は行わない。
            s.ends, s.vals = [], []
            s.root.flat(vals[-1])
            a = 0
            for k in range(len(ends) - 1):
                s._change_tree(a, ends[k], vals[k], 3)
                a = ends[k]
        return changed and (l != 0 or r != s.root.r)

    def _query_runs(s, l, r, op):
        ends, vals = s.ends, s.vals
        i = bisect_right(ends, l)
        if r <= ends[i]:
            return (r - l) * vals[i] if op == 0 else vals[i]
        j = bisect_left(ends, r, i + 1)
        if op:
            return min(vals[i : j + 1]) if op == 1 else max(vals[i : j + 1])
        res = (ends[i] - l) * vals[i]
        for k in range(i + 1, j):
            res += (ends[k] - ends[k - 1]) * vals[k]
        return res + (r - ends[j - 1]) * vals[j]

    def _change_tree(s, l, r, x, op):
        root = s.root
        if (op == 0 and root.hi <= x) or (op == 1 and root.lo >= x):
            return False
        todo, up = s.todo, s.up
        todo.append(root)
        while todo:
            p = todo.pop()
            if (op == 0 and p.hi <= x) or (op == 1 and p.lo >= x):
                continue
            if l <= p.l and p.r <= r:
                if op == 0:
                    p.cap(x)
                elif op == 1:
                    p.floor(x)
                elif op == 2:
                    p.shift(x)
                else:
                    p.flat(x)
                continue
            if p.left is None:
                p.edit(s.raw, l, r, x, op)
                continue
            if p.clip or p.add or p.lo == p.hi:
                p.push(True)
            up.append(p)
            a = unwrap(p.left)
            if l < a.r:
                todo.append(a)
            if a.r < r:
                todo.append(unwrap(p.right))

        # 部分更新の祖先では第2極値を作り直さない。
        while up:
            p = up.pop()
            a, b = unwrap(p.left), unwrap(p.right)
            lo = a.lo if a.lo < b.lo else b.lo
            hi = a.hi if a.hi > b.hi else b.hi
            if lo == hi:
                p.flat(lo)
            else:
                p.lo, p.hi = lo, hi
                if a.nlo and b.nlo:
                    p.total = a.total + b.total
                    p.nlo = -1
                else:
                    p.nlo = 0
        return l != 0 or r != root.r

    def repair(s, node):
        # 和を求める区間に含まれる節点だけ、子から順に完全な要約へ戻す。
        fix = s.fix
        fix.append(node)
        i = 0
        while i < len(fix):
            p = fix[i]
            i += 1
            if p.left is None:
                p.finish(s.raw)
                continue
            if p.clip or p.add:
                p.push(False)
            for child in (unwrap(p.left), unwrap(p.right)):
                if child.nlo <= 0:
                    fix.append(child)
        while fix:
            p = fix.pop()
            if p.left is not None:
                p.pull()

    def ensure_sum(s):
        if not s.ends and not s.root.nlo:
            s.repair(s.root)

    # op = 0: sum, 1: min, 2: max
    def query(s, l, r, op):
        if s.ends:
            return s._query_runs(l, r, op)
        todo = s.todo
        todo.append(s.root)
        ans = 0 if op == 0 else s.root.inf if op == 1 else -s.root.inf
        while todo:
            p = todo.pop()
            lo, hi = p.lo, p.hi
            if l <= p.l and p.r <= r:
                if op == 0:
                    if not p.nlo:
                        s.repair(p)
                    ans += p.total
                elif op == 1:
                    if lo < ans:
                        ans = lo
                elif hi > ans:
                    ans = hi
                continue
            if lo == hi:
                if op == 0:
                    ans += (min(r, p.r) - max(l, p.l)) * lo
                elif op == 1:
                    if lo < ans:
                        ans = lo
                elif hi > ans:
                    ans = hi
                continue
            if p.left is None:
                for i in range(max(l, p.l), min(r, p.r)):
                    v = s.raw[i] + p.add
                    if v < lo:
                        v = lo
                    elif v > hi:
                        v = hi
                    if op == 0:
                        ans += v
                    elif op == 1:
                        if v < ans:
                            ans = v
                    elif v > ans:
                        ans = v
                continue
            if p.clip or p.add:
                p.push(False)
            a = unwrap(p.left)
            if l < a.r:
                todo.append(a)
            if a.r < r:
                todo.append(unwrap(p.right))
        return ans

    def values(s):
        res = []
        for r, v in s._segments():
            res.extend([v] * (r - len(res)))
        return res


class SegtreeBeats:
    """半開区間の chmin / chmax / 加算 / 代入、総和 / 最小値 / 最大値。

    構築・空間 O(N)。既定では更新 O(log N)、sum は必要な区間を復元するため
    単発最悪 O(N)。Q 操作の合計 O(N log N + Q log^2 N)。
    min / max / get は O(log N)、all_min / all_max は O(1)、文字列化は O(N)。
    eager=True は更新時に和まで確定させる。更新は単発最悪 O(N) になるが、
    range_sum は O(log N)、all_sum は O(1)。合計時間の上界は同じ。
    """

    def __init__(self, v: list[int], inf: int = 1 << 62, eager: bool = False):
        a = v.copy()
        self.n = n = len(a)
        self.inf = inf
        self._eager = eager
        self._rank: list[int] = []
        self._high: Optional[_BeatsTree] = None
        self._debt = 0
        self._limit = n // max(1, bit_length(n)) + 1

        # 初期値で安定分割し、累積個数で元の区間を各部分列の区間に変換する。
        # 同じ値の連続区間が半減するか、2 群の間隔が両群の幅の和より大きい場合だけ採用。
        if n >= 2:
            lo, hi = min(a), max(a)
            pivot = (lo + hi) // 2
            low_max, high_min = lo, hi
            prev = last_lo = last_hi = inf
            runs = projected = 0
            for x in a:
                if x != prev:
                    runs += 1
                    prev = x
                    if x <= pivot:
                        if x != last_lo:
                            last_lo = x
                            projected += 1
                        if x > low_max:
                            low_max = x
                    else:
                        if x != last_hi:
                            last_hi = x
                            projected += 1
                        if x < high_min:
                            high_min = x
            gap = high_min - low_max > (low_max - lo) + (hi - high_min)
            if 2 * projected <= runs or (gap and runs > 2):
                low, high, rank = [], [], [0]
                for x in a:
                    if x <= pivot:
                        low.append(x)
                    else:
                        high.append(x)
                    rank.append(len(low))
                self._rank = rank
                self._low = _BeatsTree(low, inf)
                self._high = _BeatsTree(high, inf)
                return
        self._low = _BeatsTree(a, inf)

    def _values(s):
        low = s._low.values()
        rank = s._rank
        if not rank:
            return low
        high = unwrap(s._high).values()
        values = []
        for i in range(s.n):
            k = rank[i]
            values.append(low[k] if k != rank[i + 1] else high[i - k])
        return values

    def _merge(s):
        s._low = _BeatsTree(s._values(), s.inf)
        s._rank = []
        s._high = None

    def _change(s, l, r, x, op):
        assert 0 <= l <= r <= s.n
        if l == r or (op == 2 and not x):
            return
        rank = s._rank
        if not rank:
            s._low.change(l, r, x, op)
        else:
            a, b = rank[l], rank[r]
            u = s._low.change(a, b, x, op)
            v = unwrap(s._high).change(l - a, r - b, x, op)
            # 両方で部分更新が続くと分割の利点が薄れるので、一度だけ元に戻す。
            if u and v:
                s._debt += 1
            elif u != v and s._debt:
                s._debt -= 1
        if s._eager:
            if rank and s._debt >= s._limit:
                s._merge()
            s._low.ensure_sum()
            if s._high is not None:
                unwrap(s._high).ensure_sum()

    def range_chmin(s, l, r, x):
        s._change(l, r, x, 0)

    def range_chmax(s, l, r, x):
        s._change(l, r, x, 1)

    def range_add(s, l, r, x):
        s._change(l, r, x, 2)

    def range_update(s, l, r, x):
        s._change(l, r, x, 3)

    def _query(s, l, r, op):
        assert 0 <= l <= r <= s.n
        if l == r:
            return 0 if op == 0 else s.inf if op == 1 else -s.inf
        rank = s._rank
        if not rank:
            return s._low.query(l, r, op)
        if op == 0 and s._debt >= s._limit:
            s._merge()
            return s._low.query(l, r, op)
        a, b = rank[l], rank[r]
        if a == b:
            return unwrap(s._high).query(l - a, r - b, op)
        u = s._low.query(a, b, op)
        if b - a == r - l:
            return u
        v = unwrap(s._high).query(l - a, r - b, op)
        if op == 0:
            return u + v
        return min(u, v) if op == 1 else max(u, v)

    def range_sum(s, l, r):
        return s._query(l, r, 0)

    def range_min(s, l, r):
        return s._query(l, r, 1)

    def range_max(s, l, r):
        return s._query(l, r, 2)

    def set(s, p, x):
        assert 0 <= p < s.n
        s._change(p, p + 1, x, 3)

    def get(s, p):
        assert 0 <= p < s.n
        return s._query(p, p + 1, 1)

    def all_sum(s):
        return s._query(0, s.n, 0)

    def all_min(s):
        return s._query(0, s.n, 1)

    def all_max(s):
        return s._query(0, s.n, 2)

    def __str__(s):
        return str(s._values())
