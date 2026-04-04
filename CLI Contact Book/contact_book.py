contacts = {}

while True:
    print('''
--- Welcome to Contact Book ---
\t1.Add Contact
\t2.View Contacts
\t3.Search Contact
\t4.Delete Contact
\t5.Exit
''')
    choice = input("Enter your choice: ")

    if choice == "1":
        print("Add contact selected!\n")
        name = input("Enter name: ").strip().title()
        if not name:
            print("Name cannot be empty!")
            continue
        if name in contacts:
            print("Name already exits! Updating number...")
        phone = input("Enter contact number: ")
        if not phone.isdigit():
            print("Phone must contain only digits!")
            continue
        if len(phone) != 10:
            print("Phone must be 10 digits!")
            continue
        contacts[name] = phone 
        print("Contact added successfully!")

    elif choice == "2":
        print("View contacts selected!\n")
        if not contacts:
            print("No contacts added yet!")
        else:
            print("\nName\tContact Number")
            print("-" * 25)
            for name, phone in contacts.items():
                print(f"{name}\t{phone}")

    elif choice == "3":
        print("Search contact selected\n")
        searched_name = input("Enter the name: ").strip().title()
        if searched_name in contacts:
            print("\nName\tContact Number")
            print("-" * 25) 
            print(f"{searched_name}\t{contacts[searched_name]}")
        else:
            print("Contact not found")

    elif choice == "4":
        print("Delete contact selected\n")
        searched_name = input("Enter the name: ")
        if searched_name in contacts:
            del  contacts[searched_name]
            print(f"{searched_name} deleted successfully!")
        else:
            print("Not Found")

    elif choice == "5": 
        print("Goodbye!")
        break
    else:
        print("Invalid choice!\nEnter the choice number please!")