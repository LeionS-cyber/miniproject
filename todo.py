import json
import os

# ---------------- Task Class ----------------
class Task:
    def __init__(self, task_id, title, completed=False):
        self.id = task_id
        self.title = title
        self.completed = completed

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed
        }

    @staticmethod
    def from_dict(data):
        return Task(data["id"], data["title"], data["completed"])


# ---------------- Todo Manager ----------------
class TodoApp:
    FILE_NAME = "todos.json"

    def __init__(self):
        self.tasks = []
        self.load_tasks()

    # ---------- Data Persistence ----------
    def load_tasks(self):
        if os.path.exists(self.FILE_NAME):
            with open(self.FILE_NAME, "r") as file:
                data = json.load(file)
                self.tasks = [Task.from_dict(task) for task in data]

    def save_tasks(self):
        with open(self.FILE_NAME, "w") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=4)

    # ---------- Functional Requirements ----------
    def add_task(self, title):
        task_id = len(self.tasks) + 1
        self.tasks.append(Task(task_id, title))
        self.save_tasks()
        print("✅ Task added successfully!")

    def view_tasks(self):
        if not self.tasks:
            print("📭 No tasks found.")
            return

        for task in self.tasks:
            status = "✔ Completed" if task.completed else "❌ Not Completed"
            print(f"ID: {task.id} | Title: {task.title} | Status: {status}")

    def update_task(self, task_id, new_title=None, completed=None):
        for task in self.tasks:
            if task.id == task_id:
                if new_title is not None:
                    task.title = new_title
                if completed is not None:
                    task.completed = completed
                self.save_tasks()
                print("✏ Task updated successfully!")
                return
        print("⚠ Task not found.")

    def delete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                self.save_tasks()
                print("🗑 Task deleted successfully!")
                return
        print("⚠ Task not found.")


# ---------------- CLI Menu ----------------
def main():
    app = TodoApp()

    while True:
        print("\n--- TODO APP MENU ---")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            app.add_task(title)

        elif choice == "2":
            app.view_tasks()

        elif choice == "3":
            task_id = int(input("Enter task ID: "))
            print("1. Change Title")
            print("2. Mark Completed")
            print("3. Mark Not Completed")
            sub = input("Choose option: ")

            if sub == "1":
                new_title = input("Enter new title: ")
                app.update_task(task_id, new_title=new_title)
            elif sub == "2":
                app.update_task(task_id, completed=True)
            elif sub == "3":
                app.update_task(task_id, completed=False)

        elif choice == "4":
            task_id = int(input("Enter task ID to delete: "))
            app.delete_task(task_id)

        elif choice == "5":
            print("👋 Exiting Todo App. Goodbye!")
            break

        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
