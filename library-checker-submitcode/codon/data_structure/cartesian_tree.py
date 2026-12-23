# problem: https://judge.yosupo.jp/problem/cartesian_tree
# include: algorithm_library/codon/data_structure/CartesianTree.py


def main():
    _N = ii()
    tree = CartesianTree(ms())
    parents = tree.parent
    parents[tree.root] = tree.root
    sys.stdout.write(" ".join([str(p) for p in parents]) + "\n")


if __name__ == "__main__":
    main()
