import internal.static as _mda_static


def _mda_infer_shape(grid, shape: list[int]):
    if isinstance(grid, list) or isinstance(grid, tuple):
        shape.append(len(grid))
        if len(grid) > 0:
            _mda_infer_shape(grid[0], shape)


def _mda_check_shape(node, shape: list[int], depth: int):
    if isinstance(node, list[int]):
        assert len(node) == shape[depth]
    elif isinstance(node, list):
        assert len(node) == shape[depth]
        for sub in node:
            _mda_check_shape(sub, shape, depth + 1)
    elif isinstance(node, tuple):
        assert len(node) == shape[depth]
        if depth + 1 < len(shape):
            for sub in node:
                _mda_check_shape(sub, shape, depth + 1)


def _mda_fill_nomod(node, shape: list[int], depth: int, p: Ptr[int], pos: int) -> int:
    if isinstance(node, list[int]):
        n = len(node)
        assert n == shape[depth]
        row_p = node.arr.ptr
        acc = 0
        i = 0
        while i < n:
            acc += row_p[i]
            p[pos] = acc
            pos += 1
            i += 1
        return pos
    elif isinstance(node, list):
        assert len(node) == shape[depth]
        for sub in node:
            pos = _mda_fill_nomod(sub, shape, depth + 1, p, pos)
        return pos
    elif isinstance(node, tuple):
        assert len(node) == shape[depth]
        if depth + 1 == len(shape):
            acc = 0
            for x in node:
                acc += int(x)
                p[pos] = acc
                pos += 1
            return pos
        for sub in node:
            pos = _mda_fill_nomod(sub, shape, depth + 1, p, pos)
        return pos
    else:
        assert False
        return pos


def _mda_fill_mod(
    node, shape: list[int], depth: int, p: Ptr[int], pos: int, mod: int
) -> int:
    if isinstance(node, list[int]):
        n = len(node)
        assert n == shape[depth]
        row_p = node.arr.ptr
        acc = 0
        i = 0
        while i < n:
            acc = (acc + row_p[i]) % mod
            p[pos] = acc
            pos += 1
            i += 1
        return pos
    elif isinstance(node, list):
        assert len(node) == shape[depth]
        for sub in node:
            pos = _mda_fill_mod(sub, shape, depth + 1, p, pos, mod)
        return pos
    elif isinstance(node, tuple):
        assert len(node) == shape[depth]
        if depth + 1 == len(shape):
            acc = 0
            for x in node:
                acc = (acc + int(x)) % mod
                p[pos] = acc
                pos += 1
            return pos
        for sub in node:
            pos = _mda_fill_mod(sub, shape, depth + 1, p, pos, mod)
        return pos
    else:
        assert False
        return pos


class MultiDimAccumulate:
    """多次元累積和。2 次元以上の配列に対して矩形領域の総和を求める。

    座標 (coord, l, r) は各軸の 0-index を並べた長さ D の tuple / list (例: (i, j), (x, y, z))。
    query / prefix の区間は半開区間 [l[k], r[k])。
    総要素数を N = prod(shape) とすると、
    - 構築: O(D * N)
    - プレフィックス和 (prefix): O(D)
    - 矩形領域和 (query): O(D + 2^m) (m は l[k] > 0 となる軸の本数, m <= D)
    - 空間: O(N) (パディングなし)
    """

    d: int
    total: int
    mod: int
    shape: list[int]
    strides: list[int]
    s: list[int]
    _steps: list[int]

    def __init__(self, grid, mod: Optional[int] = None):
        """2 次元以上の多次元リスト / タプルから累積和を構築する。"""
        shape: list[int] = []
        _mda_infer_shape(grid, shape)
        d = len(shape)
        assert d >= 2, "grid must be at least 2-dimensional"
        m = 0
        if mod is not None:
            assert mod > 0
            m = mod
        self.d = d
        self.mod = m
        self.shape = shape

        strides = [0] * d
        stride = 1
        for k in range(d - 1, -1, -1):
            strides[k] = stride
            stride *= shape[k]
        self.strides = strides
        self.total = stride
        self._steps = [0] * d

        s = List[int](stride)
        s.len = stride
        self.s = s
        if stride == 0:
            _mda_check_shape(grid, shape, 0)
            return

        p = s.arr.ptr
        if m == 0:
            _mda_fill_nomod(grid, shape, 0, p, 0)
            for k in range(d - 2, -1, -1):
                nk = shape[k]
                if nk <= 1:
                    continue
                step = strides[k]
                block = step * nk
                if block == stride:
                    i = step
                    while i < stride:
                        p[i] += p[i - step]
                        i += 1
                else:
                    base = 0
                    while base < stride:
                        end = base + block
                        i = base + step
                        while i < end:
                            p[i] += p[i - step]
                            i += 1
                        base = end
        else:
            _mda_fill_mod(grid, shape, 0, p, 0, m)
            for k in range(d - 2, -1, -1):
                nk = shape[k]
                if nk <= 1:
                    continue
                step = strides[k]
                block = step * nk
                if block == stride:
                    i = step
                    while i < stride:
                        v = p[i] + p[i - step]
                        if v >= m:
                            v -= m
                        p[i] = v
                        i += 1
                else:
                    base = 0
                    while base < stride:
                        end = base + block
                        i = base + step
                        while i < end:
                            v = p[i] + p[i - step]
                            if v >= m:
                                v -= m
                            p[i] = v
                            i += 1
                        base = end

    def index(self, coord) -> int:
        """0-index の座標 coord を内部の 1 次元インデックスに変換する。"""
        d = self.d
        assert len(coord) == d
        sh = self.shape.arr.ptr
        st = self.strides.arr.ptr
        idx = 0
        for k in range(d):
            c = coord[k]
            assert 0 <= c < sh[k]
            idx += c * st[k]
        return idx

    def prefix(self, r) -> int:
        """半開領域 [0, r[0]) x ... x [0, r[D-1]) の総和を O(D) で返す。"""
        d = self.d
        assert len(r) == d
        sh = self.shape.arr.ptr
        st = self.strides.arr.ptr
        idx = 0
        for k in range(d):
            rk = r[k]
            assert 0 <= rk <= sh[k]
            if rk == 0:
                return 0
            idx += (rk - 1) * st[k]
        return self.s.arr.ptr[idx]

    def _eval(self, idx: int, m: int) -> int:
        p = self.s.arr.ptr
        steps = self._steps.arr.ptr
        ans = 0
        if m == 0:
            ans = p[idx]
        elif m == 1:
            ans = p[idx] - p[idx + steps[0]]
        elif m == 2:
            s0 = steps[0]
            s1 = steps[1]
            ans = p[idx] - p[idx + s0] - p[idx + s1] + p[idx + s0 + s1]
        elif m == 3:
            s0 = steps[0]
            s1 = steps[1]
            s2 = steps[2]
            i0 = idx + s0
            i1 = idx + s1
            ans = (
                p[idx]
                - p[i0]
                - p[i1]
                - p[idx + s2]
                + p[i0 + s1]
                + p[i0 + s2]
                + p[i1 + s2]
                - p[i0 + s1 + s2]
            )
        else:
            # Gray code 順に 2^m 個の頂点を 4 手ずつ展開して巡回する。
            ans = p[idx]
            s0 = steps[0]
            s1 = steps[1]
            limit = 1 << m
            t = 4
            while t < limit:
                idx += s0
                s0 = -s0
                ans -= p[idx]
                idx += s1
                s1 = -s1
                ans += p[idx]
                idx += s0
                s0 = -s0
                ans -= p[idx]
                b = t.__cttz__()
                step = steps[b]
                idx += step
                steps[b] = -step
                ans += p[idx]
                t += 4
            idx += s0
            ans -= p[idx]
            idx += s1
            ans += p[idx]
            ans -= p[idx - s0]

        mod = self.mod
        if mod != 0:
            ans %= mod
        return ans

    def query(self, l, r) -> int:
        """半開領域 [l[0], r[0]) x ... x [l[D-1], r[D-1]) の総和を返す。"""
        if isinstance(l, tuple) and isinstance(r, tuple):
            if _mda_static.len(l) == 2 and _mda_static.len(r) == 2:
                assert self.d == 2
                r1, c1 = l[0], l[1]
                r2, c2 = r[0], r[1]
                sh = self.shape.arr.ptr
                assert 0 <= r1 <= r2 <= sh[0] and 0 <= c1 <= c2 <= sh[1]
                if r1 == r2 or c1 == c2:
                    return 0
                st0 = self.strides.arr.ptr[0]
                idx = (r2 - 1) * st0 + (c2 - 1)
                p = self.s.arr.ptr
                ans = p[idx]
                if r1 != 0:
                    dr = (r2 - r1) * st0
                    ans -= p[idx - dr]
                    if c1 != 0:
                        dc = c2 - c1
                        ans += p[idx - dr - dc] - p[idx - dc]
                elif c1 != 0:
                    ans -= p[idx - (c2 - c1)]
                mod = self.mod
                if mod != 0:
                    ans %= mod
                return ans
            elif _mda_static.len(l) == 3 and _mda_static.len(r) == 3:
                assert self.d == 3
                x1, y1, z1 = l[0], l[1], l[2]
                x2, y2, z2 = r[0], r[1], r[2]
                sh = self.shape.arr.ptr
                assert (
                    0 <= x1 <= x2 <= sh[0]
                    and 0 <= y1 <= y2 <= sh[1]
                    and 0 <= z1 <= z2 <= sh[2]
                )
                if x1 == x2 or y1 == y2 or z1 == z2:
                    return 0
                st = self.strides.arr.ptr
                st0, st1 = st[0], st[1]
                idx = (x2 - 1) * st0 + (y2 - 1) * st1 + (z2 - 1)
                steps = self._steps.arr.ptr
                m = 0
                if x1 != 0:
                    steps[m] = (x1 - x2) * st0
                    m += 1
                if y1 != 0:
                    steps[m] = (y1 - y2) * st1
                    m += 1
                if z1 != 0:
                    steps[m] = z1 - z2
                    m += 1
                return self._eval(idx, m)

        d = self.d
        assert len(l) == d and len(r) == d
        sh = self.shape.arr.ptr
        st_p = self.strides.arr.ptr
        steps = self._steps.arr.ptr

        idx = 0
        m = 0
        for k in range(d):
            lk = l[k]
            rk = r[k]
            assert 0 <= lk <= rk <= sh[k]
            if lk == rk:
                return 0
            st = st_p[k]
            idx += (rk - 1) * st
            if lk != 0:
                steps[m] = (lk - rk) * st
                m += 1
        return self._eval(idx, m)

    def query_closed(self, l, r) -> int:
        """閉領域 [l[0], r[0]] x ... x [l[D-1], r[D-1]] の総和を返す。"""
        if isinstance(l, tuple) and isinstance(r, tuple):
            if _mda_static.len(l) == 2 and _mda_static.len(r) == 2:
                assert self.d == 2
                r1, c1 = l[0], l[1]
                r2, c2 = r[0], r[1]
                sh = self.shape.arr.ptr
                assert 0 <= r1 <= r2 < sh[0] and 0 <= c1 <= c2 < sh[1]
                st0 = self.strides.arr.ptr[0]
                idx = r2 * st0 + c2
                p = self.s.arr.ptr
                ans = p[idx]
                if r1 != 0:
                    dr = (r2 - r1 + 1) * st0
                    ans -= p[idx - dr]
                    if c1 != 0:
                        dc = c2 - c1 + 1
                        ans += p[idx - dr - dc] - p[idx - dc]
                elif c1 != 0:
                    ans -= p[idx - (c2 - c1 + 1)]
                mod = self.mod
                if mod != 0:
                    ans %= mod
                return ans
            elif _mda_static.len(l) == 3 and _mda_static.len(r) == 3:
                assert self.d == 3
                x1, y1, z1 = l[0], l[1], l[2]
                x2, y2, z2 = r[0], r[1], r[2]
                sh = self.shape.arr.ptr
                assert (
                    0 <= x1 <= x2 < sh[0]
                    and 0 <= y1 <= y2 < sh[1]
                    and 0 <= z1 <= z2 < sh[2]
                )
                st = self.strides.arr.ptr
                st0, st1 = st[0], st[1]
                idx = x2 * st0 + y2 * st1 + z2
                steps = self._steps.arr.ptr
                m = 0
                if x1 != 0:
                    steps[m] = (x1 - x2 - 1) * st0
                    m += 1
                if y1 != 0:
                    steps[m] = (y1 - y2 - 1) * st1
                    m += 1
                if z1 != 0:
                    steps[m] = z1 - z2 - 1
                    m += 1
                return self._eval(idx, m)

        d = self.d
        assert len(l) == d and len(r) == d
        sh = self.shape.arr.ptr
        st_p = self.strides.arr.ptr
        steps = self._steps.arr.ptr

        idx = 0
        m = 0
        for k in range(d):
            lk = l[k]
            rk = r[k]
            assert 0 <= lk <= rk < sh[k]
            st = st_p[k]
            idx += rk * st
            if lk != 0:
                steps[m] = (lk - rk - 1) * st
                m += 1
        return self._eval(idx, m)
