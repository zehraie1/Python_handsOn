


def show_planets():
    planets = ["Mercury", "Venus", "Earth", "Mars",
               "Jupiter", "Saturn", "Uranus", "Neptune"]
    for planet in planets:
        print(f"Planet: {planet}")

def run_basic_loop():
            for x in range(1, 10):
                for y in range(1, 10):
                        print(f"x: {x}, y: {y}")
def calculate_sum():
    total = 0
    for i in range(3):
        total += i
    print(f"The sum of numbers from 1 to 2 is: {total}")

def interesting_sum():
        for i in range(1, 6, 2):  #! baslangic ¡ 1 ve ikiser eklenir ve 6 bitis siniri dahil edilmes
            print(f"The sum of numbers : {i}")

def right_uppercase():
    string_input = "DEEP LEARNING"
    for char in string_input:
         print(char.upper())

def countint():
    count = 0
    while count < 5:
        count += 1
        print(f"Count is: {count}")

def counting2():
    for n in range(4):
        print(n)
        if n== 2:
            break
        else:
            print("Continuing the loop")


if __name__ == '__main__':
          show_planets()
          run_basic_loop()
          calculate_sum()
          interesting_sum()
          right_uppercase()
          countint()
          right_uppercase()
          counting2()