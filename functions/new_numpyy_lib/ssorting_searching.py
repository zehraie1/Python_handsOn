import numpy as np

if __name__ == '__main__':
    #sort array
    array = np.array([42, 15, 23, 8, 16])
    np.sort(array)  # [ 8 15 16 23 42]

    #sort 2d array
    matrix = np.array([[12, 34, 56],
                       [2, 14, 67],
                       [25, 33, 91]])

    np.sort(matrix, axis=0)  # her column'u yukarıdan aşağı sırala
    # [[ 2 14 56]
    #  [12 33 67]
    #  [25 34 91]]

    #sort along rows
    np.sort(matrix, axis=1)  # her row'u soldan sağa sırala
    # [[12 34 56]
    #  [ 2 14 67]
    #  [25 33 91]]

    #np.where() function
    # find the note grated than 90
    arr = np.array([12, 45, 67, 89, 90, 91, 92])
    result = np.where(arr > 90)
    print(result)  # (array([5, 6]),) → 5. and 6. index'lerdeki değerler 90'dan büyük

    #sayilarin kendisini döndürmek için
    result_notes = arr[arr>90]       #Filtreleme: data[data > 50]
    print(f"result_notes : {result_notes}")  # result_notes : [91 92]

    #np.searchsorted() function
    # find the index where 50 should be inserted to maintain order
    arr_sorted = np.array([10, 20, 30, 40, 60, 70, 80])
    index = np.searchsorted(arr_sorted, 50)
    print(index)  # 4 → 50 should be inserted at index 4 to maintain order
    #####   ## coooook onemli
    #argsort() function
    # find the indices that would sort an array
    arr_unsorted = np.array([42, 15, 23, 8, 16])
    indices = np.argsort(arr_unsorted)
    print(indices)  # [3 1 4 2 0] → indices of the sorted array
    sorted_arr = arr_unsorted[indices]
    print(sorted_arr)  # [ 8 15 16 23 42]

    ##np.unique() function
    # find the unique elements in an array
    arr_with_duplicates = np.array([1, 2, 3, 2, 1, 4, 5, 3])
    unique_elements = np.unique(arr_with_duplicates)
    print(unique_elements)  # [1 2 3 4 5] → unique elements in the array

    #find the number of note which is hiqher than 90
    arr = np.array([12, 45, 67, 89, 90, 91, 92])
    count = np.sum(arr > 90)
    print(count)  # 2 → there are 2 elements greater than 90

    #sayilarin kendisini döndürmek için
    result_notes = arr[arr>90]       #Filtreleme: data[data > 50]
    print(f"result_notes : {result_notes}")  # result_notes : [91 92]


#where
scores = np.array([85, 92, 78, 90, 88])
# Find the indices of scores greater than 90
indices = np.where(scores > 90)
print(indices)  # (array([1]),) → index of the score greater than 90
