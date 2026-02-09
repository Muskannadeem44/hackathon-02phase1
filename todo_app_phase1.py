#!/usr/bin/env python3
"""
Phase 1 In-Memory Todo Console App
A complete, ready-to-run terminal-based todo application with all data stored in memory.
Features: Add, View, Update, Delete, Mark Complete/Incomplete tasks.
"""

import sys


class TodoApp:
    """
    A simple in-memory todo list manager.
    All data is stored in Python dictionaries and lists (in memory only).
    """
    
    def __init__(self):
        """Initialize the todo app with an empty task list and ID counter."""
        self.tasks = {}  # Dictionary to store tasks: {id: {'title': ..., 'desc': ..., 'completed': ...}}
        self.next_id = 1  # Counter for generating unique task IDs
    
    def add_task(self, title, description=""):
        """
        Add a new task to the todo list.
        
        Args:
            title (str): The title of the task (required)
            description (str): Optional description of the task
        
        Returns:
            int: The ID of the newly created task
        """
        task_id = self.next_id
        self.tasks[task_id] = {
            'title': title,
            'description': description,
            'completed': False
        }
        self.next_id += 1
        return task_id
    
    def view_tasks(self):
        """
        Display all tasks in a formatted table.
        Shows ID, Title, Status, and Description.
        """
        if not self.tasks:
            print("\nNo tasks found. Your todo list is empty!")
            return
        
        print("\n" + "="*70)
        print(f"{'ID':<4} {'Status':<10} {'Title':<25} {'Description'}")
        print("-"*70)
        
        for task_id, task_data in self.tasks.items():
            status = "✓ Done" if task_data['completed'] else "○ Pending"
            title = task_data['title'][:23] + ".." if len(task_data['title']) > 23 else task_data['title']
            desc = task_data['description'][:30] if task_data['description'] else ""
            print(f"{task_id:<4} {status:<10} {title:<25} {desc}")
        print("="*70)
    
    def update_task(self, task_id, new_title=None, new_description=None):
        """
        Update an existing task's title or description.
        
        Args:
            task_id (int): The ID of the task to update
            new_title (str, optional): New title for the task
            new_description (str, optional): New description for the task
        
        Returns:
            bool: True if update was successful, False otherwise
        """
        if task_id not in self.tasks:
            return False
        
        if new_title is not None:
            self.tasks[task_id]['title'] = new_title
        if new_description is not None:
            self.tasks[task_id]['description'] = new_description
        
        return True
    
    def delete_task(self, task_id):
        """
        Delete a task by its ID.
        
        Args:
            task_id (int): The ID of the task to delete
        
        Returns:
            bool: True if deletion was successful, False otherwise
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False
    
    def mark_complete(self, task_id):
        """
        Mark a task as complete.
        
        Args:
            task_id (int): The ID of the task to mark complete
        
        Returns:
            bool: True if marking was successful, False otherwise
        """
        if task_id in self.tasks:
            self.tasks[task_id]['completed'] = True
            return True
        return False
    
    def mark_incomplete(self, task_id):
        """
        Mark a task as incomplete.
        
        Args:
            task_id (int): The ID of the task to mark incomplete
        
        Returns:
            bool: True if marking was successful, False otherwise
        """
        if task_id in self.tasks:
            self.tasks[task_id]['completed'] = False
            return True
        return False
    
    def get_task_count(self):
        """
        Get the total number of tasks.
        
        Returns:
            int: Number of tasks in the list
        """
        return len(self.tasks)
    
    def get_completed_count(self):
        """
        Get the number of completed tasks.
        
        Returns:
            int: Number of completed tasks
        """
        return sum(1 for task in self.tasks.values() if task['completed'])


def display_menu():
    """Display the main menu options to the user."""
    print("\n" + "="*50)
    print("         TODO LIST APPLICATION")
    print("="*50)
    print("1. Add Task")
    print("2. View Tasks") 
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")
    print("="*50)


def get_user_input(prompt):
    """
    Get input from the user with a prompt.
    
    Args:
        prompt (str): The prompt to display to the user
    
    Returns:
        str: The user's input
    """
    return input(prompt).strip()


def get_task_id(app_instance):
    """
    Helper function to get a valid task ID from the user.
    
    Args:
        app_instance (TodoApp): The TodoApp instance to validate against
    
    Returns:
        int or None: The task ID if valid, None otherwise
    """
    try:
        task_id = int(get_user_input("Enter task ID: "))
        if task_id not in app_instance.tasks:
            print(f"Error: No task found with ID {task_id}")
            return None
        return task_id
    except ValueError:
        print("Error: Please enter a valid number for task ID")
        return None


def main():
    """Main function to run the Todo App."""
    print("Welcome to the Phase 1 In-Memory Todo Console App!")
    print("All data is stored in memory only (no database/files).")
    
    # Create the todo app instance
    app = TodoApp()
    
    # Add some sample tasks to demonstrate the app
    app.add_task("Learn Python", "Complete Python basics tutorial")
    app.add_task("Buy groceries", "Milk, eggs, bread, fruits")
    app.add_task("Exercise", "Go for a 30-minute run")
    
    while True:
        display_menu()
        
        choice = get_user_input("Enter your choice (1-7): ")
        
        if choice == '1':
            # Add Task
            title = get_user_input("Enter task title: ")
            if not title:
                print("Error: Task title cannot be empty!")
                continue
            
            description = get_user_input("Enter task description (optional, press Enter to skip): ")
            
            task_id = app.add_task(title, description)
            print(f"Task added successfully! ID: {task_id}")
        
        elif choice == '2':
            # View Tasks
            app.view_tasks()
        
        elif choice == '3':
            # Update Task
            if not app.tasks:
                print("No tasks to update. Add some tasks first!")
                continue
                
            app.view_tasks()
            task_id = get_task_id(app)
            if task_id is None:
                continue
            
            task = app.tasks[task_id]
            print(f"Current task: {task['title']}")
            if task['description']:
                print(f"Current description: {task['description']}")
            
            new_title = get_user_input(f"Enter new title (or press Enter to keep '{task['title']}'): ")
            new_desc = get_user_input(f"Enter new description (or press Enter to keep current): ")
            
            # Only update if user provided new values
            updated_title = new_title if new_title else None
            updated_desc = new_desc if new_desc else None
            
            if app.update_task(task_id, updated_title, updated_desc):
                print(f"Task {task_id} updated successfully!")
            else:
                print(f"Failed to update task {task_id}")
        
        elif choice == '4':
            # Delete Task
            if not app.tasks:
                print("No tasks to delete. Add some tasks first!")
                continue
                
            app.view_tasks()
            task_id = get_task_id(app)
            if task_id is None:
                continue
            
            confirm = get_user_input(f"Are you sure you want to delete task '{app.tasks[task_id]['title']}'? (y/N): ")
            if confirm.lower() in ['y', 'yes']:
                if app.delete_task(task_id):
                    print(f"Task {task_id} deleted successfully!")
                else:
                    print(f"Failed to delete task {task_id}")
            else:
                print("Deletion cancelled.")
        
        elif choice == '5':
            # Mark Task Complete
            if not app.tasks:
                print("No tasks to mark. Add some tasks first!")
                continue
                
            app.view_tasks()
            task_id = get_task_id(app)
            if task_id is None:
                continue
            
            if app.mark_complete(task_id):
                print(f"Task '{app.tasks[task_id]['title']}' marked as complete!")
            else:
                print(f"Failed to mark task {task_id} as complete")
        
        elif choice == '6':
            # Mark Task Incomplete
            if not app.tasks:
                print("No tasks to mark. Add some tasks first!")
                continue
                
            app.view_tasks()
            task_id = get_task_id(app)
            if task_id is None:
                continue
            
            if app.mark_incomplete(task_id):
                print(f"Task '{app.tasks[task_id]['title']}' marked as incomplete!")
            else:
                print(f"Failed to mark task {task_id} as incomplete")
        
        elif choice == '7':
            # Exit
            print("\nThank you for using the Todo List Application!")
            print(f"You had {app.get_task_count()} tasks, with {app.get_completed_count()} completed.")
            print("Goodbye!")
            sys.exit(0)
        
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")
        
        # Pause to let user see the result before showing the menu again
        input("\nPress Enter to continue...")


# Sample run demonstration (commented out to prevent automatic execution)
"""
Sample Run:

Welcome to the Phase 1 In-Memory Todo Console App!
All data is stored in memory only (no database/files).

==================================================
         TODO LIST APPLICATION
==================================================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
==================================================
Enter your choice (1-7): 2

======================================================================
ID   Status     Title                     Description
----------------------------------------------------------------------
1    ○ Pending  Learn Python              Complete Python basics tutorial
2    ○ Pending  Buy groceries             Milk, eggs, bread, fruits
3    ○ Pending  Exercise                  Go for a 30-minute run
======================================================================

Press Enter to continue...
==================================================
         TODO LIST APPLICATION
==================================================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
==================================================
Enter your choice (1-7): 5

Enter task ID: 1
Task 'Learn Python' marked as complete!
Press Enter to continue...
==================================================
         TODO LIST APPLICATION
==================================================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
==================================================
Enter your choice (1-7): 2

======================================================================
ID   Status     Title                     Description
----------------------------------------------------------------------
1    ✓ Done     Learn Python              Complete Python basics tutorial
2    ○ Pending  Buy groceries             Milk, eggs, bread, fruits
3    ○ Pending  Exercise                  Go for a 30-minute run
======================================================================

Press Enter to continue...
==================================================
         TODO LIST APPLICATION
==================================================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
==================================================
Enter your choice (1-7): 7

Thank you for using the Todo List Application!
You had 3 tasks, with 1 completed.
Goodbye!
"""


if __name__ == "__main__":
    main()