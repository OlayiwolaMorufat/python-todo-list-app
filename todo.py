import json
import os

FILE = "todo.json"


def load():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f)

def show_tasks():
    tasks = load()
    if not tasks:
        print("No tasks.")
    else:
        print("\nYour Tasks:\n")
        for i, t in enumerate(tasks, 1):
            status = "✔" if t["done"] else "✖"
            print(f"{i}. {t['title']} [{status}]\n")

def add_task():
    title = input("Enter task: ")
    tasks = load()
    tasks.append({"title": title, "done": False})
    save(tasks)
    print("Task added.") 


def mark_done():
    tasks = load()
    show_tasks()
    try:
        num = int(input("Enter task number to mark as done: ")) - 1
        if 0 <= num < len(tasks):
            tasks[num]["done"] = True
            save(tasks)
            print("Task marked as done.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
#

def delete_task():
    tasks = load()
    show_tasks()
    try:
        num = int(input("Enter task number to delete: ")) - 1
        if 0 <= num < len(tasks):
            removed = tasks.pop(num)
            save(tasks)
            print(f"Deleted: {removed['title']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def menu():
    #the purpose of while true is that the loop continues to prompt the user forinput until they guess the correct number
    while True:
        print("\n--- TO-DO MENU ---")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            mark_done()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

menu()

# #Jumia Pickup Station Osogbo-Jaleyemi
# ₦ 2,450
# Jaleyemi Junction, Beside Embassy Food Canteen. Osogbo, Osun State

# Close to
#  Jaleyemi Junction

# Opening hours
#  Mon-Fri 8 AM - 6PM; SAT 9AM - 5PM
# umia Pickup Station Osogbo-Jaleyemi ₦ 2,450

# Jaleyemi Junction, Beside Embassy Food Canteen. Osogbo, Osun State

# See on google maps
# Close to:
# Jaleyemi Junction

# Contact Information:
# Adesemoye Precious 8028588091

# Opening hours:
# Mon-Fri 8 AM - 6PM; SAT 9AM - 5PM

# Payment options:
# Payment on delivery, Pre-pay Now
# I'm currently rewatching Legacies and I just realized that Dana is the same girl that Elena attacked and stole her bow at the cheer competition .


