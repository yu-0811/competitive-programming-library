# problem: https://judge.yosupo.jp/problem/associative_array
# include: algorithm_library/codon/techniques/TupleSort.py


def main():
    Q = ii()
    ops: list[tuple[int, int]] = []
    ans: list[int] = []
    for _ in range(Q):
        op = ms()
        if op[0] == 0:
            ops.append((op[1], op[2]))
        else:
            # 書き込む値は非負なので、読み出しは出力先を負数で記録する。
            ops.append((op[1], ~len(ans)))
            ans.append(0)

    # 同じキーの操作は入力順のまま処理する。
    prev = -1
    value = 0
    for key, x in tuple_sort(ops, 1):
        if key != prev:
            prev = key
            value = 0
        if x < 0:
            ans[~x] = value
        else:
            value = x
    if ans:
        sys.stdout.write("\n".join([str(x) for x in ans]) + "\n")


if __name__ == "__main__":
    main()
