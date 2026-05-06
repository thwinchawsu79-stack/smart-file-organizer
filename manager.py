import os
from datetime import datetime

def log(message):
    with open("log.txt", "a") as f:
        f.write(f"{datetime.now()} - {message}\n")

def show_files():
    print("\nFiles in current folder:")
    for file in os.listdir("."):
        print(file)
    log("Viewed files")

def organize_files():
    folders = ["txt_files", "py_files", "log_files", "others"]

    for folder in folders:
        if not os.path.exists(folder):
            os.mkdir(folder)

    for file in os.listdir("."):
        if file.endswith(".txt"):
            os.rename(file, "txt_files/" + file)

        elif file.endswith(".py") and file != "manager.py":
            os.rename(file, "py_files/" + file)

        elif file.endswith(".log"):
            os.rename(file, "log_files/" + file)

        elif os.path.isfile(file) and file != "manager.py":
            os.rename(file, "others/" + file)

    print("Files organized!")
    log("Organized files")

while True:
    print("\n=== SMART FILE ORGANIZER ===")
    print("1. Show files")
    print("2. Organize files")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_files()

    elif choice == "2":
        organize_files()

    elif choice == "3":
        print("Goodbye!")
        log("Exited program")
        break

    else:
        print("Invalid choice")
