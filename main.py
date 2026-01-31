from tracker import HabitTracker

def show_menu():
    print("\nHabit Tracker")
    print("1. Add habit")
    print("2. Complete habit")
    print("3. List habits")
    print("4. View analytics")
    print("5. Exit")

def main():
    tracker = HabitTracker()

    while True:
        show_menu()
        choice = input("Select option: ").strip()

        if choice == "1":
            name = input("Name: ")
            desc = input("Description: ")
            period = input("Periodicity (daily/weekly): ")
            tracker.add_habit(name, desc, period)

        elif choice == "2":
            name = input("Habit name: ")
            if tracker.mark_complete(name):
                print("Habit marked as completed.")
            else:
                print("Habit not found.")

        elif choice == "3":
            for h in tracker.list_habits():
                print(f"{h.name} ({h.periodicity}) - streak: {h.streak}")

        elif choice == "4":
            data = tracker.analytics()
            print("Streaks:", data["streaks"])
            print("Missed habits:", [h.name for h in data["missed"]])

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
