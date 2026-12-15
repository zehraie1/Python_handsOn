def lower_words(words):
    """
    Convert a list of words to lowercase.

    Args:
        words (list): A list of strings.

    Returns:
        list: A list of strings converted to lowercase. and appended to the list.
    """
    return [word.lower() for word in words]
#STRIP FUNCTION
def clear_spaces(words):
    no_space_word =words.strip()
    print(no_space_word)

def second_lower(words):
    yeni_list = []
    for word in words:
        yeni_list.append(word.lower())
    return yeni_list

def upper_words(words):
    """
    Convert a list of words to uppercase.

    Args:
        words (list): A list of strings.

    Returns:
        list: A list of strings converted to uppercase.
    """
    return [word.upper() for word in words]

# replace function
def replace_words(words, old, new):
    print(type(words))
    return [word.replace(old, new) for word in words]

def bul_words(word, substring):
    return word.find("w")

def counter_words(words2):

   return words2.count("w")

if __name__ == '__main__':
    words = ["Hello", "WORLD", "Python", "PROGRAMMING"]
    lowercased_words = lower_words(words)
    print("First Lower Words Function Output:")
    print(lowercased_words)  # Output: ['hello', 'world', 'python', 'programming']

    print("Second Lower Words Function Output:")
    second_lower_words = second_lower(words)
    print(second_lower_words)

    clear_spaces("   Hello World   ")

#Upper Case Words
    uppercased_words = upper_words(words)
    print(uppercased_words)

    last_words = replace_words(words, "Hello", "YOU")
    print(last_words)

    index1=bul_words("Typewoo", "w")
    print("index of the substring 'w' in 'Typewoo':", index1)
    print(index1)

    counter2 =counter_words("Dawid ve Aywe geldi")
    print( f"The count of 'w' in the string is: {counter2}")
