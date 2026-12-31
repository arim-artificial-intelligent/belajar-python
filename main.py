def total_harga(harga: list[int]) -> int:
    return sum(harga)


def harga_termurah(harga: list[int]) -> int:
    return min(harga)


daftar_harga = [15000, 22000, 8000]
print(total_harga(daftar_harga))
print(harga_termurah(daftar_harga))
