import random

code = input("List example code: ")
print("")

all_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;:'\",.<>/?`~ "

solved = ""

for char in code:
    if char not in all_chars:
        solved += char
        continue

    while True:
        guess = random.choice(all_chars)
        print(solved + guess, end="\r", flush=True)
        print("--INCORRECT GUESS")
        if guess == char:
            solved += char
            print("--CORRECT GUESS")
            break

print("Solved: "+ solved)
input("\nPress Enter to exit...")