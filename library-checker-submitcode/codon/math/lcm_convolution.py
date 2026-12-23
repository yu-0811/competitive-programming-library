# problem: https://judge.yosupo.jp/problem/lcm_convolution
# include: algorithm_library/codon/math/PIE.py


def main():
    n = ii()
    a = [0] + ms()
    b = [0] + ms()
    sieve = PIE(n)

    fa = [0] * (n + 1)
    fb = [0] * (n + 1)
    for d in range(1, n + 1):
        ad = a[d]
        bd = b[d]
        if ad:
            for k in range(d, n + 1, d):
                fa[k] += ad
        if bd:
            for k in range(d, n + 1, d):
                fb[k] += bd

    h = [0] * (n + 1)
    for k in range(1, n + 1):
        h[k] = (fa[k] % mod) * (fb[k] % mod) % mod

    mu = sieve.mebius
    ans = [0] * (n + 1)
    for m in range(1, n + 1):
        mum = mu[m]
        if not mum:
            continue
        if mum == 1:
            for d in range(1, n // m + 1):
                ans[d * m] += h[d]
        else:
            for d in range(1, n // m + 1):
                ans[d * m] -= h[d]

    sys.stdout.write(
        " ".join(str((ans[i] % mod + mod) % mod) for i in range(1, n + 1)) + "\n"
    )


if __name__ == "__main__":
    main()
