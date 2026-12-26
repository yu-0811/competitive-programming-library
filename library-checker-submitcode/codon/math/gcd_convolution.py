# problem: https://judge.yosupo.jp/problem/gcd_convolution
# include: algorithm_library/codon/math/PIE.py


def main():
    n = ii()
    a = [0] + ms()
    b = [0] + ms()
    sieve = PIE(n)
    sieve.multiple_zeta(a)
    sieve.multiple_zeta(b)
    for i in range(1, n + 1):
        a[i] = (a[i] % mod) * (b[i] % mod) % mod
    sieve.multiple_mobius(a)
    sys.stdout.write(
        " ".join(str((a[i] % mod + mod) % mod) for i in range(1, n + 1)) + "\n"
    )


if __name__ == "__main__":
    main()
