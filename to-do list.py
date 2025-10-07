def display_menu():
    """Displays the main menu options to the user."""
    print("\n--- To-Do List Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Complete")
    print("4. Exit")
    print("-" * 25)

def add_task(todo_list):
    """Prompts the user for a task and adds it to the list."""
    task = input("Enter the task description: ")
    # Each task is stored as a dictionary: {'task': description, 'completed': False}
    todo_list.append({'task': task, 'completed': False})
    print(f"Task '{task}' added successfully!")

def view_tasks(todo_list):
    """Displays all tasks with their completion status."""
    if not todo_list:
        print("\nYour To-Do list is empty!")
        return

    print("\n--- Your To-Do List ---")
    for index, item in enumerate(todo_list):
        # Determine the status display
        status = "[DONE]" if item['completed'] else "[TODO]"
        # Print the task number, status, and description
        print(f"{index + 1}. {status} {item['task']}")
    print("-" * 25)

def mark_task_complete(todo_list):
    """Allows the user to mark a task as complete using its number."""
    view_tasks(todo_list)

    if not todo_list:
        return # Exit if the list is empty (view_tasks already handled the message)

    try:
        # Get the task number from the user
        task_num = int(input("Enter the number of the task to mark as complete: "))
        # Adjust for 0-based indexing (user sees 1, 2, 3... but the list uses 0, 1, 2...)
        task_index = task_num - 1

        # Validate the index
        if 0 <= task_index < len(todo_list):
            if todo_list[task_index]['completed']:
                print(f"Task {task_num} is already marked as complete.")
            else:
                todo_list[task_index]['completed'] = True
                print(f"Task '{todo_list[task_index]['task']}' marked as complete!")
        else:
            print("Invalid task number. Please try again.")

    except ValueError:
        print("Invalid input. Please enter a number.")
    except Exception as e:
        print(f"An error occurred: {e}")


def main():
    """The main function to run the To-Do List program."""
    # Initialize an empty list to store our tasks
    # We will use a list of dictionaries
    todo_list = []

    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_task(todo_list)
        elif choice == '2':
            view_tasks(todo_list)
        elif choice == '3':
            mark_task_complete(todo_list)
        elif choice == '4':
            print("Exiting the To-Do List program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

# This ensures the main function runs when the script is executed
if __name__ == "__main__":
    main()