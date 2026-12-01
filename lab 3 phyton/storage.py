import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"

def load_tasks() -> list[dict]:
    # Якщо файлу ще немає (перший запуск), повертаємо порожній список
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        # Якщо файл пошкоджений або порожній — не падаємо з помилкою
        return []

def save_tasks(tasks: list[dict]) -> None:
    # ensure_ascii=False дозволяє зберігати кирилицю читабельно
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)

def add_task(tasks: list[dict], title: str, description: str, priority: str, due_date: str) -> list[dict]:
    new_id = max([t["id"] for t in tasks], default=0) + 1
    new_task = {
        "id": new_id,
        "title": title.strip(),
        "description": description.strip(),
        "priority": priority,
        "due_date": due_date,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(new_task)
    save_tasks(tasks)
    return tasks

def update_task(tasks: list[dict], task_id: int, title: str, description: str, priority: str, due_date: str, completed: bool) -> list[dict]:
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = title.strip()
            task["description"] = description.strip()
            task["priority"] = priority
            task["due_date"] = due_date
            task["completed"] = completed
            break
    save_tasks(tasks)
    return tasks

def delete_task(tasks: list[dict], task_id: int) -> list[dict]:
    updated_tasks = [t for t in tasks if t["id"] != task_id]
    save_tasks(updated_tasks)
    return updated_tasks