
def calculate_words(room):
    return len(room.split())



if __name__ == '__main__':
    rooms = ["kitchen", "living room", "bedroom", "bathroom", "garage"]

    for room in rooms:
        if room == "kitchen":
            continue  # SKIP
        print(room.capitalize().strip(), end=" ")
        if room == "Monster":
            print(f"Goo away {room.capitalize()}")
            break
        print("Room)   is safe")

     # how many words are in the room name
word_count = calculate_words(" I love my room"  )
print(word_count)
