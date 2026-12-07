tasks = []

def show_menu():
    print("To-Do List Menu:")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Exit")

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print(f'Task "{task}" added.')

def view_tasks():
    if not tasks:
        print("No tasks in the list.")
    else:
        print("Tasks: ")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def mark_done():
    view_tasks()
    if not tasks:
        return
    if tasks:
        task_number = int(input("Enter the task number to mark as done: "))
        if 1 <= task_number <= len(tasks):
            completed_task = tasks.pop(task_number - 1)
            print(f'Task "{completed_task}" marked as done.')
        else:
            print("Invalid task number.")

def delete_task():
    view_tasks()
    if not tasks:
        return
    if tasks:
        task_number = int(input("Enter the task number to delete: "))
        if 1 <= task_number <= len(tasks):
            deleted_task = tasks.pop(task_number - 1)
            print(f'Task "{deleted_task}" deleted.')
        else:
            print("Invalid task number.")

while True:
    show_menu()
    choice = input("Choose an option (1-4): ")
    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        mark_done()
    elif choice == '4':
        delete_task()
    elif choice == '5':
        print("Exiting the to-do list application.")
        break
    else:
        print("Invalid option. Please choose a valid option.")