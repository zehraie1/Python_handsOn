import numpy as np


a = np.array([1, 2, 3, 4, 5, 6])
m = np.array([[1, 2, 3],
              [4, 5, 6]])
t=np.arange(0,100,10)
if __name__ == '__main__':
    print(a.size, a.ndim, a.shape, a.dtype)  # 6  1  (6,)    int64
    print(m.size, m.ndim, m.shape, m.dtype)  # 6  2  (2, 3)  int64

    # ndim dispaly the number of dimensions of the array
    # shape display the shape of the array
    #size display the number of elements in the array

    #np.array([1, 2, 3.0])'ın dtype'ı ne olur? Neden?
    s=np.array([1, 2, 3.5])
    print(s.dtype)  # float64  → çünkü 3.0 float türünde

    # reshape the array
    reshaped_a = a.reshape(2, 3)
    print(reshaped_a)

    arr = np.array([10,20,30])
    print(arr.shape)
    m = np.array([[1, 2, 3], [4, 5, 6]])
    print(m.size)  # 6
    print(arr.size)
#size is the total number of elements in the array, while shape is a tuple that represents the dimensions of the array. For example, an array with shape (2, 3) has 2 rows and 3 columns, resulting in a size of 6 elements
#change  the shape of the array
    reshaped_m = m.reshape(3, 2)
    print(reshaped_m)

    #change the data type of the array
    arr_float = arr.astype(str)
    print(arr_float)

    num = np.array([1, 2, 3, 4, 5])
    float_num = arr.astype(float)
    print(float_num)