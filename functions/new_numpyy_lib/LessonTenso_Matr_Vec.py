import numpy as np

if __name__ == '__main__':
    #vector
    vector = np.array([1, 2, 3])
    print("Vector:", vector)

    #matrix
    matrix = np.array([[1, 2, 3], [4, 5, 6]])
    print("Matrix:\n", matrix)

    #Tensor
    tensor = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
    print("Tensor:\t", tensor)
    tr = tensor.ndim
    print("dimention", tr)
    print(tensor.size)