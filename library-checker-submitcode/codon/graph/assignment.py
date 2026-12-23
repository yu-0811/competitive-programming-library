# problem: https://judge.yosupo.jp/problem/assignment
# include: algorithm_library/codon/graph/hungarian.py


def main():
    n = ii()
    a = [ms() for _ in range(n)]
    cost, p = hungarian(a)
    sys.stdout.write(f"{cost}\n" + " ".join(str(x) for x in p) + "\n")


if __name__ == "__main__":
    main()
