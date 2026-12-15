from tarfile import main

import numpy as np

if __name__ == '__main__':
    arr_1 = np.array([1, 2, 3, 4, 5])
    print(np.array([1, 2, 3, 4, 5]))

    new_arr = arr_1 + 5
    print(new_arr)
# sum
sum = np.sum(new_arr)
print(sum)

if __name__ == '__main__':
    # delete the second element
    # new_arr = np.delete(new_arr, 1)
    # print(new_arr)

    # reverse the array
    reversed_arr = new_arr[::-1]
print(reversed_arr)

# for loop for new_arr
for i in new_arr:
    print( f"{i} number" )

    #max nnumber  be careful  you should use int to convert the mean number to an integer
max_number = np.max(new_arr)
print(max_number)
mean_number = int(np.mean(new_arr))
print(f"Mean number: {mean_number}")

print(np.zeros((2,2)))
print(np.array(5))
print(np.array([5]))

print(np.array([5,2]))
print(type(np.array([5,2])))
print(np.array( [[5,4],[6,2]]))

# dimention of array
print(np.zeros((2,7)))
