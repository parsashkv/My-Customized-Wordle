import random

print(f"Hello There! Give Me The Period You Want!")
the_beginning = int(input("Enter The Beginning Number: "))
the_end = int(input("Enter The End Number: "))

print(f"Your Period is ({the_beginning} , {the_end})")

random_number = int(random.randint(the_beginning, the_end))

gotten_num = -1
wanted_number = random_number
while gotten_num != wanted_number:
    gotten_num = int(input("Enter Your Guess!:"))
    if gotten_num == wanted_number:
        print("You Won!")
        break
    elif gotten_num > wanted_number:
        print("Enter Smaller Number!")
    else:
        print("Enter Larger Number!")
