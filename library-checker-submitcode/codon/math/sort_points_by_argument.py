# problem: https://judge.yosupo.jp/problem/sort_points_by_argument
# include: algorithm_library/codon/math/AngularSort.py
# include: algorithm_library/codon/techniques/CmpSort.py


def main():
    N = ii()
    lower: list[tuple[int, int]] = []
    zeros: list[tuple[int, int]] = []
    upper: list[tuple[int, int]] = []
    for _ in range(N):
        xy = ms()
        x, y = xy[0], xy[1]
        if x == 0 and y == 0:
            zeros.append((x, y))
        elif y < 0:
            lower.append((x, y))
        else:
            upper.append((x, y))
    # The library starts at angle 0; the problem uses (-pi, pi], with arg(0)=0.
    cmp_sort(lower, compare)
    cmp_sort(upper, compare)
    points = lower + zeros + upper
    if points:
        sys.stdout.write("\n".join(f"{x} {y}" for x, y in points) + "\n")


if __name__ == "__main__":
    main()
