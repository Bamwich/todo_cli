import sqlite3
import os

# Define the database file name
DB_FILE = "todo.db"

def init_db():
    """
    Initializes the database and creates the 'tasks' table if it doesn't exist.
    """
    # The connect function opens a connection to the SQLite database file.
    # If the file doesn't exist, it will be created.
    con = sqlite3.connect(DB_FILE)

    # A cursor object is used to execute SQL statements on the database.
    cur = con.cursor()

    # We use """triple quotes""" for a multi-line string to write our SQL command.
    # This command creates a table named 'tasks' only IF it does NOT already EXIST.
    # This prevents errors if we run the script multiple times.
    cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    # commit() saves the changes we made to the database file.
    con.commit()

    # It's good practice to close the connection when we're done.
    con.close()
    print(f"Database '{DB_FILE}' initialized successfully.")

def add_task(name):
    """
    Adds a new task to the database.
    """
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()

    # The SQL INSERT statement adds a new row to the 'tasks' table.
    # We use '?' as a placeholder for the values we want to insert.
    # This is a security best practice called "parameterized queries"
    # to prevent a vulnerability called SQL injection.
    cur.execute("INSERT INTO tasks (name, status) VALUES (?, ?)", (name, "pending"))

    con.commit()
    con.close()
    print(f"Added task: '{name}'")


def view_tasks():
    """
    Retrieves and displays all tasks from the database.
    """
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()

    # SELECT * FROM tasks fetches all columns (*) from all rows in the tasks table.
    cur.execute("SELECT * FROM tasks")

    # cur.fetchall() retrieves all rows from the query result as a list of tuples.
    tasks = cur.fetchall()

    con.close()

    print("\n--- To-Do List ---")
    if not tasks:
        print("No tasks yet. Add one!")
    else:
        for task in tasks:
            # Each 'task' is a tuple, e.g., (1, 'Learn Python', 'pending')
            print(f"ID: {task[0]}, Task: {task[1]}, Status: {task[2]}")
    print("--------------------")


def complete_task(task_id):
    """
    Marks a task as completed.
    """
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()

    # UPDATE changes existing data.
    # We update the 'status' column for the row where the 'id' matches.
    cur.execute("UPDATE tasks SET status = ? WHERE id = ?", ("completed", task_id))

    # Check if any row was actually modified.
    if cur.rowcount == 0:
        print(f"No task found with ID {task_id}.")
    else:
        print(f"Task {task_id} marked as completed.")

    con.commit()
    con.close()


def delete_task(task_id):
    """
    Deletes a task from the database.
    """
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()

    # DELETE removes rows.
    # We remove the row where the 'id' matches.
    cur.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    if cur.rowcount == 0:
        print(f"No task found with ID {task_id}.")
    else:
        print(f"Task {task_id} deleted.")

    con.commit()
    con.close()


def main():
    """
    Main function to run the interactive CLI loop.
    """
    init_db()

    while True:
        print("\n=== To-Do List Menu ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            name = input("Enter task name: ")
            add_task(name)
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            try:
                task_id = int(input("Enter task ID to complete: "))
                complete_task(task_id)
            except ValueError:
                print("Invalid input. Please enter a numeric ID.")
        elif choice == '4':
            try:
                task_id = int(input("Enter task ID to delete: "))
                delete_task(task_id)
            except ValueError:
                print("Invalid input. Please enter a numeric ID.")
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

