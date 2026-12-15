if __name__ == '__main__':

    try:
        amount = int(input("Enter the coin amount: "))
        if amount < 100:
            print(f"You entered valid amount: {amount}")
    except ValueError:
       print("Invalid input. Please enter a valid integer amount.")
