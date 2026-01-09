# Python CLI To-Do List with SQLite

## Project Intent
This project is designed to help learn **Python** and **Database Management** (specifically SQLite) through a practical, hands-on application. It's tailored for an Emerging Technology Specialist looking to move into Data Engineering and AI Engineering.

## Current Progress
We have implemented a full **CRUD** (Create, Read, Update, Delete) cycle:
- **Create**: Add tasks to the database with a "pending" status.
- **Read**: Display all tasks from the database.
- **Update**: Mark tasks as "completed" using their unique ID.
- **Delete**: Remove tasks from the database by ID.

## Core Concepts Learned
1. **SQLite Basics**: Table creation, primary keys, and data types (`INTEGER`, `TEXT`).
2. **SQL Statements**: `INSERT`, `SELECT`, `UPDATE`, `DELETE`.
3. **Python Database Integration**: Using the `sqlite3` library, connection management, and cursors.
4. **Security**: Using parameterized queries (`?`) to prevent SQL Injection.
5. **CLI Logic**: Building an interactive main loop with `while`, `if/elif/else`, and `input()`.
6. **Error Handling**: Using `try/except` to handle invalid user input.

## How to Run
To start the application, navigate to this directory in your terminal and run:
```bash
python3 main.py
```

## Next Steps / Ideas
- **Filter Tasks**: Show only pending or only completed tasks.
- **Input Validation**: Ensure task names aren't empty.
- **Due Dates**: Add a column for task deadlines.
- **Web Interface**: Transition the logic to a simple web app using Flask or FastAPI.
