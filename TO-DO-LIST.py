# todo.py

tasks = []

# Load tasks from file at the start
def loadTasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        pass  # No file yet, start with empty list

# Save tasks to file
def saveTasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

def addTask():
    task = input("Please enter a task: ")
    tasks.append(task)
    saveTasks()
    print(f"Task '{task}' added to the list.")

def deleteTask():
    task = input("Please enter a task to delete: ")
    if task in tasks:
        tasks.remove(task)
        saveTasks()
        print(f"Task '{task}' deleted from the list.")
    else:
        print(f"Task '{task}' not found in the list.")

def listTasks():
    if not tasks:
        print("No tasks found.")
    else:
        print("\nYour To-Do List:")
        print("-" * 30)
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

if __name__ == "__main__":
    loadTasks()
    print("Welcome to the TO-DO List App :)")

    while True:
        print("\nPlease Select one of the following options")
        print("__________________________________________")
        print("1. ADD a NEW TASK")
        print("2. DELETE a TASK")
        print("3. LIST TASKS")
        print("4. QUIT")

        choice = input("Enter your choice: ")

        if choice == "1":
            addTask()
        elif choice == "2":
            deleteTask()
        elif choice == "3":
            listTasks()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("INVALID INPUT. Please try again.")
