# problem: https://judge.yosupo.jp/problem/longest_increasing_subsequence
# include: algorithm_library/python/data_structure/Segtree.py
# include: algorithm_library/python/techniques/Compression.py


def main():
    n = int(readline())
    a = list(map(int, readline().split()))
    comp = compression(a)
    m = max(comp) + 1

    def combine(left, right):
        return left if left[0] >= right[0] else right

    seg = segtree([(0, -1)] * m, combine, (0, -1))
    prev = [-1] * n
    for i, c in enumerate(comp):
        best_len, best_idx = seg.prod(0, c)
        new_len = best_len + 1
        prev[i] = best_idx
        if new_len > seg.get(c)[0]:
            seg.set(c, (new_len, i))

    best_len, cur = seg.prod(0, m)
    path = []
    while cur != -1:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    print(best_len)
    print(*path)


if __name__ == "__main__":
    main()
