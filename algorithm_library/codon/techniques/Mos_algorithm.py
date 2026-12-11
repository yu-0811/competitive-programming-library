from math import ceil, sqrt


# 各更新関数には data の添字を1つ渡す。que の区間は半開 [l, r)。
def mos_algorithm(data, que, add_left, add_right, del_left, del_right, answer):
    n, q = len(data), len(que)
    if not q:
        return []
    width = max(1, ceil(sqrt(1.5) * n / sqrt(q)))
    order = sorted(range(q), key=lambda i: (
        que[i][0] // width,
        -que[i][1] if (que[i][0] // width) & 1 else que[i][1],
    ))
    l = r = 0
    result = []
    for i in order:
        lo, hi = que[i]
        for j in range(l - 1, lo - 1, -1):
            add_left(j)
        for j in range(r, hi):
            add_right(j)
        for j in range(l, lo):
            del_left(j)
        for j in range(r - 1, hi - 1, -1):
            del_right(j)
        l, r = lo, hi
        value = answer()
        if not result:
            result = [value] * q
        result[i] = value
    return result
