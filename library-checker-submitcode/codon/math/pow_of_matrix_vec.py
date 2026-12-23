# problem: https://judge.yosupo.jp/problem/pow_of_matrix
# include: algorithm_library/codon/math/MatrixPower.py


def main():
    nk = ms()
    N, K = nk[0], nk[1]
    A = [ms() for _ in range(N)]
    result = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
    while K:
        if K & 1:
            result = [vec_mul(row, A, mod) for row in result]
        K >>= 1
        if K:
            A = [vec_mul(row, A, mod) for row in A]
    if result:
        sys.stdout.write("\n".join(" ".join(str(x) for x in row) for row in result) + "\n")


if __name__ == "__main__":
    main()
