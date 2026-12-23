# problem: https://judge.yosupo.jp/problem/convolution_mod
# include: algorithm_library/codon/math/FFT.py


def main():
    _ = ms()
    A = ms()
    B = ms()
    res = FFT(mod).convolution(A, B)
    sys.stdout.write(" ".join(str(x) for x in res) + "\n")


if __name__ == "__main__":
    main()
