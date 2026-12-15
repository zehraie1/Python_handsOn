import numpy as np

if __name__ == '__main__':

    matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    matrix_view = matrix.view()

    matrix_view[0, 0] = 99   # view'ı değiştir

    print(matrix)
    # [[99 2 3]    ← orijinal de değişti!
    #  [ 4 5 6]
    #  [ 7 8 9]]
    matrix_copy = matrix.copy()

    matrix_copy[0, 0] = 100   # kopyayı değiştir

    print(matrix)
    # [[99 2 3]    ← orijinal aynı kaldı ✅
    #  [ 4 5 6]
    #  [ 7 8 9]]

    print(matrix_copy)
    # [[100 2 3]   ← sadece kopya değişti
    #  [  4 5 6]
    #  [  7 8 9]]