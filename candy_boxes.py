if __name__ == '__main__':

    boxes = ["chocolate", "gummy bears", "lollipops", "caramel", "marshmallows"]

    for item in boxes:
        if item == "chocolate":
            continue  # SKIP
        print(item.capitalize().strip(), end=" ")
        if item == "gummy bears":
            print(f"gummy bears GOLSEN {item.capitalize()}")
            break

print("Aytim is found")
