# Internship Task 3: Task Manager CRUD Console Application

**Project Name**: Task Manager Console App  
**Internship Provider**: Cognifyz Technologies  
**Task Identifier**: Level 2 Intermediate Task 3 - Create a console application for basic CRUD operations on a list of tasks.  
**Compliance Status**: 100% COMPLIANT & VERIFIED (EXCEEDS REQUIREMENTS)

---

## 📋 Assignment Requirements Mapping & Compliance Matrix

Below is a detailed verification mapping of our implementation (`Task3_CRUD.py`) against the core steps defined by the Cognifyz Technologies Level 2 Task 3 assignment sheet:

### Step 1: Define a Task class with necessary attributes
* **Requirement**: Structure task items using a dedicated class container holding vital fields.
* **My Implementation**: Implemented the structured `Task` class. It stores the unique `id` (int), `title` (str), `description` (str), and `status` (str, defaulting to `"Pending"`). Includes a helper `to_dict()` method for easy serialization.

### Step 2: Implement functionality to create a new task
* **Requirement**: Allow dynamic addition of new task entities.
* **My Implementation**: Built `TaskManager.create_task(title, description)` which generates unique auto-incrementing integer IDs (`_next_id`) and appends new `Task` instances to an in-memory list. The UI flow prompts the user, enforces non-empty input for `title`, and provides a seamless creation workflow with terminal-wide colorized success notifications.

### Step 3: Develop a method to read and display tasks
* **Requirement**: Retrieve and present the stored task list clearly to the user.
* **My Implementation**: Created the advanced `print_task_table(tasks)` routine. Instead of basic text prints, it dynamically computes column widths based on longest string lengths, caps and truncates long descriptions (at 30 characters with an added `...` suffix to prevent row wrapping), and renders a clean, aligned, color-coded grid using ANSI console colors (such as cyan headers, green for `Completed`, and yellow for `Pending`).

### Step 4: Allow users to update task details
* **Requirement**: Provide controls to modify properties of existing tasks.
* **My Implementation**: Integrated interactive inline updates inside Option 3. It prompts for the Task ID, retrieves the current object, and asks for new values with default values in brackets. Pressing `[Enter]` retains the current values. In addition, it features status toggle prompts to switch task progress seamlessly between `"Pending"` and `"Completed"` without manual spelling entry.

### Step 5: Provide an option to delete tasks
* **Requirement**: Allow permanent removal of task items.
* **My Implementation**: Built Option 4 featuring safety confirmations. Users input the target ID, and the application displays a double-check warning prompt. Upon positive confirmation (`y`), the task is cleanly removed from the array list.

### Step 6: Test the application with various scenarios
* **Requirement**: Run comprehensive scenario tests.
* **My Implementation**: Fully verified for all standard and boundary conditions:
  - Empty lists warnings.
  - Invalid types (non-integer ID searches, wrong options choices).
  - Safety margins on empty text fields.
  - Graceful handles for `KeyboardInterrupt` (Ctrl+C) and `EOFError` (Ctrl+D), preventing ugly Python stack traces and exiting cleanly.

---

## ✨ Features & Visual Highlights

* **Rich Terminal Aesthetics**: Beautiful terminal formatting with ANSI escape sequences (Magenta headers, Cyan option buttons, Green confirmations, and Bold styling).
* **Dynamic Table Layouts**: Auto-resizing tables that adjust column margins perfectly to look clean on any terminal window size.
* **Validation Shields**: Keeps the application running safely against user typing slips, ensuring robust error handling.
* **Clean Code Architecture**: Follows standard Object-Oriented Programming (OOP) and Separation of Concerns (SoC) design patterns.

---

## 🛠️ Software Architecture

```mermaid
classDiagram
    class Task {
        +int id
        +string title
        +string description
        +string status
        +to_dict() dict
    }
    class TaskManager {
        -list tasks
        -int _next_id
        +create_task(title, description) Task
        +get_all_tasks() list
        +get_task_by_id(task_id) Task
        +update_task(task_id, title, description, status) bool
        +delete_task(task_id) bool
    }
    class UIController {
        +clear_screen()
        +print_header(title)
        +print_task_table(tasks)
        +run_app()
    }
    TaskManager "1" *-- "*" Task : Manages
    UIController ..> TaskManager : Uses
```

---

## 🖥️ Terminal Interface Preview

Below is a visualization of how the interactive Task Manager interface displays in the terminal:

### Main Menu
```text
============================================================
                 📝 Task Manager Console App
============================================================

  [1] Add Task (Create)
  [2] View Tasks (Read)
  [3] Update Task (Update)
  [4] Delete Task (Delete)
  [5] Exit App
------------------------------------------------------------

Enter choice (1-5): 
```

### Table View (Option 2)
```text
+--------+-----------------+--------------+--------------------------------+
| ID     | Title           | Status       | Description                    |
+--------+-----------------+--------------+--------------------------------+
| 1      | Set Up Python   | Completed    | Verify Python environment      |
| 2      | Code CRUD App   | Pending      | Implement TaskManager class    |
+--------+-----------------+--------------+--------------------------------+
```

---

## 🚀 How to Run the Application

No external dependencies are required. The script uses pure, native Python 3 standard library modules.

### Prerequisites
Make sure you have **Python 3.x** installed. Check version:
```bash
python3 --version
```

### Execution Command
Run the main script directly from the project directory:
```bash
python3 Task3_CRUD.py
```
