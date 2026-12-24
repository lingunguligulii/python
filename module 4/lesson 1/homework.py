
tasks = [
    "Complete homework",
    "Football practice",
    "Feed the cat",
    "Finish game level",
    "Study Python"
]

print("===== MY TO-DO LIST =====")
print("Total tasks:", len(tasks))
print("First task:", tasks[0])
print("Last task:", tasks[-1])

while True:
    print("\n===== TO-DO MENU =====")
    print("1. Add a task")
    print("2. Add a top priority task")
    print("3. Update a task")
    print("4. Mark a task as done")
    print("5. Remove the last task")
    print("6. Sort tasks A-Z")
    print("7. Show next 3 tasks")
    print("8. Show all tasks")
    print("9. Exit")

    choice = input("\nEnter your choice: ")

   
    if choice == "1":
        task = input("Enter new task: ")
        tasks.append(task)
        print("Task added successfully!")

   
    elif choice == "2":
        task = input("Enter priority task: ")
        tasks.insert(0, task)
        print("Priority task added!")

  
    elif choice == "3":
        if len(tasks) == 0:
            print("Your task list is empty!")
        else:
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

            number = int(input("Enter task number to update: "))

            if 1 <= number <= len(tasks):
                new_task = input("Enter new task: ")
                tasks[number - 1] = new_task
                print("Task updated successfully!")
            else:
                print("Invalid task number!")

    
    elif choice == "4":
        if len(tasks) == 0:
            print("No tasks available!")
        else:
            task = input("Enter completed task: ")

            if task in tasks:
                tasks.remove(task)
                print("Task completed and removed!")
            else:
                print("Task not found!")

  
    elif choice == "5":
        if len(tasks) > 0:
            removed = tasks.pop()
            print("Removed task:", removed)
        else:
            print("Your task list is empty!")

  
    elif choice == "6":
        if len(tasks) > 0:
            tasks.sort()
            print("\nTasks sorted A-Z:")

            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])
        else:
            print("No tasks to sort!")

  
    elif choice == "7":
        if len(tasks) > 0:
            print("\nNext 3 tasks:", tasks[:3])
        else:
            print("No upcoming tasks!")


    elif choice == "8":
        if len(tasks) > 0:
            print("\n===== ALL TASKS =====")

            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

            print("Total tasks:", len(tasks))
        else:
            print("Your task list is empty!")


    elif choice == "9":
        print("Goodbye! Have a productive day!")
        break

    else:
        print("Invalid choice! Please try again.")
