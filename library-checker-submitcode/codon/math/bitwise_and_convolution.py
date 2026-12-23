# problem: https://judge.yosupo.jp/problem/bitwise_and_convolution
# include: algorithm_library/codon/math/mobius.py


def main():
    N = ii()
    size = 1 << N
    a = ms()
    b = ms()
    for i in range(N):
        bit = 1 << i
        for start in range(0, size, 2 * bit):
            for mask in range(start, start + bit):
                a[mask] += a[mask + bit]
                b[mask] += b[mask + bit]
    result = [(a[i] % mod) * (b[i] % mod) % mod for i in range(size)]
    mobius(result)
    sys.stdout.write(" ".join(str((x % mod + mod) % mod) for x in result) + "\n")


if __name__ == "__main__":
    main()
