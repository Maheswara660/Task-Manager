#!/usr/bin/env python3
import sys
import os

# Terminal Color Codes
RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
CYAN = "\033[1;36m"
RED = "\033[1;31m"
WHITE = "\033[1;37m"
MAGENTA = "\033[1;35m"
GRAY = "\033[90m"

class Task:
    """Represents a single Task in the system."""
    def __init__(self, task_id: int, title: str, description: str, status: str = "Pending"):
        self.id = task_id
        self.title = title
        self.description = description
        self.status = status  # Expected: "Pending" or "Completed"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status
        }


class TaskManager:
    """Manages CRUD operations for an in-memory list of tasks."""
    def __init__(self):
        self.tasks = []
        self._next_id = 1

    def create_task(self, title: str, description: str) -> Task:
        """Adds a new task with an automatically generated unique ID."""
        task = Task(self._next_id, title.strip(), description.strip())
        self.tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self):
        """Returns the list of all tasks."""
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Task:
        """Retrieves a task by its unique ID. Returns None if not found."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: str = None, description: str = None, status: str = None) -> bool:
        """Updates a task's details. Returns True if task was found and updated, False otherwise."""
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        if title is not None:
            task.title = title.strip()
        if description is not None:
            task.description = description.strip()
        if status is not None:
            task.status = status.strip()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by ID. Returns True if task was found and deleted, False otherwise."""
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False


# UI Helper Functions
def clear_screen():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title_text: str):
    width = 60
    print(f"\n{MAGENTA}{'=' * width}{RESET}")
    print(f"{BOLD}{WHITE}{title_text.center(width)}{RESET}")
    print(f"{MAGENTA}{'=' * width}{RESET}\n")

def print_success(msg: str):
    print(f"\n{GREEN}✔ {msg}{RESET}")

def print_error(msg: str):
    print(f"\n{RED}✘ {msg}{RESET}")

def print_warning(msg: str):
    print(f"\n{YELLOW}⚠ {msg}{RESET}")

def get_input(prompt: str, required: bool = True) -> str:
    """Helper to prompt for user input, validating non-empty input if required."""
    while True:
        try:
            val = input(prompt).strip()
            if required and not val:
                print_error("Input cannot be empty. Please enter a value.")
                continue
            return val
        except (KeyboardInterrupt, EOFError):
            print("\n")
            print_warning("Input cancelled. Returning to main menu.")
            return ""

def print_task_table(tasks):
    """Prints a beautiful, aligned, color-coded task list in tabular format."""
    if not tasks:
        print_warning("No tasks found. Use 'Add Task' to create one!")
        return

    # Calculate column widths
    id_width = 6
    title_width = max(max(len(t.title) for t in tasks), 15)
    status_width = 12
    # Dynamic description width capped at 30 characters
    desc_width = max(max(len(t.description) for t in tasks), 20)
    if desc_width > 30:
        desc_width = 30

    # Table borders
    border_line = f"{GRAY}+{'-' * (id_width + 2)}+{'-' * (title_width + 2)}+{'-' * (status_width + 2)}+{'-' * (desc_width + 2)}+{RESET}"
    
    # Header
    print(border_line)
    print(f"{GRAY}|{RESET} {BOLD}{CYAN}{'ID':<{id_width}}{RESET} {GRAY}|{RESET} {BOLD}{CYAN}{'Title':<{title_width}}{RESET} {GRAY}|{RESET} {BOLD}{CYAN}{'Status':<{status_width}}{RESET} {GRAY}|{RESET} {BOLD}{CYAN}{'Description':<{desc_width}}{RESET} {GRAY}|{RESET}")
    print(border_line)

    for task in tasks:
        # Format Status with colors
        status_color = GREEN if task.status.lower() == "completed" else YELLOW
        formatted_status = f"{status_color}{task.status:<{status_width}}{RESET}"
        
        # Trim description if it exceeds width limit
        desc = task.description
        if len(desc) > desc_width:
            desc = desc[:desc_width - 3] + "..."
            
        # Display Row
        print(f"{GRAY}|{RESET} {WHITE}{task.id:<{id_width}}{RESET} {GRAY}|{RESET} {WHITE}{task.title:<{title_width}}{RESET} {GRAY}|{RESET} {formatted_status} {GRAY}|{RESET} {GRAY}{desc:<{desc_width}}{RESET} {GRAY}|{RESET}")

    print(border_line)


def run_app():
    clear_screen()
    manager = TaskManager()

    while True:
        print_header("📝 Task Manager Console App")
        print(f"  {CYAN}[1]{RESET} {BOLD}Add Task (Create){RESET}")
        print(f"  {CYAN}[2]{RESET} {BOLD}View Tasks (Read){RESET}")
        print(f"  {CYAN}[3]{RESET} {BOLD}Update Task (Update){RESET}")
        print(f"  {CYAN}[4]{RESET} {BOLD}Delete Task (Delete){RESET}")
        print(f"  {CYAN}[5]{RESET} {BOLD}Exit App{RESET}")
        print(f"{MAGENTA}{'-' * 60}{RESET}")

        try:
            choice = input(f"\n{BOLD}{WHITE}Enter choice (1-5): {RESET}").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n")
            print_success("Thank you for using Task Manager. Goodbye!")
            break

        if choice == "1":
            print_header("✨ Add New Task")
            title = get_input(f"{BOLD}{CYAN}Enter Task Title: {RESET}", required=True)
            if not title:
                continue
            desc = get_input(f"{BOLD}{CYAN}Enter Task Description: {RESET}", required=False)
            task = manager.create_task(title, desc)
            print_success(f"Task '{task.title}' created successfully with ID: {BOLD}{task.id}{RESET}!")

        elif choice == "2":
            print_header("📋 View All Tasks")
            print_task_table(manager.get_all_tasks())
            input(f"\n{GRAY}Press Enter to return to main menu...{RESET}")

        elif choice == "3":
            print_header("✏️ Update Task")
            tasks = manager.get_all_tasks()
            if not tasks:
                print_warning("No tasks to update!")
                continue
            
            print_task_table(tasks)
            id_str = get_input(f"\n{BOLD}{CYAN}Enter the Task ID to edit: {RESET}", required=True)
            if not id_str:
                continue

            try:
                task_id = int(id_str)
            except ValueError:
                print_error("Invalid ID format! Task ID must be an integer.")
                continue

            task = manager.get_task_by_id(task_id)
            if not task:
                print_error(f"No task found with ID {task_id}.")
                continue

            print(f"\nEditing Task {BOLD}#{task.id}{RESET}: {CYAN}{task.title}{RESET}")
            print(f"{GRAY}(Press Enter to keep current values){RESET}\n")

            new_title = input(f"{BOLD}{WHITE}New Title [{task.title}]: {RESET}").strip()
            new_desc = input(f"{BOLD}{WHITE}New Description [{task.description}]: {RESET}").strip()
            
            # Status toggle logic
            current_status = task.status
            toggle_prompt = "Completed" if current_status == "Pending" else "Pending"
            change_status = input(f"{BOLD}{WHITE}Change status from '{current_status}' to '{toggle_prompt}'? (y/n) [{current_status}]: {RESET}").strip().lower()

            # Set properties if entered
            title_to_update = new_title if new_title else task.title
            desc_to_update = new_desc if new_desc else task.description
            status_to_update = toggle_prompt if change_status == 'y' else task.status

            manager.update_task(task_id, title=title_to_update, description=desc_to_update, status=status_to_update)
            print_success(f"Task #{task_id} successfully updated!")

        elif choice == "4":
            print_header("🗑️ Delete Task")
            tasks = manager.get_all_tasks()
            if not tasks:
                print_warning("No tasks to delete!")
                continue

            print_task_table(tasks)
            id_str = get_input(f"\n{BOLD}{CYAN}Enter the Task ID to delete: {RESET}", required=True)
            if not id_str:
                continue

            try:
                task_id = int(id_str)
            except ValueError:
                print_error("Invalid ID format! Task ID must be an integer.")
                continue

            task = manager.get_task_by_id(task_id)
            if not task:
                print_error(f"No task found with ID {task_id}.")
                continue

            confirm = input(f"\n{BOLD}{RED}Are you sure you want to permanently delete task #{task.id} '{task.title}'? (y/n): {RESET}").strip().lower()
            if confirm == 'y':
                if manager.delete_task(task_id):
                    print_success(f"Task #{task_id} successfully deleted!")
                else:
                    print_error(f"Failed to delete Task #{task_id}.")
            else:
                print_warning("Deletion cancelled.")

        elif choice == "5":
            print_header("👋 Exiting App")
            print_success("Thank you for using Task Manager. Goodbye!")
            break

        else:
            print_error("Invalid option! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    run_app()
