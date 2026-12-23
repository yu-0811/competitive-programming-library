# problem: https://judge.yosupo.jp/problem/point_set_range_frequency
# include: algorithm_library/python/data_structure/SortedSet.py


def main():
    n, q = map(int, readline().split())
    a = list(map(int, readline().split()))
    init_pos = {}
    for i, x in enumerate(a):
        init_pos.setdefault(x, []).append(i)
    pos = {x: SortedSet(idxs) for x, idxs in init_pos.items()}

    ans = []
    for _ in range(q):
        query = list(map(int, readline().split()))
        if query[0] == 0:
            k, v = query[1], query[2]
            old = a[k]
            if old == v:
                continue
            pos[old].discard(k)
            a[k] = v
            s = pos.get(v)
            if s is None:
                pos[v] = SortedSet([k])
            else:
                s.add(k)
        else:
            l, r, x = query[1], query[2], query[3]
            s = pos.get(x)
            ans.append(str(s.index(r) - s.index(l)) if s is not None else "0")

    if ans:
        print("\n".join(ans))


if __name__ == "__main__":
    main()
