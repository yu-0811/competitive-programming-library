# problem: https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum
# include: algorithm_library/python/data_structure/SegtreeBeats.py


def main():
    N, Q = map(int, readline().split())
    seg = SegtreeBeats(list(map(int, readline().split())))
    ans = []
    for _ in range(Q):
        q = list(map(int, readline().split()))
        t, l, r = q[0], q[1], q[2]
        if t == 0:
            seg.range_chmin(l, r, q[3])
        elif t == 1:
            seg.range_chmax(l, r, q[3])
        elif t == 2:
            seg.range_add(l, r, q[3])
        else:
            ans.append(str(seg.range_sum(l, r)))
    sys.stdout.write("\n".join(ans) + ("\n" if ans else ""))


if __name__ == "__main__":
    main()
