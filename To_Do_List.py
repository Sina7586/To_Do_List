import csv
import os

# Task class
class Task:
    def __init__(self, name, description, priority):
        self.name = name
        self.description = description
        self.priority = priority  # High / Medium / Low

    def __str__(self):
        return f"{self.name} | {self.description} | Priority: {self.priority}"
     
# ToDoList class
class ToDoList:
    def __init__(self, filename="tasks.csv"):
        self.tasks = []
        self.filename = filename
        self.load_from_csv()

    def add_task(self, task):
        self.tasks.append(task)
        self.save_to_csv()
        print("Task added successfully.")

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            self.save_to_csv()
            print(f"🗑 Task '{removed.name}' removed.")
        else:
            print("Invalid task number!")

    def show_tasks(self):
        if not self.tasks:
            print("Task list is empty.")
        else:
            print("\nTask List:")
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}. {task}")

    def save_to_csv(self):
        with open(self.filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Name", "Description", "Priority"])
            for task in self.tasks:
                writer.writerow([task.name, task.description, task.priority])

    def load_from_csv(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                task = Task(row["Name"], row["Description"], row["Priority"])
                self.tasks.append(task)
# Menu               
def show_menu():
    print("\n--- To-Do List Manager ---")
    print("1. Show tasks")
    print("2. Add new task")
    print("3. Remove task")
    print("4. Exit")

def main():
    todo = ToDoList()

    while True:
        show_menu()
        choice = input("Your choice: ")

        if choice == "1":
            todo.show_tasks()

        elif choice == "2":
            name = input("Task name: ")
            description = input("Description: ")
            priority = input("Priority (High/Medium/Low): ")
            task = Task(name, description, priority)
            todo.add_task(task)

        elif choice == "3":
            todo.show_tasks()
            try:
                index = int(input("Task number to remove: ")) - 1
                todo.remove_task(index)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid option! Try again.")

if __name__ == "__main__":
    main()
#Github --> @Sina7586
#linkedin --> @Sina Afshar
