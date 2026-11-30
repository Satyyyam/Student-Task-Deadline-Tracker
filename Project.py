from datetime import datetime, date

tasks = []

while True:
    print("\nSTUDENT TASK AND DEADLINE TRACKER")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Check Deadlines")
    print("4. Mark Task Completed")
    print("5. Delete Task")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter task name: ")
        subject = input("Enter subject: ")
        deadline = input("Enter deadline (DD-MM-YYYY): ")

        tasks.append([name, subject, deadline, "Pending"])
        print("Task added!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks added.")
        else:
            for i in range(len(tasks)):
                print("\nTask", i + 1)
                print("Name:", tasks[i][0])
                print("Subject:", tasks[i][1])
                print("Deadline:", tasks[i][2])
                print("Status:", tasks[i][3])

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks added.")
        else:
            today = date.today()

            for i in range(len(tasks)):
                if tasks[i][3] == "Completed":
                    print(tasks[i][0], "- Completed")
                else:
                    deadline = datetime.strptime(tasks[i][2], "%d-%m-%Y").date()
                    days_left = (deadline - today).days

                    if days_left < 0:
                        print(tasks[i][0], "- Overdue")
                    elif days_left == 0:
                        print(tasks[i][0], "- Due Today")
                    else:
                        print(tasks[i][0], "-", days_left, "days left")

    elif choice == "4":
        if len(tasks) == 0:
            print("No tasks added.")
        else:
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i][0])

            number = int(input("Enter task number: "))
            tasks[number - 1][3] = "Completed"
            print("Task completed!")

    elif choice == "5":
        if len(tasks) == 0:
            print("No tasks added.")
        else:
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i][0])

            number = int(input("Enter task number to delete: "))
            tasks.pop(number - 1)
            print("Task deleted!")

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
