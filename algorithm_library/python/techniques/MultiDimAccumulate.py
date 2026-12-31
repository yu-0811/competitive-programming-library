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

    def __init__(self, grid, mod=None):
        """2 次元以上の多次元リスト / タプルから累積和を構築する。"""
        shape = []
        cur = grid
        while isinstance(cur, (list, tuple)):
            shape.append(len(cur))
            if not cur:
                break
            cur = cur[0]
        d = self.d = len(shape)
        assert d >= 2, "grid must be at least 2-dimensional"
        if mod is not None:
            assert mod > 0
        self.mod = mod
        self.shape = shape

        strides = [0] * d
        stride = 1
        for k in range(d - 1, -1, -1):
            strides[k] = stride
            stride *= shape[k]
        self.strides = strides
        self.total = stride
        self._steps = [0] * d

        level = grid
        for k in range(d - 2):
            nk1 = shape[k + 1]
            nxt = []
            extend = nxt.extend
            for row in level:
                assert isinstance(row, (list, tuple)) and len(row) == nk1
                extend(row)
            level = nxt

        s = self.s = [0] * stride
        nk_last = shape[-1]
        if stride == 0:
            for row in level:
                assert isinstance(row, (list, tuple)) and len(row) == nk_last
            return

        # 最終軸の累積和を平坦化と同時に計算する。
        pos = 0
        if mod is None:
            for row in level:
                assert isinstance(row, (list, tuple)) and len(row) == nk_last
                acc = 0
                for x in row:
                    acc += x
                    s[pos] = acc
                    pos += 1
            for k in range(d - 2, -1, -1):
                nk = shape[k]
                if nk <= 1:
                    continue
                step = strides[k]
                block = step * nk
                if block == stride:
                    for i in range(step, stride):
                        s[i] += s[i - step]
                else:
                    for base in range(0, stride, block):
                        end = base + block
                        for i in range(base + step, end):
                            s[i] += s[i - step]
        else:
            for row in level:
                assert isinstance(row, (list, tuple)) and len(row) == nk_last
                acc = 0
                for x in row:
                    acc = (acc + x) % mod
                    s[pos] = acc
                    pos += 1
            for k in range(d - 2, -1, -1):
                nk = shape[k]
                if nk <= 1:
                    continue
                step = strides[k]
                block = step * nk
                if block == stride:
                    for i in range(step, stride):
                        v = s[i] + s[i - step]
                        if v >= mod:
                            v -= mod
                        s[i] = v
                else:
                    for base in range(0, stride, block):
                        end = base + block
                        for i in range(base + step, end):
                            v = s[i] + s[i - step]
                            if v >= mod:
                                v -= mod
                            s[i] = v

    def index(self, coord) -> int:
        """0-index の座標 coord を内部の 1 次元インデックスに変換する。"""
        d = self.d
        assert len(coord) == d
        shape = self.shape
        strides = self.strides
        idx = 0
        for k in range(d):
            c = coord[k]
            assert 0 <= c < shape[k]
            idx += c * strides[k]
        return idx

    def prefix(self, r):
        """半開領域 [0, r[0]) x ... x [0, r[D-1]) の総和を O(D) で返す。"""
        d = self.d
        assert len(r) == d
        shape = self.shape
        strides = self.strides
        idx = 0
        for k in range(d):
            rk = r[k]
            assert 0 <= rk <= shape[k]
            if rk == 0:
                return 0
            idx += (rk - 1) * strides[k]
        return self.s[idx]

    def _eval(self, idx, m):
        s = self.s
        steps = self._steps
        if m == 0:
            ans = s[idx]
        elif m == 1:
            ans = s[idx] - s[idx + steps[0]]
        elif m == 2:
            s0 = steps[0]
            s1 = steps[1]
            ans = s[idx] - s[idx + s0] - s[idx + s1] + s[idx + s0 + s1]
        elif m == 3:
            s0 = steps[0]
            s1 = steps[1]
            s2 = steps[2]
            i0 = idx + s0
            i1 = idx + s1
            ans = (
                s[idx]
                - s[i0]
                - s[i1]
                - s[idx + s2]
                + s[i0 + s1]
                + s[i0 + s2]
                + s[i1 + s2]
                - s[i0 + s1 + s2]
            )
        else:
            # Gray code 順に 2^m 個の頂点を 4 手ずつ展開して巡回する。
            ans = s[idx]
            s0 = steps[0]
            s1 = steps[1]
            for t in range(4, 1 << m, 4):
                idx += s0
                s0 = -s0
                ans -= s[idx]
                idx += s1
                s1 = -s1
                ans += s[idx]
                idx += s0
                s0 = -s0
                ans -= s[idx]
                b = (t & -t).bit_length() - 1
                step = steps[b]
                idx += step
                steps[b] = -step
                ans += s[idx]
            idx += s0
            ans -= s[idx]
            idx += s1
            ans += s[idx]
            ans -= s[idx - s0]

        mod = self.mod
        return ans % mod if mod is not None else ans

    def query(self, l, r):
        """半開領域 [l[0], r[0]) x ... x [l[D-1], r[D-1]) の総和を返す。"""
        d = self.d
        assert len(l) == d and len(r) == d
        shape = self.shape
        strides = self.strides
        steps = self._steps

        idx = 0
        m = 0
        for k in range(d):
            lk = l[k]
            rk = r[k]
            assert 0 <= lk <= rk <= shape[k]
            if lk == rk:
                return 0
            st = strides[k]
            idx += (rk - 1) * st
            if lk:
                steps[m] = (lk - rk) * st
                m += 1
        return self._eval(idx, m)

    def query_closed(self, l, r):
        """閉領域 [l[0], r[0]] x ... x [l[D-1], r[D-1]] の総和を返す。"""
        d = self.d
        assert len(l) == d and len(r) == d
        shape = self.shape
        strides = self.strides
        steps = self._steps

        idx = 0
        m = 0
        for k in range(d):
            lk = l[k]
            rk = r[k]
            assert 0 <= lk <= rk < shape[k]
            st = strides[k]
            idx += rk * st
            if lk:
                steps[m] = (lk - rk - 1) * st
                m += 1
        return self._eval(idx, m)
