try:
    file = open("tasks.txt","r")
    tasks = file.read().splitlines()
    file.close()
except:
    tasks = []

while True : 
    print('''
Welcome User,
1. Add Task
2. View Tasks
3. Remove Task
4. Exit    
''')
    choice = int(input("Choose an option:"))

    if choice == 1:
        task_list = input("Enter the task seperated by comma: ").split(",")
        for t in task_list:
            tasks.append(t.strip())
        file = open("tasks.txt", "w")
        for task in tasks:
            file.write(task + "\n")

        file.close()
        print("Task added!")

    elif choice == 2:
        if not tasks :
            print("No tasks yet!")
        else: 
            print("Your Tasks:")
            for index,task in enumerate(tasks, start=1):
                print(f"{index}.",task) 

    elif choice == 3:
        if not tasks: 
            print("No tasks to remove!")
        else:
            print("Your Tasks:")
            for index,task in enumerate(tasks, start=1):
                print(f"{index}. {task}")
            remove_index =int(input("Enter the task number to remove: "))
            while remove_index < 1 or remove_index > len(tasks):
                    print("Invalid task number!")    
                    remove_index =int(input("Enter the task number to remove: "))
            tasks.pop(remove_index - 1)
            file = open("tasks.txt", "w")

            for task in tasks:
                file.write(task + "\n")
            file.close()
            print("Task Removed!")
        
    elif choice == 4:
        print("Goodbye!")
        break

    else:
        print("Enter a valid choice!")

