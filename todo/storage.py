import json
from pathlib import Path

def load_todos(path: str):
    file = Path(path)
    if not file.exists():
        return []
    with open(file, "r", encoding="utf-8") as f:
        return json.load(f)

def save_todos(path: str, todos: list):
    file = Path(path)
    file.parent.mkdir(parents=True, exist_ok=True)
    with open(file, "w", encoding="utf-8") as f:
        json.dump(todos, f, indent=2)
