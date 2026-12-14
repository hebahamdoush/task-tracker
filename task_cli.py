
import json
from datetime import datetime 
import sys

TASKS_FILE = "tasks.json"



def load_tasks():
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)

            if not isinstance(tasks, list):
                raise ValueError("Tasks data must be a list.")

            return tasks

    except FileNotFoundError:
        save_tasks([])
        return []

    except json.JSONDecodeError:
        print("Error: tasks.json contains invalid JSON.")
        raise SystemExit(1)



def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)




def add_task(description):
    tasks = load_tasks()

    # Generate a unique ID
    if tasks:
        new_id = max(task["id"] for task in tasks) + 1
    else:
        new_id = 1

    # Get current date and time
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Create the new task
    task = {
        "id": new_id,
        "description": description,
        "status": "todo",             # default status
        "createdAt": current_time,
        "updatedAt": current_time
    }

    # Add task to the list
    tasks.append(task)

    # Save tasks to JSON
    save_tasks(tasks)

    print(f"Task added successfully (ID: {new_id})")


def list_tasks(status=None):
    tasks = load_tasks()

    if status is not None:
        tasks = [
            task for task in tasks
            if task["status"] == status
        ]

    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Your Tasks ---")

    for task in tasks:
        print(f"\nID: {task['id']}")
        print(f"Description: {task['description']}")
        print(f"Status: {task['status']}")
        print(f"Created At: {task['createdAt']}")
        print(f"Updated At: {task['updatedAt']}")

    print("\n------------------")



def update_task(task_id, new_description):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["description"] = new_description

            task["updatedAt"] = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            save_tasks(tasks)

            print(f"Task updated successfully (ID: {task_id})")
            return

    print(f"Task with ID {task_id} not found.")



def delete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)

            save_tasks(tasks)

            print(f"Task deleted successfully (ID: {task_id})")
            return

    print(f"Task with ID {task_id} not found.")


def mark_task(task_id, status):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:

            task["status"] = status

            task["updatedAt"] = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            save_tasks(tasks)

            print(f"Task marked as {status} successfully (ID: {task_id})")
            return

    print(f"Task with ID {task_id} not found.")




###############################################################



if len(sys.argv) >= 2:
    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide a task description.")
        else:
             description = " ".join(sys.argv[2:]).strip()

             if not description:
                 print("Error: Task description cannot be empty.")
             else:
                  add_task(description)

    elif command == "list":
        if len(sys.argv) == 2:
           list_tasks()

        elif len(sys.argv) == 3:
            status = sys.argv[2]

            if status in ["done", "todo", "in-progress"]:
                list_tasks(status)
            else:
                print("Invalid status.")

        else:
           print("Invalid list command.")

    elif command == "update":
        if len(sys.argv) < 4:
            print("Error: Please provide task ID and description.")
        else:
            try:
                task_id = int(sys.argv[2])
                description = " ".join(sys.argv[3:]).strip()

                if not description:
                     print("Error: Task description cannot be empty.")
                else:
                     update_task(task_id, description)
            except ValueError:
                print("Error: Task ID must be a number.")

    elif command == "delete":
        if len(sys.argv) < 3:
            print("Error: Please provide task ID.")
        else:
            try:
                task_id = int(sys.argv[2])
                delete_task(task_id)
            except ValueError:
                print("Error: Task ID must be a number.")

    elif command == "mark-in-progress":
        if len(sys.argv) < 3:
            print("Error: Please provide task ID.")
        else:
            try:
                task_id = int(sys.argv[2])
                mark_task(task_id, "in-progress")
            except ValueError:
                print("Error: Task ID must be a number.")

    elif command == "mark-done":
        if len(sys.argv) < 3:
            print("Error: Please provide task ID.")
        else:
            try:
                task_id = int(sys.argv[2])
                mark_task(task_id, "done")
            except ValueError:
                print("Error: Task ID must be a number.")

    else:
        print("Unknown command.")

else:
    print("Please provide a command.")




