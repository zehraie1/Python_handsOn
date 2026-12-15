secret_code = 4576
attempts = 3
guess = ""

if __name__ == '__main__':
    while guess != secret_code and attempts > 0:
        guess = int(input("Enter the secret code: "))
        if guess != secret_code:
            attempts -= 1
            if attempts > 0:
                print(f"Incorrect code. You have {attempts} attempts left.")
            else:
                print("Alarm activated.")

    if guess == secret_code:
        print("Access granted. Welcome!")
