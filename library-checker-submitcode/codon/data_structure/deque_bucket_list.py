# problem: https://judge.yosupo.jp/problem/deque
# include: algorithm_library/codon/data_structure/BucketList.py


def main():
    Q = ii()
    a = BucketList()
    ans: list[str] = []
    for _ in range(Q):
        query = ms()
        t = query[0]
        if t == 0:
            a.insert(0, query[1])
        elif t == 1:
            a.append(query[1])
        elif t == 2:
            a.pop(0)
        elif t == 3:
            a.pop()
        else:
            ans.append(str(a[query[1]]))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
