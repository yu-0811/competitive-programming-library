# problem: https://judge.yosupo.jp/problem/static_range_inversions_query
# include: algorithm_library/codon/data_structure/BIT.py
# include: algorithm_library/codon/techniques/Compression.py
# include: algorithm_library/codon/techniques/Mos_algorithm.py


def main():
    nq = ms()
    Q = nq[1]
    data = compression(ms())
    que: list[tuple[int, int]] = []
    for _ in range(Q):
        lr = ms()
        que.append((lr[0], lr[1]))

    max_val = -1
    for x in data:
        if x > max_val:
            max_val = x
    bit = BIT([0] * (max_val + 1))
    state = [0, 0]  # [inversions, size]

    def add_left(i: int):
        x = data[i]
        state[0] += bit.prod0(x)
        bit.add(x, 1)
        state[1] += 1

    def add_right(i: int):
        x = data[i]
        state[0] += state[1] - bit.prod0(x + 1)
        bit.add(x, 1)
        state[1] += 1

    def del_left(i: int):
        x = data[i]
        state[0] -= bit.prod0(x)
        bit.add(x, -1)
        state[1] -= 1

    def del_right(i: int):
        x = data[i]
        state[0] -= state[1] - bit.prod0(x + 1)
        bit.add(x, -1)
        state[1] -= 1

    def answer() -> int:
        return state[0]

    ans = mos_algorithm(data, que, add_left, add_right, del_left, del_right, answer)
    if ans:
        sys.stdout.write("\n".join(str(x) for x in ans) + "\n")


if __name__ == "__main__":
    main()
