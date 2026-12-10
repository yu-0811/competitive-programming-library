class _TwoColumns:
    __slots__ = ('first', 'second')

    def __init__(self, n, initial):
        first, second = initial
        self.first = [first] * n
        self.second = [second] * n

    def __getitem__(self, index):
        return self.first[index], self.second[index]

    def __setitem__(self, index, state):
        first, second = state
        self.first[index] = first
        self.second[index] = second

    def __len__(self):
        return len(self.first)

    def __iter__(self):
        return zip(self.first, self.second)


class _ThreeColumns:
    __slots__ = ('first', 'second', 'third')

    def __init__(self, n, initial):
        first, second, third = initial
        self.first = [first] * n
        self.second = [second] * n
        self.third = [third] * n

    def __getitem__(self, index):
        return self.first[index], self.second[index], self.third[index]

    def __setitem__(self, index, state):
        first, second, third = state
        self.first[index] = first
        self.second[index] = second
        self.third[index] = third

    def __len__(self):
        return len(self.first)

    def __iter__(self):
        return zip(self.first, self.second, self.third)


class _TupleColumns:
    __slots__ = ('columns',)

    def __init__(self, n, initial):
        self.columns = tuple([value] * n for value in initial)

    def __getitem__(self, index):
        return tuple(column[index] for column in self.columns)

    def __setitem__(self, index, state):
        if len(state) != len(self.columns):
            raise ValueError("状態の項目数が変わりました")
        for column, value in zip(self.columns, state):
            column[index] = value

    def __len__(self):
        return len(self.columns[0])

    def __iter__(self):
        return zip(*self.columns)


def _list_storage(n, initial):
    return [initial] * n


def column_storage(n, initial):
    """固定長タプルの各項目を別のリストに格納する。"""
    width = len(initial)
    if width == 2:
        return _TwoColumns(n, initial)
    if width == 3:
        return _ThreeColumns(n, initial)
    if width == 0:
        return _list_storage(n, initial)
    return _TupleColumns(n, initial)


def rerooting(g, e, merge, add_vertex, add_edge, *, storage=_list_storage):
    """
    merge は結合的で、e はその単位元。各頂点では g[v] の順に併合する。
    storage(n, e) は e で初期化された長さ n の格納先を作る。
    格納先は整数の添字で状態を読み書きできるものを使う。

    戻り値：
      ans[r] = r を根としたときの木全体の dp の状態
      sub_down[v] = 頂点 0 を根としたとき、辺 (parent[v], v) を切ったときの v 側部分木の dp の状態
      sub_up[v] = 頂点 0 を根としたとき、辺 (parent[v], v) を切ったときの親側部分木の dp の状態
      sub_down[0] と sub_up[0] は e
    """
    n = len(g)
    if n == 1:
        ans = storage(1, e)
        ans[0] = add_vertex(e, 0)
        return ans, storage(1, e), storage(1, e)

    parent = [-1] * n
    order = [0]
    for v in order:
        p = parent[v]
        for u, _ in g[v]:
            if u != p:
                parent[u] = v
                order.append(u)

    # sub_down[v]：v 側部分木そのものの状態。down[v]：そこから辺を渡って親へ届く情報。
    sub_down = storage(n, e)
    down = storage(n, e)
    for v in order[:0:-1]:
        row = g[v]
        degree = len(row)
        if degree == 1:
            x = e
            parent_edge = row[0][1]
        else:
            p = parent[v]
            if degree == 2:
                (u, parent_edge), (other, w) = row
                if u == p:
                    x = down[other]
                else:
                    x = down[u]
                    parent_edge = w
            else:
                x = e
                for u, w in row:
                    if u == p:
                        parent_edge = w
                    else:
                        value = down[u]
                        x = value if x is e else merge(x, value)
        sub_down[v] = x = add_vertex(x, v)
        down[v] = add_edge(x, parent_edge)

    # sub_up[v]：親側部分木そのものの状態。
    # ans[v] は計算前は親側から v へ届く情報、計算後は v を根とする答え。
    sub_up = storage(n, e)
    ans = storage(n, e)
    for v in order:
        incoming, row = ans[v], g[v]
        degree = len(row)
        if degree == 1:
            if v != 0:
                ans[v] = add_vertex(incoming, v)
            else:
                u, w = row[0]
                ans[v] = add_vertex(down[u], v)
                sub_up[u] = x = add_vertex(e, v)
                ans[u] = add_edge(x, w)
            continue

        p = parent[v]
        if degree == 2 and p != -1:
            (u, w), (other, other_w) = row
            if u == p:
                u, w = other, other_w
                x = merge(incoming, down[u])
            else:
                x = merge(down[u], incoming)
            ans[v] = add_vertex(x, v)
            sub_up[u] = x = add_vertex(incoming, v)
            ans[u] = add_edge(x, w)
            continue

        # right[i] は row[i] より右にある辺から届く値を併合したもの。
        right = [e] * (degree - 1)
        u, _ = row[-1]
        suffix = incoming if u == p else down[u]
        for i in range(degree - 2, 0, -1):
            right[i] = suffix
            u, _ = row[i]
            value = incoming if u == p else down[u]
            suffix = merge(value, suffix)

        u, w = row[0]
        left = incoming if u == p else down[u]
        ans[v] = add_vertex(merge(left, suffix), v)
        if u != p:
            sub_up[u] = x = add_vertex(suffix, v)
            ans[u] = add_edge(x, w)
        for i in range(1, degree - 1):
            u, w = row[i]
            if u == p:
                value = incoming
            else:
                sub_up[u] = x = add_vertex(merge(left, right[i]), v)
                ans[u] = add_edge(x, w)
                value = down[u]
            left = merge(left, value)
        u, w = row[-1]
        if u != p:
            sub_up[u] = x = add_vertex(left, v)
            ans[u] = add_edge(x, w)
    return ans, sub_down, sub_up


# 情報 a と b を累積する
# def merge(a, b):
#     return (a[0] + b[0], a[1] + b[1])

# 情報 x に辺の情報 w を加える
# def add_edge(x, w):
#     return (x[0] + w * x[1], x[1])

# v: 頂点番号
# x: 頂点 v を根としたときの部分木と v-(部分木) の辺の情報までをいれた情報
# def add_vertex(x, v):
#     return (x[0], x[1] + 1)

# mergeの単位元 (初期値)
# e = 

# 乗せる要素が 1 なら
# ans, down, up = rerooting(G, e, merge, add_vertex, add_edge)
# 2以上なら
# ans, down, up = rerooting(G, e, merge, add_vertex, add_edge, storage=column_storage)
