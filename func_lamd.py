import numbers
from functools import reduce
import lamda


def example_function():
    global numbers
    numbers = [1, 2, 3, 4, 5]
    result = list(map(lambda x: x * x, numbers))
    return result

def sorting_list():
    global numbers
    numbers = [5, 2, 9, 1, 5, 6]
    sorted_numbers = sorted(numbers, reverse=True)
    return sorted_numbers

def indirim_hazirla(oran):
    def uygula_indirim(fiyat):
        return fiyat * (1 - oran)
    return uygula_indirim

# one at a time the delivery done
def countdown(n):
    while n>0:
        yield n
        n -= 1




if __name__ == "__main__":
    print(example_function())
    print(sorting_list())
    result2 = list(filter(lambda x: x > 20, numbers))
    print(result2)

    yuzde_20_indirim = indirim_hazirla(0.20)
    print(yuzde_20_indirim(100))  # 45.0
# for number in countdown(9):
#     print(number)

    # for number in numbers:
    #     print("new Numbers")
    #     print(number)

for number2 in range(1, 4):
            print(" Numbers2")
            print(number2)

