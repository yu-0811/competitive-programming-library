# problem: https://judge.yosupo.jp/problem/longest_increasing_subsequence
# include: algorithm_library/codon/data_structure/Segtree.py
# include: algorithm_library/codon/techniques/Compression.py


def combine(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    return left if left[0] >= right[0] else right


def main():
    n = ii()
    a = ms()
    comp = compression(a)
    m = max(comp) + 1

    seg = segtree([(0, -1)] * m, combine, (0, -1))
    prev = [-1] * n
    for i in range(n):
        c = comp[i]
        best_len, best_idx = seg.prod(0, c)
        new_len = best_len + 1
        prev[i] = best_idx
        if new_len > seg.get(c)[0]:
            seg.set(c, (new_len, i))

    best_len, cur = seg.prod(0, m)
    path: list[int] = []
    while cur != -1:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    sys.stdout.write(f"{best_len}\n")
    sys.stdout.write(" ".join([str(x) for x in path]) + "\n")


if __name__ == "__main__":
    main()
