import json
import argparse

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

def add(description: str = ""):
    """
    Add a task with 
    Args:
        description (str): _description_
    """
    tasks = load_tasks()

    tasks.append({
        "id": max([task['id'] for task in tasks], default=0) + 1,
        "description": description,
        "status": "todo", # move this to an enum
        "done": False
    })

    save_tasks(tasks)


parser = argparse.ArgumentParser(description='simple task manager in cli')
parser.add_argument("action")
parser.add_argument("task_description")
args = parser.parse_args()

if args.action == 'add':
    add(args.task_description)
