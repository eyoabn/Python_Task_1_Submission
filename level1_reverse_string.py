def invert_text(user_string):
    """
    Takes an input string and flips it backwards.
    Utilizes the extended slice syntax [start:stop:step] with a step of -1.
    """
    # The [::-1] steps backwards through the string
    return user_string[::-1]

if __name__ == "__main__":
    my_word = "Coding Bootcamp"
    flipped_word = invert_text(my_word)
    
    print(">>> Level 1: String Reversal Challenge <<<")
    print(f"Starting word: '{my_word}'")
    print(f"Flipped result: '{flipped_word}'")
