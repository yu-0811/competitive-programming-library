# problem: https://judge.yosupo.jp/problem/majority_voting
# include: algorithm_library/python/data_structure/Segtree.py
# include: algorithm_library/python/data_structure/SortedSet.py


def main():
    n, q = map(int, readline().split())
    a = list(map(int, readline().split()))

    init_pos = {}
    for i, x in enumerate(a):
        init_pos.setdefault(x, []).append(i)
    pos = {x: SortedSet(idxs) for x, idxs in init_pos.items()}

    def combine(left, right):
        v1, c1 = left
        v2, c2 = right
        if v1 == v2:
            return v1, c1 + c2
        if c1 >= c2:
            return v1, c1 - c2
        return v2, c2 - c1

    seg = segtree([(x, 1) for x in a], combine, (0, 0))
    ans = []
    for _ in range(q):
        query = list(map(int, readline().split()))
        if query[0] == 0:
            p, x = query[1], query[2]
            old = a[p]
            if old == x:
                continue
            pos[old].discard(p)
            a[p] = x
            s = pos.get(x)
            if s is None:
                pos[x] = SortedSet([p])
            else:
                s.add(p)
            seg.set(p, (x, 1))
        else:
            l, r = query[1], query[2]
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
        print("\n".join(ans))


if __name__ == "__main__":
    main()
