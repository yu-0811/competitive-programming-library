# problem: https://judge.yosupo.jp/problem/primality_test
# include: algorithm_library/codon/math/factorization.py


def main():
    Q = ii()
    ans: list[str] = []
    for _ in range(Q):
        n = ii()
        prime = is_prime(n) if n < 1024 else is_prime64(n)
        ans.append("Yes" if prime else "No")
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
