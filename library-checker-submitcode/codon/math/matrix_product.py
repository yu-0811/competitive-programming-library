# problem: https://judge.yosupo.jp/problem/matrix_product
# include: algorithm_library/codon/math/MatrixPower.py


def main():
    nmk = ms()
    N, M = nmk[0], nmk[1]
    A = [ms() for _ in range(N)]
    B = [ms() for _ in range(M)]
    result = mat_mul(A, B, mod)
    if result:
        sys.stdout.write("\n".join(" ".join(str(x) for x in row) for row in result) + "\n")


if __name__ == "__main__":
    main()
