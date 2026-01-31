from habit import Habit
from persistence import load_habits, save_habits
import analytics

class HabitTracker:
    def __init__(self):
        self.habits = load_habits()

    def add_habit(self, name, description, periodicity):
        self.habits.append(Habit(name, description, periodicity))
        save_habits(self.habits)

    def get_habit(self, name):
        for habit in self.habits:
            if habit.name == name:
                return habit
        return None

    def list_habits(self):
        return self.habits

    def mark_complete(self, name):
        habit = self.get_habit(name)
        if habit:
            habit.mark_complete()
            save_habits(self.habits)
            return True
        return False

    def analytics(self):
        return {
            "streaks": analytics.habit_streaks(self.habits),
            "daily": analytics.habits_by_periodicity(self.habits, "daily"),
            "weekly": analytics.habits_by_periodicity(self.habits, "weekly"),
            "missed": analytics.missed_habits(self.habits)
        }
