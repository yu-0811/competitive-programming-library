# template.py の bit_length を使う。
# 区間 chmin / chmax / 加算 / 更新と区間 sum / min / max（すべて 0-index、半開区間 [l, r)）。
# 計算量: 構築 O(N)、空間 O(N)。
#   chmin / chmax: 償却 O(log N)（加算併用時は償却 O(log^2 N)）。
#   加算 / 更新 / sum / min / max / set / get: O(log N)、all_sum: O(1)。
# 扱う要素と更新値は (-inf, inf) の範囲、区間和は 64-bit 符号付き整数の範囲にあること（既定 inf = 1 << 62）。
# seg = SegtreeBeats(a)
# seg.range_chmin(l, r, x); seg.range_chmax(l, r, x); seg.range_add(l, r, x)
# seg.range_update(l, r, x); seg.range_sum(l, r); seg.range_min(l, r); seg.range_max(l, r)


class SegtreeBeats:  # すべて 0-index
    def __init__(self, v: list[int], inf: int = 1 << 62):
        n = self.n = len(v)
        self.inf = inf
        self.log = bit_length(max(1, n) - 1)
        z = self.z = 1 << self.log
        n2 = 2 * z
        # 各ノード 8 要素を 1 本の int 配列に詰める（1 キャッシュライン = 64B）:
        # 0:max1, 1:max2, 2:maxc, 3:min1, 4:min2, 5:minc, 6:(ln<<1)|pend, 7:add
        d = self.d = [0, -inf, 1, 0, inf, 1, 2, 0] * n2
        sm = self.sm = [0] * n2
        self._st: list[int] = []
        self._up: list[int] = []
        for i, val in enumerate(v, z):
            j = i << 3
            d[j] = d[j + 3] = sm[i] = val
        for i in range(z - 1, 0, -1):
            d[(i << 3) + 6] = d[(i << 4) + 6] << 1
        self._update_nodes([i for i in range(1, z)])

    def _update_nodes(s, nodes: list[int]):
        d = s.d
        sm = s.sm
        while nodes:
            k = nodes.pop()
            c0 = k << 1
            p = k << 3
            l = p << 1
            r = l + 8
            sm[k] = sm[c0] + sm[c0 + 1]
            a1, b1 = d[l], d[r]
            if a1 > b1:
                d[p] = a1
                d[p + 2] = d[l + 2]
                a2 = d[l + 1]
                d[p + 1] = a2 if a2 > b1 else b1
            elif a1 < b1:
                d[p] = b1
                d[p + 2] = d[r + 2]
                b2 = d[r + 1]
                d[p + 1] = a1 if a1 > b2 else b2
            else:
                d[p] = a1
                d[p + 2] = d[l + 2] + d[r + 2]
                a2, b2 = d[l + 1], d[r + 1]
                d[p + 1] = a2 if a2 > b2 else b2
            a1, b1 = d[l + 3], d[r + 3]
            if a1 < b1:
                d[p + 3] = a1
                d[p + 5] = d[l + 5]
                a2 = d[l + 4]
                d[p + 4] = a2 if a2 < b1 else b1
            elif a1 > b1:
                d[p + 3] = b1
                d[p + 5] = d[r + 5]
                b2 = d[r + 4]
                d[p + 4] = a1 if a1 < b2 else b2
            else:
                d[p + 3] = a1
                d[p + 5] = d[l + 5] + d[r + 5]
                a2, b2 = d[l + 4], d[r + 4]
                d[p + 4] = a2 if a2 < b2 else b2

    def _apply_add(s, k: int, x: int):
        d = s.d
        p = k << 3
        s.sm[k] += x * (d[p + 6] >> 1)
        d[p] += x
        if d[p + 1] != -s.inf:
            d[p + 1] += x
        d[p + 3] += x
        if d[p + 4] != s.inf:
            d[p + 4] += x
        if k < s.z:
            d[p + 7] += x
            d[p + 6] |= 1

    def _apply_update(s, k: int, x: int):
        d = s.d
        p = k << 3
        ln = d[p + 6] >> 1
        s.sm[k] = x * ln
        d[p] = d[p + 3] = x
        d[p + 1] = -s.inf
        d[p + 4] = s.inf
        d[p + 2] = d[p + 5] = ln
        if k < s.z:
            d[p + 7] = 0
            d[p + 6] |= 1

    def _push(s, k: int):
        d = s.d
        p = k << 3
        lp = d[p + 6]
        if not (lp & 1):
            return
        d[p + 6] = lp ^ 1
        mx = d[p]
        mn = d[p + 3]
        c0 = k << 1
        inner = c0 < s.z
        sm = s.sm
        inf = s.inf
        ln = lp >> 2
        # 区間が一様なら子も同じ値に揃える（range_update 後の伝播も兼ねる）
        if mx == mn:
            d[p + 7] = 0
            sm_v = mx * ln
            c = c0
            q = p << 1
            while True:
                if d[q] != mx or d[q + 3] != mx:
                    sm[c] = sm_v
                    d[q] = d[q + 3] = mx
                    d[q + 1] = -inf
                    d[q + 4] = inf
                    d[q + 2] = d[q + 5] = ln
                    if inner:
                        d[q + 7] = 0
                        d[q + 6] |= 1
                if c != c0:
                    return
                c += 1
                q += 8
        a = d[p + 7]
        if a:
            d[p + 7] = 0
        c = c0
        q = p << 1
        while True:
            ch = False
            if a:
                sm[c] += a * ln
                d[q] += a
                if d[q + 1] != -inf:
                    d[q + 1] += a
                d[q + 3] += a
                if d[q + 4] != inf:
                    d[q + 4] += a
                if inner:
                    d[q + 7] += a
                    ch = True
            cmx = d[q]
            if mx < cmx:
                sm[c] += (mx - cmx) * d[q + 2]
                if d[q + 3] == cmx:
                    d[q + 3] = mx
                elif d[q + 4] == cmx:
                    d[q + 4] = mx
                d[q] = mx
                ch = True
            cmn = d[q + 3]
            if mn > cmn:
                sm[c] += (mn - cmn) * d[q + 5]
                if d[q] == cmn:
                    d[q] = mn
                elif d[q + 1] == cmn:
                    d[q + 1] = mn
                d[q + 3] = mn
                ch = True
            if ch and inner:
                d[q + 6] |= 1
            if c != c0:
                return
            c += 1
            q += 8

    def _push_path(s, p: int, start: int, stop: int):
        push = s._push
        for i in range(stop, start - 1, -1):
            push(p >> i)

    def _push_ancestors(s, l: int, r: int):
        left = l.__cttz__() + 1
        h = bit_length(l ^ (r - 1))
        s._push_path(l, left, s.log)
        s._push_path(r, r.__cttz__() + 1, min(s.log, max(left, h) - 1))

    def _collect_ancestors(s, l: int, r: int, up: list[int]):
        left = l.__cttz__() + 1
        right = r.__cttz__() + 1
        top = s.log + 1
        stop = max(bit_length(l ^ r), right)
        if stop > top:
            stop = top
        for i in range(top - 1, right - 1, -1):
            up.append(r >> i)
        for i in range(stop - 1, left - 1, -1):
            up.append(l >> i)

    # 区間 [l, r) の各要素を min(a[i], x) に更新（償却 O(log N)、加算併用時は O(log^2 N)）
    def range_chmin(s, l: int, r: int, x: int):
        assert 0 <= l <= r <= s.n
        d = s.d
        if l == r or x >= d[8]:
            return
        z = s.z
        sm = s.sm
        inf = s.inf
        push = s._push
        l += z
        r += z
        s._push_ancestors(l, r)
        l2, r2 = l, r
        st = s._st
        while l < r:
            if l & 1:
                if x < d[l << 3]:
                    st.append(l)
                l += 1
            if r & 1:
                r -= 1
                if x < d[r << 3]:
                    st.append(r)
            l >>= 1
            r >>= 1
        if not st:
            return
        up = s._up
        s._collect_ancestors(l2, r2, up)
        while st:
            k = st.pop()
            p = k << 3
            if x <= d[p + 3]:
                ln = d[p + 6] >> 1
                sm[k] = x * ln
                d[p] = d[p + 3] = x
                d[p + 1] = -inf
                d[p + 4] = inf
                d[p + 2] = d[p + 5] = ln
                if k < z:
                    d[p + 7] = 0
                    d[p + 6] |= 1
            elif x > d[p + 1]:
                mx = d[p]
                sm[k] += (x - mx) * d[p + 2]
                if d[p + 3] == mx:
                    d[p + 3] = x
                elif d[p + 4] == mx:
                    d[p + 4] = x
                d[p] = x
                if k < z:
                    d[p + 6] |= 1
            else:
                push(k)
                up.append(k)
                c = k << 1
                if x < d[c << 3]:
                    st.append(c)
                c += 1
                if x < d[c << 3]:
                    st.append(c)
        s._update_nodes(up)

    # 区間 [l, r) の各要素を max(a[i], x) に更新（償却 O(log N)、加算併用時は O(log^2 N)）
    def range_chmax(s, l: int, r: int, x: int):
        assert 0 <= l <= r <= s.n
        d = s.d
        if l == r or x <= d[11]:
            return
        z = s.z
        sm = s.sm
        inf = s.inf
        push = s._push
        l += z
        r += z
        s._push_ancestors(l, r)
        l2, r2 = l, r
        st = s._st
        while l < r:
            if l & 1:
                if x > d[(l << 3) + 3]:
                    st.append(l)
                l += 1
            if r & 1:
                r -= 1
                if x > d[(r << 3) + 3]:
                    st.append(r)
            l >>= 1
            r >>= 1
        if not st:
            return
        up = s._up
        s._collect_ancestors(l2, r2, up)
        while st:
            k = st.pop()
            p = k << 3
            if x >= d[p]:
                ln = d[p + 6] >> 1
                sm[k] = x * ln
                d[p] = d[p + 3] = x
                d[p + 1] = -inf
                d[p + 4] = inf
                d[p + 2] = d[p + 5] = ln
                if k < z:
                    d[p + 7] = 0
                    d[p + 6] |= 1
            elif x < d[p + 4]:
                mn = d[p + 3]
                sm[k] += (x - mn) * d[p + 5]
                if d[p] == mn:
                    d[p] = x
                elif d[p + 1] == mn:
                    d[p + 1] = x
                d[p + 3] = x
                if k < z:
                    d[p + 6] |= 1
            else:
                push(k)
                up.append(k)
                c = k << 1
                if x > d[(c << 3) + 3]:
                    st.append(c)
                c += 1
                if x > d[(c << 3) + 3]:
                    st.append(c)
        s._update_nodes(up)

    # 区間 [l, r) の各要素に x を加算（O(log N)）
    def range_add(s, l: int, r: int, x: int):
        assert 0 <= l <= r <= s.n
        if l == r or x == 0:
            return
        apply_add = s._apply_add
        l += s.z
        r += s.z
        s._push_ancestors(l, r)
        l2, r2 = l, r
        while l < r:
            if l & 1:
                apply_add(l, x)
                l += 1
            if r & 1:
                r -= 1
                apply_add(r, x)
            l >>= 1
            r >>= 1
        up = s._up
        s._collect_ancestors(l2, r2, up)
        s._update_nodes(up)

    # option: 区間 [l, r) の各要素を x に更新（O(log N)）
    def range_update(s, l: int, r: int, x: int):
        assert 0 <= l <= r <= s.n
        if l == r:
            return
        apply_update = s._apply_update
        l += s.z
        r += s.z
        s._push_ancestors(l, r)
        l2, r2 = l, r
        while l < r:
            if l & 1:
                apply_update(l, x)
                l += 1
            if r & 1:
                r -= 1
                apply_update(r, x)
            l >>= 1
            r >>= 1
        up = s._up
        s._collect_ancestors(l2, r2, up)
        s._update_nodes(up)

    # 区間 [l, r) の総和を返す（O(log N)）
    def range_sum(s, l: int, r: int) -> int:
        assert 0 <= l <= r <= s.n
        if l == r:
            return 0
        sm = s.sm
        l += s.z
        r += s.z
        s._push_ancestors(l, r)
        res = 0
        while l < r:
            if l & 1:
                res += sm[l]
                l += 1
            if r & 1:
                res += sm[r - 1]
            l >>= 1
            r >>= 1
        return res

    # option: 区間 [l, r) の最小値を返す（O(log N)）
    def range_min(s, l: int, r: int) -> int:
        assert 0 <= l <= r <= s.n
        if l == r:
            return s.inf
        d = s.d
        l += s.z
        r += s.z
        s._push_ancestors(l, r)
        res = s.inf
        while l < r:
            if l & 1:
                v = d[(l << 3) + 3]
                if v < res:
                    res = v
                l += 1
            if r & 1:
                v = d[((r - 1) << 3) + 3]
                if v < res:
                    res = v
            l >>= 1
            r >>= 1
        return res

    # option: 区間 [l, r) の最大値を返す（O(log N)）
    def range_max(s, l: int, r: int) -> int:
        assert 0 <= l <= r <= s.n
        if l == r:
            return -s.inf
        d = s.d
        l += s.z
        r += s.z
        s._push_ancestors(l, r)
        res = -s.inf
        while l < r:
            if l & 1:
                v = d[l << 3]
                if v > res:
                    res = v
                l += 1
            if r & 1:
                v = d[(r - 1) << 3]
                if v > res:
                    res = v
            l >>= 1
            r >>= 1
        return res

    # option: 一点更新（O(log N)）
    def set(s, p: int, x: int):
        assert 0 <= p < s.n
        push = s._push
        p += s.z
        for i in range(s.log, 0, -1):
            push(p >> i)
        j = p << 3
        s.d[j] = s.d[j + 3] = s.sm[p] = x
        up = s._up
        for i in range(s.log, 0, -1):
            up.append(p >> i)
        s._update_nodes(up)

    # option: a[p] を取得する（O(log N)）
    def get(s, p: int) -> int:
        assert 0 <= p < s.n
        push = s._push
        p += s.z
        for i in range(s.log, 0, -1):
            push(p >> i)
        return s.d[p << 3]

    # option: 全区間の総和（O(1)）・最小値・最大値（O(log N)）を返す
    def all_sum(s) -> int:
        return s.sm[1]

    def all_min(s) -> int:
        return s.d[11] if s.n == s.z else s.range_min(0, s.n)

    def all_max(s) -> int:
        return s.d[8] if s.n == s.z else s.range_max(0, s.n)

    # option: print(seg) で遅延を反映した要素を表示（O(N log N)）
    def __str__(s) -> str:
        return str([s.get(i) for i in range(s.n)])
