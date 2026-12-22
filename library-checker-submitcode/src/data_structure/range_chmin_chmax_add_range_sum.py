# problem: https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum
# include: algorithm_library/python/data_structure/SegtreeBeats.py


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    seg = SegtreeBeats(data[2 : 2 + N])
    ans = []
    i = 2 + N
    end = len(data)
    while i < end:
        t = data[i]
        if t == 0:
            seg.range_chmin(data[i + 1], data[i + 2], data[i + 3])
            i += 4
        elif t == 1:
            seg.range_chmax(data[i + 1], data[i + 2], data[i + 3])
            i += 4
        elif t == 2:
            seg.range_add(data[i + 1], data[i + 2], data[i + 3])
            i += 4
        else:
            ans.append(str(seg.range_sum(data[i + 1], data[i + 2])))
            i += 3
    sys.stdout.write("\n".join(ans) + ("\n" if ans else ""))


if __name__ == "__main__":
    main()
