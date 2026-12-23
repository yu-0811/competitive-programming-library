# problem: https://judge.yosupo.jp/problem/two_sat
# include: algorithm_library/codon/techniques/2-SAT.py


def main():
    header = readline().split()
    n, m = int(header[2]), int(header[3])
    clauses: list[tuple[int, bool, int, bool]] = []
    for _ in range(m):
        row = ms()
        a, b = row[0], row[1]
        clauses.append((abs(a) - 1, a > 0, abs(b) - 1, b > 0))
    answer = two_sat(n, clauses)
    if answer is None:
        sys.stdout.write("s UNSATISFIABLE\n")
    else:
        vals = [str(i + 1 if x else -(i + 1)) for i, x in enumerate(answer)]
        if vals:
            sys.stdout.write("s SATISFIABLE\nv " + " ".join(vals) + " 0\n")
        else:
            sys.stdout.write("s SATISFIABLE\nv 0\n")


if __name__ == "__main__":
    main()
