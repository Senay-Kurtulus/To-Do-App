tasks = []


def add_task():
    task = input("Enter a task to add: ")
    tasks.append(task)
    print(f"Task '{task}' added.")


def list_tasks():
    if not tasks:
        print("No tasks added.")
    else:
        print("Current tasks:")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")


def delete_task():
    list_tasks()

    if not tasks:
        return

    try:
        task_number = int(input("Enter the task number to delete: "))

        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            print(f"Task '{removed_task}' removed.")
        else:
            print("Task not found.")

    except ValueError:
        print("Invalid input. Please enter a number.")


if __name__ == "__main__":
    print("Welcome to the To-Do App!")

    while True:
        print("\nPlease select an option:")
        print("------------------------")
        print("1. Add a task")
        print("2. Delete a task")
        print("3. List all tasks")
        print("4. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            delete_task()
        elif choice == "3":
            list_tasks()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

    print("Thank you for using the To-Do App!")