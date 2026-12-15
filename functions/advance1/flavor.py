flavors = ["vanilla", "chocolate", "strawberry", "mint", "cookie dough", "pistachio", "rocky road", "butter pecan",
           "coffee", "caramel swirl"]

if __name__ == '__main__':
    # CREATE A FLAVOR LIST
    long_flavors = [flavor for flavor in flavors if len(flavor) > 6]
    print(long_flavors)

    print([f"Good flavors {item} " for  item in flavors])
