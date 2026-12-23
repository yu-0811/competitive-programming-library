# problem: https://judge.yosupo.jp/problem/ordered_set
# include: algorithm_library/codon/data_structure/SortedSet.py


def main():
    nq = ms()
    Q = nq[1]
    s = SortedSet(ms())
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        t, x = q[0], q[1]
        if t == 0:
            s.add(x)
        elif t == 1:
            s.discard(x)
        elif t == 2:
            ans.append(str(s[x - 1] if x <= len(s) else -1))
        elif t == 3:
            ans.append(str(s.index_right(x)))
        elif t == 4:
            y = s.lt(x + 1)
            if y is not None:
                ans.append(str(y))
            else:
                ans.append("-1")
        else:
            y = s.gt(x - 1)
            if y is not None:
                ans.append(str(y))
            else:
                ans.append("-1")
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
