# problem: https://judge.yosupo.jp/problem/associative_array
# include: algorithm_library/python/techniques/TupleSort.py


def main():
    ops = []
    ans = []
    for _ in range(int(readline())):
        op = list(map(int, readline().split()))
        if op[0] == 0:
            ops.append((op[1], op[2]))
        else:
            # 書き込む値は非負なので、読み出しは出力先を負数で記録する。
            ops.append((op[1], ~len(ans)))
            ans.append(0)

    # 同じキーの操作は入力順のまま処理する。
    prev = -1
    for key, x in tuple_sort(ops, 1):
        if key != prev:
            prev = key
            value = 0
        if x < 0:
            ans[~x] = value
        else:
            value = x
    sys.stdout.write("\n".join(map(str, ans)) + ("\n" if ans else ""))


if __name__ == "__main__":
    main()
