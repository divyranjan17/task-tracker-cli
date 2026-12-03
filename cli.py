import json
import argparse
from datetime import datetime, timezone

TASKS_DB = 'tasks.json'

def load_tasks():
    try:
        with open(TASKS_DB, 'r') as f:
            tasks = json.load(f)
            if tasks is None:
                return []
            return tasks
    except FileNotFoundError:
        return [] # opening with w will create a new file

def save_tasks(tasks: list):
    with open(TASKS_DB, 'w') as f:
        json.dump(tasks, f)

def add(description: str):
    """
    Add a task with 
    Args:
        description (str): _description_
    """
    # validate if description is a valid string and trim whitespaces at beginning and end
    if not isinstance(description, str):
        raise TypeError('Description must be a string')
    
    description = description.strip()
    if not description:
        raise ValueError('Description cannot be empty')
    
    tasks = load_tasks()
    now = datetime.now(timezone.utc).isoformat()

    tasks.append({
        "id": max([task['id'] for task in tasks], default=0) + 1,
        "description": description,
        "status": "todo", # move this to an enum
        "createdAt": now,
        "updatedAt": now
    })

    save_tasks(tasks)


parser = argparse.ArgumentParser(description='simple task manager in cli')
parser.add_argument("action")
parser.add_argument("task_description")

if __name__ == "__main__":
    args = parser.parse_args()

    if args.action == "add":
        add(args.task_description)
