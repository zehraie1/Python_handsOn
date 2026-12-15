import numpy as np

if __name__ == '__main__':

    arr_1 = np.array([1, 2, 3, 4, 5])
    print(np.array([1, 2, 3, 4, 5]))

    new_arr = arr_1 + 5
    print(new_arr)

    np.arange(1,7)
    print(np.arange(1,7))
    #loop through np
    for i  in np.arange(1,7):
        print(f"{i+2} number")