
# TO-DO LIST APPLICATION USING PYTHON

tasks = []

while True:

    print("\n========== TO-DO LIST APPLICATION ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    # Add Task
    if choice == '1':

        task = input("Enter your task: ")

        tasks.append({
            "task": task,
            "completed": False
        })

        print("Task added successfully!")

    # View Tasks
    elif choice == '2':

        print("\n---------- YOUR TASKS ----------")

        if len(tasks) == 0:
            print("No tasks available!")

        else:
            for i, t in enumerate(tasks, start=1):

                if t["completed"]:
                    status = "Completed"
                else:
                    status = "Pending"

                print(f"{i}. {t['task']} - {status}")

    # Update Task
    elif choice == '3':

        if len(tasks) == 0:
            print("No tasks available!")

        else:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t['task']}")

            num = int(input("Enter task number to update: "))

            if 1 <= num <= len(tasks):

                new_task = input("Enter new task: ")

                tasks[num - 1]["task"] = new_task

                print("Task updated successfully!")

            else:
                print("Invalid task number!")

    # Delete Task
    elif choice == '4':

        if len(tasks) == 0:
            print("No tasks available!")

        else:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t['task']}")

            num = int(input("Enter task number to delete: "))

            if 1 <= num <= len(tasks):

                tasks.pop(num - 1)

                print("Task deleted successfully!")

            else:
                print("Invalid task number!")

    # Mark Task as Completed
    elif choice == '5':

        if len(tasks) == 0:
            print("No tasks available!")

        else:
            for i, t in enumerate(tasks, start=1):
                print(f"{i}. {t['task']}")

            num = int(input("Enter task number to complete: "))

            if 1 <= num <= len(tasks):

                tasks[num - 1]["completed"] = True

                print("Task marked as completed!")

            else:
                print("Invalid task number!")

    # Exit
    elif choice == '6':

        print("Thank you for using To-Do List Application!")
        break

    else:

        print("Invalid choice! Please try again.")
