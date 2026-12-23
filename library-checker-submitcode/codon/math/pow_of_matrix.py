# problem: https://judge.yosupo.jp/problem/pow_of_matrix
# include: algorithm_library/codon/math/MatrixPower.py


def main():
    nk = ms()
    N, K = nk[0], nk[1]
    A = [ms() for _ in range(N)]
    result = mat_pow(A, K, mod)
    if result:
        sys.stdout.write("\n".join(" ".join(str(x) for x in row) for row in result) + "\n")


if __name__ == "__main__":
    main()
