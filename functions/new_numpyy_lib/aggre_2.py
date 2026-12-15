import numpy as np

if __name__ == '__main__':

    #2D matrix
    matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    # variation and standared deviation
    variation = np.var(matrix)
    print(f"variation: {variation}")
    # stadard deviation along columns (axis=0) and rows (axis=1)
    std_deviation_column = np.std(matrix, axis=0)
    print(std_deviation_column)
    std_deviation_row = np.std(matrix, axis=1)
    print(std_deviation_row)


    #maximum and minimum
    max_value = np.max(matrix)
    print(f"max value: {max_value}")
    min_value = np.min(matrix)
    print(f"min value: {min_value}")

    #median
    median_value = np.median(matrix)
    print(f"median value: {median_value}")


