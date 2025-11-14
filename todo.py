def load_tasks():
    tasks = []
    try:
        with open("tasks.txt", "r") as f:
            for line in f:
                tasks.append(line.strip())
    except FileNotFoundError:
        print("ERROR!..file doesn't exist")
    return tasks

def save_tasks(tasks):
    with open("tasks.txt", "w") as f:
        for t in tasks:
            f.write(t + "\n")

def show_menu():
    print("\n___ TO-DO LIST ___")
    print("\n1. View tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Quit")

def main():
    tasks = load_tasks()
    while True:
        show_menu()
        try:
            choice = int(input("\nEnter choice: "))
        except:
            print("Enter a valid number!")
            continue
        if choice == 1:
            if not tasks:
                print("No tasks Added yet...")
            else:
                print("\nYour Tasks:")
                for i, t in enumerate(tasks, start=1):
                    print(f"{i}. {t}")

        elif choice == 2:
            task = input("Enter task: ").strip()
            if task:
                tasks.append(task)
                save_tasks(tasks)
                print("Task added!")

        elif choice == 3:
            num = input("Enter task number to remove: ")
            if num.isdigit():
                num = int(num)
                if 1 <= num <= len(tasks):
                    removed = tasks.pop(num - 1)
                    save_tasks(tasks)
                    print(f"Removed: {removed}")
                else:
                    print("Invalid task number.")
            else:
                print("Enter a valid number.")

        elif choice == 4:
            print("Closing To-Do App...Bye!")
            break 
        else:
            print("Invalid choice.")

main()