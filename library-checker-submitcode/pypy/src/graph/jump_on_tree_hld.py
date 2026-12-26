# problem: https://judge.yosupo.jp/problem/jump_on_tree
# include: algorithm_library/python/graph/LCA.py


def main():
    N, Q = map(int, readline().split())
    edges = (map(int, readline().split()) for _ in range(N - 1))
    tree = LCA(N, edges)
    ans = []
    for _ in range(Q):
        u, v, k = map(int, readline().split())
        ans.append(str(tree.jump(u, v, k)))
    sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
