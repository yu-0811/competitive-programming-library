# 各成分は 0 以上 2^22 未満。全体で 66 ビット使う。
def to_hash(x: int, y: int, z: int) -> UInt[128]:
    return (UInt[128](x) << UInt[128](44)) | (UInt[128](y) << UInt[128](22)) | UInt[128](z)


def rev(h: UInt[128]) -> tuple[int, int, int]:
    mask = UInt[128]((1 << 22) - 1)
    return int((h >> UInt[128](44)) & mask), int((h >> UInt[128](22)) & mask), int(h & mask)
