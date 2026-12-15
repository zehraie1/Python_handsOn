import numpy as np

import numpy as np
a = np.array([10, 20, 30, 40, 50, 60])
#  indeks:         0   1    2      3   4   5
#  negatif:         -6  -5  -4  -3  -2  -1

if __name__ == '__main__':
    print(a[0])  # Output: 1
    print(a[1])  # Output: 2
    print(a[4])  # Output: 5

    print(a[1:4])  # [20 30 40]  → 1, 2, 3 (4 dahil değil)
    print(a[:3])  # [10 20 30]  → baştan 3'e kadar
    print(a[3:])  # [40 50 60]  → 3'ten sona kadar
    print(a[-3:])  # [40 50 60]  → son 3 eleman

    print(a[::2])  # [10 30 50]  → birer atlayarak
    print(a[1::2])  # [20 40 60]  → 1'den başla, birer atla
    print(a[1::1])  # [20 30 40 50 60]
    print(a[::-1])  # [60 50 40 30 20 10]  → ters çevir
    print("burasi")
    print(a[::2])

    m = np.arange(1, 26).reshape(5, 5)
    print(m)
    m[::2, :]  # sadece satırları atla, bütün sütunlar → satır 0, 2, 4
    m[:, ::2]  # bütün satırlar, sadece sütunları atla → sütun 0, 2, 4
    m[1::2, 1::2]  # 1'den başla, 2'şer atla → [[ 7  9]
    #                            [17 19]]

    m = np.arange(1, 13).reshape(3, 4)
    print(m)
    # [[ 1  2  3  4]
    #  [ 5  6  7  8]
    #  [ 9 10 11 12]]

    print(m[1])  # [5 6 7 8]     → ortadaki satır
    print(m[:, -1])  # [ 4  8 12]    → son sütun (tüm satırlar, son sütun)
    print(m[-2:, -2:])  # [[ 7  8]
                                     #  [11 12]]     → son 2 satır, son 2 sütun

    dizi = np.array([1, 2, 3, 4])
    parca = dizi[0:2]
    print(f"eski dizi: {dizi}")
    parca[0] = 100
    print(dizi)
    print (dizi[dizi>2])  # [2 3 4]  → 1'den büyük olanlar

    ## İlk elemanı, son elemanı ve ortadaki 5. elemanı (indeks 4) yazdır.
    b = np.arange(10,101,10)
    print(b)
    print(f"ilk eleman: {b[0]}, son eleman: {b[-1]}, ortadaki 5. eleman: {b[4]}")

    ##3. ile 7. indeks arasını al (7 dahil).
    print(b[3:8])  # 3. ile 7. indeks arasını al (7 dahil)

    #. Tek indeksteki elemanlar
    print(b[1::2])  # Tek indeksteki elemanlar

    #Son 3 elemanı 0 yap
    b[-3:] = 0
    print(b)  # Son 3 elemanı 0 yap


    #Matrix
    matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    print("Row 0",matrix[0])
    print("Row 1",matrix[1])
    print("Row 2",matrix[2])

    print("First columnt ",matrix[:,0])
    print("Second columnt ",matrix[:,1])
    print("Third columnt ",matrix[:,2])

    print(matrix[1, :], matrix[:, 1])
    print(matrix[1:,1:])
    print(matrix[:,0])
    print(matrix[0,1])
    print(matrix[2,2])
    print(matrix[:,1::])
    print(matrix[:,1:3])

    #[başlangıç : bitiş : adım]
   # 1:: → 1 başlangıç yerinde: "1. sütundan başla, sona kadar git"
    #::1 → 1 adım yerinde: "baştan sona git, birer birer ilerle"





