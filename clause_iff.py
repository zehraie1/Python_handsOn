

if __name__ == '__main__':
    animal = input("Enter an Animal: ")
    if animal.lower() == "cat":
        print("You entered a cat.")
    elif animal.lower() == "dog":
        print("You entered a dog.")
    elif animal.lower() == "horse":
        print("You entered a horse.")
    else:
        print("You entered neither a cat nor a dog.")