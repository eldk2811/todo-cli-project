def add_task(tasks, title):
    new_task = {
        "id": len(tasks) + 1,
        "title": title,
        "done": False
    }
    tasks.append(new_task)
    return tasks


def list_tasks(tasks):
    return tasks


def mark_done(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return tasks
    raise ValueError("Task not found")


def clear_done(tasks):
    remaining_tasks = []

    for task in tasks:
        if task["done"] == False:
            remaining_tasks.append(task)

    return remaining_tasks
