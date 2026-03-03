
def find_task(task_id):
    for t in tasks:
        if t['id'] == task_id:
            return t
    return None

def add_task():
    try:
        tid = int(input("Enter id: "))
        if find_task(tid):
            print("Error: ID already exists!")
            return
        title = input("Enter title: ").strip()
        desc = input("Enter description: ").strip()
        tasks.append({'id': tid, 'title': title, 'description': desc, 'status': 'pending'})
        print("Task added successfully")
    except ValueError:
        print("Invalid ID! Must be a number.")

def mark_task_completed():
    try:
        tid = int(input("Completed task id: "))
        task = find_task(tid)
        if task:
            task['status'] = 'completed'
            print("Task completed successfully")
        else:
            print("Task not found!")
    except ValueError:
        print("Invalid ID! Must be a number.")

def delete_task():
    try:
        tid = int(input("Delete task id: "))
        task = find_task(tid)
        if task:
            tasks.remove(task)
            print("Task deleted successfully")
def TaskList():
    print(tasksList)
def addTaskToTxt():
    id= int(input("Enter task id: "))
    for task in tasksList:
        if task[0] == id:
            with open('tasks.txt', 'a') as f:
                f.write(str(tasksList[tasksList.index(task)]) + '\n')
                print("Task added to txt successfully")
def readTxt():
    with open('tasks.txt', 'r') as f:
        for line in f:
            print(line)
def clearTxt():
    with open('tasks.txt', 'w') as f:
        f.write("")
        print("Txt cleared successfully")
print("Menu:"
      "\n1.Add Task"
      "\n2.Task Comleted"
      "\n3.Delete Task"
      "\n4.Task List"
      "\n5.Add Task To Txt"
      "\n6.Read Txt"
      "\n7.Clear Txt"
      "\n8.Exit")
while True:
    choice = int(input("Enter your choice: "))
    if choice == 1:
        addTask()
    elif choice == 2:
        taskComleted()
    elif choice == 3:
        deleteTask()
    elif choice == 4:
        TaskList()
    elif choice == 5:
        addTaskToTxt()
    elif choice == 6:
        readTxt()
    elif choice == 7:
        clearTxt()
    elif choice == 8:
        break
