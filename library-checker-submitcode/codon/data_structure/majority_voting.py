# problem: https://judge.yosupo.jp/problem/majority_voting
# include: algorithm_library/codon/data_structure/Segtree.py
# include: algorithm_library/codon/data_structure/SortedSet.py


def combine(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    v1, c1 = left
    v2, c2 = right
    if v1 == v2:
        return v1, c1 + c2
    if c1 >= c2:
        return v1, c1 - c2
    return v2, c2 - c1


def main():
    nq = ms()
    q = nq[1]
    a = ms()

    init_pos: dict[int, list[int]] = {}
    for i, x in enumerate(a):
        if x in init_pos:
            init_pos[x].append(i)
        else:
            init_pos[x] = [i]
    pos: dict[int, SortedSet] = {x: SortedSet(idxs) for x, idxs in init_pos.items()}

    seg = segtree([(x, 1) for x in a], combine, (0, 0))
    ans: list[str] = []
    for _ in range(q):
        qr = ms()
        if qr[0] == 0:
            p, x = qr[1], qr[2]
            old = a[p]
            if old == x:
                continue
            pos[old].discard(p)
            a[p] = x
            if x in pos:
                pos[x].add(p)
            else:
                pos[x] = SortedSet([p])
            seg.set(p, (x, 1))
        else:
            l, r = qr[1], qr[2]
            cand, cnt = seg.prod(l, r)
            if cnt > 0:
                s = pos[cand]
                if (s.index(r) - s.index(l)) * 2 > r - l:
                    ans.append(str(cand))
                else:
                    ans.append("-1")
            else:
                ans.append("-1")

    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
