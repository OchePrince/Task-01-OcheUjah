my_task = []

def main():
    while True:
        print("---Welcome to your To-Do-List Program---")
        print("1. Add Task")
        print("2. Update Task")
        print("3. View Task")
        print("4. Remove Task")
        print("5. Exit from your To-Do-List Program")
        choice = int(input("Enter an option(1-5): "))
        try:
            if choice == 1:
                add_task()
            elif choice == 2:
                view_task()
            elif choice == 3:
                update_task()
            elif choice == 4:
                remove_task()
            elif choice == 5:
                print("---Exiting the program. Goodbye!---")
                break
            else:
                print("Invalid input. Please enter a valid option(1-5)")
        except ValueError:
            print("Invalid input. Please enter a number between 1-5.")
            continue

def add_task():
    task = input("Add a new task: ")
    my_task.append(task)
    print("---New task added successfully!---")

def view_task():
    if len(my_task) == 0:
        print("No tasks available.")
        return

    print("\n---Your Tasks---")
    for index, task in enumerate(my_task, start=1):
        print(f"{index}. {task}")

def update_task():
    if len(my_task) == 0:
        print("No task available to update")
        return
    view_task()
    try:
        task_number = int(input("Enter the task number to update: "))
        if task_number < 1 or task_number > len(my_task):
            print("Invalid task number")
        new_task = input("Enter the new task: ")
        my_task[task_number - 1] = new_task
        print("---Task updated successfully---")
    except ValueError:
        print("Please enter a valid number.")
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")


def remove_task():
    if len(my_task) == 0:
        print("No task available to remove")
        return

    view_task()

    try:
        task_number = int(input("Enter the task number to remove: "))

        if task_number < 1 or task_number > len(my_task):
            print("Invalid task number")
            return
        removed = my_task.pop(task_number - 1)
        print(f"---'{removed}' removed successfully---")
    except ValueError:
        print("Please enter a valid number.")

main()