import random

# This script prints the floor and room numbers in a building.
if __name__ == '__main__':
    for floor in range(1, 6):
        print(f"Floor {floor}:")
        for room in range(1, 4):
            print(f"  Room {room}")

if __name__ == '__main__':
            planets = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
            for planet in planets:
                print(f"Planet:{planet}")

# OTAMATIK MODUL OLUSTURMAK ICIN KULLANILAN KOD
if __name__ == '__main__':

    with open("calculation.py", "w") as file:

            file.write("""
def calculate_sum(a, b):
    return a + b
def calculate_difference(a, b):
    return a - b
def calculate_multiplication(a, b):
    return a * b
            """)
if __name__ == '__main__':

    print("Print random  numbers between 1 and 10:")
    print(random.randint(1,10))
