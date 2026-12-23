# problem: https://judge.yosupo.jp/problem/point_add_range_sum
# include: algorithm_library/codon/data_structure/BIT.py


def main():
    nq = ms()
    Q = nq[1]
    bit = BIT(ms())
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        t, x, y = q[0], q[1], q[2]
        if t == 0:
            bit.add(x, y)
        else:
            ans.append(str(bit.prod(x, y)))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
