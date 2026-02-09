from todo_manager import TodoManager


def display_menu():
    """Display the main menu options to the user."""
    print("\n" + "="*40)
    print("         TODO LIST APPLICATION")
    print("="*40)
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Update a task")
    print("4. Delete a task")
    print("5. Mark task as complete")
    print("6. Mark task as incomplete")
    print("7. Exit")
    print("="*40)


def get_user_choice():
    """
    Get and validate the user's menu choice.
    
    Returns:
        int: The user's menu choice (1-7)
    """
    while True:
        try:
            choice = int(input("Enter your choice (1-7): "))
            if 1 <= choice <= 7:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def add_task_ui(todo_manager):
    """
    Handle the UI for adding a new task.
    
    Args:
        todo_manager (TodoManager): The TodoManager instance
    """
    print("\n--- ADD NEW TASK ---")
    title = input("Enter task title: ").strip()
    
    if not title:
        print("Task title cannot be empty!")
        return
    
    description = input("Enter task description (optional, press Enter to skip): ").strip()
    
    task_id = todo_manager.add_task(title, description)
    print(f"Task added successfully with ID: {task_id}")


def view_tasks_ui(todo_manager):
    """
    Handle the UI for viewing all tasks.
    
    Args:
        todo_manager (TodoManager): The TodoManager instance
    """
    print("\n--- ALL TASKS ---")
    tasks = todo_manager.get_all_tasks()
    
    if not tasks:
        print("No tasks found.")
        return
    
    print(f"{'ID':<4} {'Status':<10} {'Title':<20} {'Description'}")
    print("-" * 60)
    
    for task in tasks:
        status = "✓ Done" if task['completed'] else "○ Pending"
        title = task['title'][:18] + ".." if len(task['title']) > 18 else task['title']
        desc = task['description'][:25] + ".." if task['description'] and len(task['description']) > 25 else task['description'] or ""
        print(f"{task['id']:<4} {status:<10} {title:<20} {desc}")


def update_task_ui(todo_manager):
    """
    Handle the UI for updating a task.
    
    Args:
        todo_manager (TodoManager): The TodoManager instance
    """
    print("\n--- UPDATE TASK ---")
    try:
        task_id = int(input("Enter the ID of the task to update: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    task = todo_manager.get_task_by_id(task_id)
    if not task:
        print(f"No task found with ID {task_id}.")
        return
    
    print(f"Current task: {task['title']}")
    if task['description']:
        print(f"Current description: {task['description']}")
    
    new_title = input(f"Enter new title (press Enter to keep '{task['title']}'): ").strip()
    new_description = input(f"Enter new description (press Enter to keep current): ").strip()
    
    # Use the existing values if the user didn't provide new ones
    updated_title = new_title if new_title else task['title']
    updated_description = new_description if new_description else task['description']
    
    if todo_manager.update_task(task_id, updated_title, updated_description):
        print(f"Task {task_id} updated successfully.")
    else:
        print(f"Failed to update task {task_id}.")


def delete_task_ui(todo_manager):
    """
    Handle the UI for deleting a task.
    
    Args:
        todo_manager (TodoManager): The TodoManager instance
    """
    print("\n--- DELETE TASK ---")
    try:
        task_id = int(input("Enter the ID of the task to delete: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    task = todo_manager.get_task_by_id(task_id)
    if not task:
        print(f"No task found with ID {task_id}.")
        return
    
    confirm = input(f"Are you sure you want to delete task '{task['title']}'? (y/N): ").lower()
    if confirm == 'y':
        if todo_manager.delete_task(task_id):
            print(f"Task {task_id} deleted successfully.")
        else:
            print(f"Failed to delete task {task_id}.")
    else:
        print("Deletion cancelled.")


def mark_task_complete_ui(todo_manager):
    """
    Handle the UI for marking a task as complete.
    
    Args:
        todo_manager (TodoManager): The TodoManager instance
    """
    print("\n--- MARK TASK COMPLETE ---")
    try:
        task_id = int(input("Enter the ID of the task to mark as complete: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    task = todo_manager.get_task_by_id(task_id)
    if not task:
        print(f"No task found with ID {task_id}.")
        return
    
    if todo_manager.mark_task_complete(task_id):
        print(f"Task '{task['title']}' marked as complete.")
    else:
        print(f"Failed to mark task {task_id} as complete.")


def mark_task_incomplete_ui(todo_manager):
    """
    Handle the UI for marking a task as incomplete.
    
    Args:
        todo_manager (TodoManager): The TodoManager instance
    """
    print("\n--- MARK TASK INCOMPLETE ---")
    try:
        task_id = int(input("Enter the ID of the task to mark as incomplete: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    task = todo_manager.get_task_by_id(task_id)
    if not task:
        print(f"No task found with ID {task_id}.")
        return
    
    if todo_manager.mark_task_incomplete(task_id):
        print(f"Task '{task['title']}' marked as incomplete.")
    else:
        print(f"Failed to mark task {task_id} as incomplete.")


def main():
    """Main function to run the Todo List Application."""
    print("Welcome to the Todo List Application!")
    todo_manager = TodoManager()
    
    # Add some sample tasks for demonstration
    todo_manager.add_task("Learn Python", "Complete Python basics tutorial")
    todo_manager.add_task("Buy groceries", "Milk, eggs, bread, fruits")
    todo_manager.add_task("Exercise", "Go for a 30-minute run")
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            add_task_ui(todo_manager)
        elif choice == 2:
            view_tasks_ui(todo_manager)
        elif choice == 3:
            update_task_ui(todo_manager)
        elif choice == 4:
            delete_task_ui(todo_manager)
        elif choice == 5:
            mark_task_complete_ui(todo_manager)
        elif choice == 6:
            mark_task_incomplete_ui(todo_manager)
        elif choice == 7:
            print("\nThank you for using the Todo List Application. Goodbye!")
            break
        
        # Pause to let user see the result before showing the menu again
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()