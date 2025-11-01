def show_guess_color(key, my_guess):
    length = len(my_guess)
    i = 0
    if my_guess == key:
        for i in range(length):
            print('G')
        return True
    for i in range(length):
        if my_guess[i] == key[i]:
            print('G')
        elif my_guess[i] != key[i] and my_guess[i] in key:
            print('Y')
        else:
            print('R')
    return False











def my_customized_wordle(key, guess_nums):
    guess_num = 0
    key_length = len(key)
    for guess_num in range(guess_nums):
        my_guess = str(input(f"Please enter your guess word!: "))
        my_guess_length = len(my_guess)
        if my_guess_length > key_length or my_guess_length < key_length:
            print("Invalid Length!")
        else:
            if show_guess_color(key, my_guess):
                print(f"Guess Was Correct!")
                break
            else:
                guess_num += 1



