import calculation

def numbers():
    for i in range(5):
        yield i

def my_gen():
    yield 10
    yield 20
    return 30

#function attributes
def person_info(name, age):
    return f"Name: {name}, Age: {age}"

def info_name(new_name, new_age):
    person_info.name = new_name
    person_info(new_name, new_age)
    return person_info

def greeting():
    print(greeting.sabah_mesaji)

greeting.sabah_mesaji = "Gunaydın! Bugün harika bir gün olacak."
greeting.veda_mesaji = "Gule gule! Yarın görüşürüz."


def calori_calculater(calories):
    calori_calculater.toplam_calori  +=calories
    print("Toplam Kalori:", calori_calculater.toplam_calori)

calori_calculater.toplam_calori = 0

if __name__ == '__main__':
 gen  = numbers()
 for number in gen:
        print(number, end=" ")
print()
gen = my_gen()
print(list(gen))  # burada  list itreationStol karsilar 30 ile ve 30 list eklenmez cunku return ile bitiyor

for i in range(1, 4):
     pass

person_info(name="Ali", age=20)
print(person_info(name="Ali", age=20))

print(person_info(name="Seher", age=90))

print(greeting.sabah_mesaji)
print(greeting.veda_mesaji)

calori_calculater(600)
calori_calculater(1200)
calori_calculater(800)

sum1= calculation.calculate_sum(7, 6)
print(f"Sum: {sum1}")
