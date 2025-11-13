import argparse
from .manager import TodoManager

STORAGE_FILE = "data/todos.json"

def main():
    parser = argparse.ArgumentParser(description="Simple todo CLI")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("list")
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("title")

    complete_parser = subparsers.add_parser("complete")
    complete_parser.add_argument("index", type=int)

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("index", type=int)

    args = parser.parse_args()
    manager = TodoManager(STORAGE_FILE)
    manager.load()

    if args.command == "list":
        manager.list()
    elif args.command == "add":
        manager.add(args.title)
    elif args.command == "complete":
        manager.complete(args.index)
    elif args.command == "delete":
        manager.delete(args.index)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
