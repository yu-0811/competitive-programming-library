# problem: https://judge.yosupo.jp/problem/point_set_range_frequency
# include: algorithm_library/codon/data_structure/SortedSet.py


def main():
    nq = ms()
    n, q = nq[0], nq[1]
    a = ms()
    init_pos: dict[int, list[int]] = {}
    for i, x in enumerate(a):
        if x in init_pos:
            init_pos[x].append(i)
        else:
            init_pos[x] = [i]
    pos: dict[int, SortedSet] = {x: SortedSet(idxs) for x, idxs in init_pos.items()}

    ans: list[str] = []
    for _ in range(q):
        qr = ms()
        if qr[0] == 0:
            k, v = qr[1], qr[2]
            old = a[k]
            if old == v:
                continue
            pos[old].discard(k)
            a[k] = v
            if v in pos:
                pos[v].add(k)
            else:
                pos[v] = SortedSet([k])
        else:
            l, r, x = qr[1], qr[2], qr[3]
            if x in pos:
                s = pos[x]
                ans.append(str(s.index(r) - s.index(l)))
            else:
                ans.append("0")

    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
