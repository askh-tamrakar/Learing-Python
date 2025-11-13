import tempfile
from todo.manager import TodoManager

def test_add_and_complete():
    with tempfile.TemporaryDirectory() as tmp:
        path = f"{tmp}/todos.json"
        manager = TodoManager(path)
        manager.load()
        manager.add("Test task")
        assert len(manager.todos) == 1
        manager.complete(1)
        assert manager.todos[0].completed
