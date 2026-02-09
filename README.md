# Todo List Application

A simple console-based todo list application that stores tasks in memory only.

## Features

- Add tasks with title and optional description
- View all tasks (showing ID, title, status)
- Update tasks by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete

## Requirements

- Python 3.13 or higher

## How to Run

1. Make sure you have Python 3.13+ installed on your system
2. Navigate to the project directory in your terminal
3. Run the following command:

```bash
python main.py
```

## Usage

The application presents a menu with the following options:

1. Add a new task - Allows you to add a new task with a title and optional description
2. View all tasks - Displays all tasks with their ID, status, title, and description
3. Update a task - Updates an existing task by ID
4. Delete a task - Removes a task by ID
5. Mark task as complete - Marks a task as completed
6. Mark task as incomplete - Marks a task as pending
7. Exit - Closes the application

## Important Notes

- All data is stored in memory only and will be lost when the application closes
- Task IDs are automatically assigned and incremented
- The application validates user inputs to prevent errors