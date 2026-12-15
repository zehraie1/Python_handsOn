import numpy as np

if __name__ == '__main__':
    #np.eye()	Köşegeni 1, gerisi 0. Kare olmak zorunda değil	np.eye(3, 7) → 3×7 matris
    #np.identity()	Köşegeni 1, gerisi 0. Her zaman kare	np.identity(3) → 3×3 matris
    #np.diag()	Köşegene istediğin değerleri koyar	np.diag([10, 20, 30])
    np.identity(3)
    # [[1. 0. 0.]
    #  [0. 1. 0.]
    #  [0. 0. 1.]]
    np.diag([10, 20, 30])
      # [[10  0  0]
     #  [ 0 20  0]
     #  [ 0  0 30]]

    #eye() ile köşegeni kaydırma (k parametresi): k=1 köşegeni bir sağa kaydırır.

    #diag() ile köşegeni okuma: Var olan bir matrisin köşegenini de çıkarabilir.
    m = np.array([[1, 2], [3, 4]])
    np.diag(m)  # [1 4]  onlari ayri olarak listerle kosegenleri

    # create a identity matrix of size 13
    identity_matrix = np.identity(13)
    print(identity_matrix)

    # view the diagonal elements of the identity matrix
    diagonal_elements = np.diag([11,34,87,99,00])
    print(diagonal_elements)
