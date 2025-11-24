import sys

def main():
    """
    Simple CLI dispatcher for our task tracker.

    Usage:
      python -m tasks.cli add "Buy milk"
      python -m tasks.cli list
    """
    # sys.argv is the list of command-line arguments.
    # Example: ["python", "-m", "tasks.cli", "add", "Buy milk"]
    args = sys.argv[1:]  # skip the "python -m tasks.cli" part

    if not args:
        print("Usage: python -m tasks.cli [add|list] [arguments...]")
        sys.exit(1)

    command = args[0]

    if command == "add":
        # TODO: later store in DB
        if len(args) < 2:
            print("Error: 'add' requires a task description.")
            sys.exit(1)
        task_description = " ".join(args[1:])
        print(f"[FAKE ADD] Would add task: {task_description}")

    elif command == "list":
        # TODO: later fetch from DB
        print("[FAKE LIST] Would list tasks here.")

    else:
        print(f"Unknown command: {command}")
        print("Use: add, list")
        sys.exit(1)


if __name__ == "__main__":
    main()

