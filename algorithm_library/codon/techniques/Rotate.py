def tention(grid: list[list[int]]) -> list[list[int]]:
    # 空配列では転置も空。行の長さが異なる場合は最短行まで。
    width = min(len(row) for row in grid) if grid else 0
    return [[row[j] for row in grid] for j in range(width)]


def two_dimension_list_rotate_R90(grid: list[list[int]]) -> list[list[int]]:
    return tention(grid[::-1])


def two_dimension_list_rotate_L90(grid: list[list[int]]) -> list[list[int]]:
    return tention(grid)[::-1]
