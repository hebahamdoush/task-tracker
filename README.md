# Task Tracker CLI

A simple command-line task management application built with Python.

## Features

- Add new tasks.
- List all tasks.
- Update task descriptions.
- Delete tasks.
- Mark tasks as in-progress or done.
- Filter tasks by status.
- Store tasks in a JSON file.

## Requirements

- Python 3

## How to Run

Clone the repository:

```bash
git clone https://github.com/hebahamdoush/task-tracker.git
```

Navigate to the project folder:

```bash
cd task_tracker
```

## Commands

Add a task:

```bash
python task_cli.py add "learn python"
```

List all tasks:

```bash
python task_cli.py list
```

Update a task:

```bash
python task_cli.py update 1 "Learn OOP"
```

Delete a task:

```bash
python task_cli.py delete 1
```

Mark a task as in progress:

```bash
python task_cli.py mark-in-progress 1
```

Mark a task as done:

```bash
python task_cli.py mark-done 1
```

Filter tasks:

```bash
python task_cli.py list done
python task_cli.py list todo
python task_cli.py list in-progress
```

## Data Storage

Tasks are stored locally in `tasks.json`.

## Author

Created as a beginner Python project.
