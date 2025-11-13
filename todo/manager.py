from dataclasses import dataclass, field
from typing import List
from .storage import load_todos, save_todos

@dataclass
class TodoItem:
    title: str
    completed: bool = False

@dataclass
class TodoManager:
    storage_path: str
    todos: List[TodoItem] = field(default_factory=list)

    def load(self):
        self.todos = [TodoItem(**t) for t in load_todos(self.storage_path)]

    def save(self):
        save_todos(self.storage_path, [t.__dict__ for t in self.todos])

    def add(self, title: str):
        self.todos.append(TodoItem(title=title))
        self.save()

    def list(self):
        for idx, todo in enumerate(self.todos, start=1):
            status = "_/" if todo.completed else "X"
            print(f"{idx}. {todo.title} [{status}]")

    def complete(self, idx: int):
        try:
            self.todos[idx-1].completed = True
            self.save()
        except IndexError:
            print("Invalid index!")

    def delete(self, idx: int):
        try:
            self.todos.pop(idx-1)
            self.save()
        except IndexError:
            print("Invalid index!")
