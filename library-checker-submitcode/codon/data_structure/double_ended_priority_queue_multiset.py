# problem: https://judge.yosupo.jp/problem/double_ended_priority_queue
# include: algorithm_library/codon/data_structure/SortedMultiset.py


def main():
    nq = ms()
    Q = nq[1]
    s = SortedMultiset(ms())
    ans: list[str] = []
    for _ in range(Q):
        query = ms()
        if query[0] == 0:
            s.add(query[1])
        else:
            ans.append(str(s.pop(0 if query[0] == 1 else -1)))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
