number =[1, 2, 3, 4, 5]
def square_numbers(numbers):
    squared_numbers = [num ** 2 for num in numbers]
    return squared_numbers

if __name__ == '__main__':
    result = square_numbers(number)
    print(result)  # Output: [1, 4, 9, 16, 25]