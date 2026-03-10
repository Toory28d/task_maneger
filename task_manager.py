tasks: list[str] = [] 


def find_task(task_id):
    for t in tasks:
        if t["id"] == task_id:
            return t
    return None


def add_task():
    try:
        task_id = int(input("Enter id: "))
        if find_task(task_id):
            print("Error: ID already exists!")
            return
        title = input("Enter title: ").strip()
        description = input("Enter description: ").strip()
        tasks.append(
            {"id": task_id, "title": title, "description": description, "status": "pending"}
        )
        print("Task added successfully")
    except ValueError:
        print("Invalid ID! Must be a number.")


def mark_task_completed():
    try:
        task_id = int(input("Completed task id: "))
        task = find_task(task_id)
        if task:
            task["status"] = "completed"
            print("Task completed successfully")
        else:
            print("Task not found!")
    except ValueError:
        print("Invalid ID! Must be a number.")


def delete_task():
    try:
        task_id = int(input("Delete task id: "))
        task = find_task(task_id)
        if task:
            tasks.remove(task)
            print("Task deleted successfully")
        else:
            print("Task not found!")
    except ValueError:
        print("Invalid ID! Must be a number.")


def show_task_list():
    if not tasks:
        print("No tasks yet.")
        return
    print("\n=== Current Tasks ===")
    for t in tasks:
        print(
            f"ID: {t['id']} | Title: {t['title']} | Status: {t['status'].upper()} | Desc: {t['description']}"
        )


def add_task_to_txt():
    try:
        task_id = int(input("Enter task id: "))
        task = find_task(task_id)
        if task:
            with open("tasks.txt", "a", encoding="utf-8") as f:
                f.write(
                    f"ID:{task['id']}|Title:{task['title']}|Desc:{task['description']}|Status:{task['status']}\n"
                )
            print("Task added to txt successfully")
        else:
            print("Task not found!")
    except ValueError:
        print("Invalid ID!")


def read_txt():
    try:
        with open("tasks.txt", "r", encoding="utf-8") as f:
            content = f.read().strip()
            print("\n=== tasks.txt content ===")
            print(content if content else "File is empty")
    except FileNotFoundError:
        print("tasks.txt does not exist yet.")


def clear_txt():
    with open("tasks.txt", "w", encoding="utf-8") as f:
        f.write("")
    print("Txt cleared successfully")


# Menu
print(
    "Menu:"
    "\n1. Add Task"
    "\n2. Mark Task Completed"
    "\n3. Delete Task"
    "\n4. Task List"
    "\n5. Add Task To Txt"
    "\n6. Read Txt"
    "\n7. Clear Txt"
    "\n8. Exit"
)

while True:
    try:
        choice = int(input("\nEnter your choice: "))
        if choice == 1:
            add_task()
        elif choice == 2:
            mark_task_completed()
        elif choice == 3:
            delete_task()
        elif choice == 4:
            show_task_list()
        elif choice == 5:
            add_task_to_txt()
        elif choice == 6:
            read_txt()
        elif choice == 7:
            clear_txt()
        elif choice == 8:
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Enter 1-8.")
    except ValueError:
        print("Please enter a number!")
