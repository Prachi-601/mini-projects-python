import random 
import string 

while True:
    try:
        length = int(input("Enter the length for password: "))
        break
    except:
        print("Please enter a valid number!")
while True:
    try:
        choice =int(input("Choose the type of password you want: \n1.Weak(only letters)\n2.Medium(numbers + letters)\n3.Strong(numbers + letters + symbols)\n"))
        break
    except:
        print("Enter the choice number!\n")

while True:
    try:
        count = int(input("How many passwords you want to generate: "))
        break
    except:
        print("Please enter a number!")

if choice == 1:
    characters = string.ascii_letters 
elif choice == 2:
    characters = string.ascii_letters + string.digits 
elif choice  ==  3:
    characters = string.ascii_letters + string.digits + string.punctuation



for j in range(count):
    password = ""
    for i in range(length):
        password += random.choice(characters)
    print("Generated Password",j+1,":" ,password)