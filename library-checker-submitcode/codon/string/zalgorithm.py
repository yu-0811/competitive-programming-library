# problem: https://judge.yosupo.jp/problem/zalgorithm
# include: algorithm_library/codon/string/Z_algo.py


def main():
    S = input()
    res = z_algo(S)
    sys.stdout.write(" ".join(str(x) for x in res) + "\n")


if __name__ == "__main__":
    main()
