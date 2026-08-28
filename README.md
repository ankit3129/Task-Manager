# Advanced Task Manager

A command-line Task Manager built with Python that allows users to create, manage, search, filter, sort, and permanently store tasks using a JSON file.

## Features

* Add new tasks
* Assign a unique ID to each task
* Add task title and description
* Set task priority:

  * High
  * Medium
  * Low
* Set due dates
* Track task status
* Edit existing tasks
* Mark tasks as complete
* Delete tasks
* Search tasks using keywords from the title or description
* Filter tasks by:

  * Priority
  * Status
  * Due date
* Sort tasks by ID or priority
* Store tasks permanently using a JSON file
* Load saved tasks automatically when the program starts

## Task Information

Each task contains:

```text
ID
Title
Description
Priority
Due Date
Status
Created Date
```

Example:

```json
{
    "id": 1,
    "title": "Learn Python",
    "description": "Study classes and JSON",
    "priority": "High",
    "status": "incomplete",
    "due_date": "30/08/26",
    "created_date": "28/08/26"
}
```

## Menu

```text
1. Add task
2. View task
3. Edit task
4. Complete task
5. Delete task
6. Search from keyword
7. Filter
8. Sort
9. Exit
```

## Technologies Used

* Python
* JSON
* File Handling
* Object-Oriented Programming
* Lists
* Dictionaries
* Loops
* Lambda Functions

## How to Run

1. Make sure Python is installed.
2. Clone this repository.
3. Open the project folder in your terminal.
4. Run:

```bash
python main.py
```

The program will automatically create/use `TaskData.json` to store your tasks.

## What I Learned

This project helped me practice several Python concepts together, including:

* Classes and objects
* Methods
* Lists and dictionaries
* Loops and conditional statements
* Searching through data
* Filtering and sorting
* Reading and writing JSON files
* Persistent data storage
* Basic error handling
* Building a menu-driven application

## Future Improvements

Some features I plan to add in the future:

* Automatic task ID generation
* Better input validation
* Proper date handling using `datetime`
* Overdue task detection
* Better priority sorting
* Transaction/history-style task logs
* More advanced task statistics
* Improved error handling
* Cleaner code through additional helper methods

## Project Status

🚧 **Completed beginner/intermediate version**

This project was built as part of my journey learning Python and Object-Oriented Programming.
