# problem: https://judge.yosupo.jp/problem/predecessor_problem
# include: algorithm_library/codon/data_structure/Segtree.py


def add(a: int, b: int) -> int:
    return a + b


def is_zero(x: int) -> bool:
    return x == 0


def main():
    nq = ms()
    N, Q = nq[0], nq[1]
    s = input()
    v = [0] * N
    for i in range(N):
        if s[i] == "1":
            v[i] = 1
    tree = segtree(v, add, 0)
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        t, k = q[0], q[1]
        if t < 2:
            tree.set(k, 1 - t)
        elif t == 2:
            ans.append(str(tree.get(k)))
        elif t == 3:
            x = tree.max_right(k, is_zero)
            ans.append(str(x if x < N else -1))
        else:
            ans.append(str(tree.min_left(k + 1, is_zero) - 1))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
