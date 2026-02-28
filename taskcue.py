from collections import deque

def show_menu():
    print("\n📋 Task Scheduler Menu:")
    print("1. ➕ Add a Task")
    print("2. 👀 View Tasks")
    print("3. ✅ Process Next Task")
    print("4. ❌ Exit")

def main():
    tasks = deque()

    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            task = input("Enter your task: ")
            tasks.append(task)
            print(f"Task '{task}' added to the queue.")

        elif choice == '2':
            if tasks:
                print("\nCurrent Tasks in Queue:")
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task}")
            else:
                print("🚫 No tasks in the queue.")

        elif choice == '3':
            if tasks:
                processed = tasks.popleft()
                print(f"✅ Processed task: {processed}")
            else:
                print("🚫 No tasks to process.")

        elif choice == '4':
            print("👋 Exiting Task Scheduler. Goodbye!")
            break

        else:
            print("⚠️ Invalid choice. Please enter 1-4.")

if __name__ == "__main__":
    main()