class CartesianTree:
    def __init__(self, A):
        n = len(A)
        left = self.left = [-1] * n
        right = self.right = [-1] * n
        parent = self.parent = [-1] * n
        self.root = -1
        for i, x in enumerate(A):
            p = i - 1
            while p >= 0 and A[p] > x:
                left[i] = p
                p = parent[p]
            if left[i] >= 0:
                parent[left[i]] = i
            if p >= 0:
                right[p] = i
                parent[i] = p
            else:
                self.root = i
