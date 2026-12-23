# problem: https://judge.yosupo.jp/problem/tree_path_composite_sum
# include: algorithm_library/python/graph/Rerooting.py


def main():
    N = int(readline())

    # 状態の上位ビットに総和、下位ビットに頂点数を格納する。
    # 頂点数は併合後も N 以下なので、加算で上位ビットに繰り上がらない。
    count_bits = N.bit_length()
    count_mask = (1 << count_bits) - 1
    packed_mod = mod << count_bits
    vertex_state = [(value << count_bits) | 1 for value in map(int, readline().split())]

    # 辺の係数も、どちらも mod 未満なので一つの整数に格納する。
    coefficient_bits = mod.bit_length()
    coefficient_mask = (1 << coefficient_bits) - 1
    g = [[] for _ in range(N)]
    for _ in range(N - 1):
        u, v, b, c = map(int, readline().split())
        weight = (b << coefficient_bits) | c
        g[u].append((v, weight))
        g[v].append((u, weight))

    def merge(a, b):
        return (a + b) % packed_mod

    def add_vertex(x, v):
        return (x + vertex_state[v]) % packed_mod

    def add_edge(x, weight):
        b = weight >> coefficient_bits
        c = weight & coefficient_mask
        total = x >> count_bits
        count = x & count_mask
        total = (b * total + c * count) % mod
        return (total << count_bits) | count

    ans = rerooting(g, 0, merge, add_vertex, add_edge, return_subtrees=False)
    print(" ".join([str(x >> count_bits) for x in ans]))


if __name__ == "__main__":
    main()
