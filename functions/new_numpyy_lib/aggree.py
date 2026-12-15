import numpy as np

if __name__ == '__main__':
    #aggregate functions

    arr2 = np.array([2,4,6,8,10])
    sum_arr2 = np.sum(arr2)
    print(sum_arr2)# sum of all elements in arr2

# axis=0 means sum along the rows (down the columns)
    sum_arr2_axis0 = np.sum(arr2, axis=0)    # sum of columns
    print(sum_arr2_axis0)  # sum of all elements in arr2 along axis

    arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    print((sum(arr)))  # sum of all elements [12 15 18]

#axis=0 → her column'un (sütunun) toplamını verir
#axis=1 → her row'un (satırın) toplamını verir →
#
#
#axis =1 example
    sum_arr_axis1 = np.sum(arr, axis=1)  # sum of rows
    print(sum_arr_axis1)   #   [ 6 15 24]     (1+2+3=6, 4+5+6=15, 7+8+9=24)


    #average
    avg_arr2 = np.mean(arr2)
    print(avg_arr2)  # average of all elements in arr2

    #axis=0 → her column'un (sütunun) ortalamasını verir
    avg_arr_axis0 = np.mean(arr, axis=0)  # average of columns
    print(avg_arr_axis0)  # [4. 5. 6.]

    #axis=1 → her row'un (satırın) ortalamasını verir
    avg_arr_axis1 = np.mean(arr, axis=1)  # average of rows
    print(avg_arr_axis1)  # [2. 5. 8.]
    