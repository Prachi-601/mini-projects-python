import random
difficulty = int(input('''
Choose difficulty(1,2,3):
1. Easy (1–50)
2. Medium (1–100)
3. Hard (1–500) 
'''))

while difficulty not in (1,2,3):
    difficulty = int(input('''
Invalid difficulty! Please choose 1, 2, or 3:
'''))
if difficulty == 1:
    num = random.randint(1,50)
elif difficulty == 2:
    num = random.randint(1,100)
elif difficulty == 3:
    num = random.randint(1,500)


user_input = int(input("Enter the number: "))
attempts = 1

while user_input !=  num:
    if user_input < num:
        print("Too low!")
    elif user_input > num:
        print("Too high!")
    user_input = int(input("\nTry again!\nEnter the number: "))
    attempts += 1

print(f"Correct answer! You solved it in {attempts} attempts.")



