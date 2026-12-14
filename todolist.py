
# Python To-Do List Application

tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("\nYour task list is empty!")
    else:
        print("\n----- YOUR TASKS -----")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()

        if tasks:
            try:
                task_number = int(input("Enter task number to delete: "))

                if 1 <= task_number <= len(tasks):
                    removed = tasks.pop(task_number - 1)
                    print(removed, "deleted successfully!")
                else:
                    print("Invalid task number!")

            except ValueError:
                print("Please enter a valid number!")

    elif choice == "4":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice! Try again.")
