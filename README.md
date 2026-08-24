# Persistent Priority Queue

A simple Priority Queue implementation in Python that stores data permanently using a JSON file.

## Features

- Add tasks with different priorities
- Highest priority task is processed first
- View the highest priority task using Peek
- Remove the highest priority task using Dequeue
- Update the priority of an existing task
- Remove a task from the queue
- Prevent duplicate tasks
- Validate priority input
- Save queue data in a JSON file
- Load saved data when the program starts

## Technologies Used

- Python
- JSON
- File Handling

## Project Structure

persistent-priority-queue

 ─ module.py
 ─ queue.json
 ─ README.md

## How It Works

The project stores tasks in a JSON file called queue.json.

Each task contains:

- Item name
- Priority

The task with the highest priority is placed at the front of the queue.

Example:

Task A → Priority 5  
Task B → Priority 10  
Task C → Priority 2

Queue order:

Task B → Task A → Task C

## Operations

### Insert

Adds a new task with a priority.

queue.insert("Task A", 5)

### Peek

Returns the highest priority task without removing it.

queue.peek()

### Dequeue

Removes and returns the highest priority task.

queue.dequeue()

### Update Priority

Changes the priority of an existing task.

queue.update_priority("Task A", 10)

### Remove

Removes a specific task from the queue.

queue.remove("Task A")

### Is Empty

Checks whether the queue is empty.

queue.is_empty()

## How to Run

Make sure Python is installed.

Open the project folder in VS Code and run:

python module.py

## Persistence

The queue data is stored in queue.json.

When the program is closed and started again, the saved tasks are loaded automatically.

## Purpose

This project demonstrates the implementation of a Priority Queue with persistent storage using Python and JSON.