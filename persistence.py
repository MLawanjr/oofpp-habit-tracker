import json
from habit import Habit

FILE_NAME = "habits.json"

def save_habits(habits):
    with open(FILE_NAME, "w") as f:
        json.dump([h.to_dict() for h in habits], f, indent=4)

def load_habits():
    try:
        with open(FILE_NAME, "r") as f:
            data = json.load(f)
            return [Habit.from_dict(h) for h in data]
    except FileNotFoundError:
        return []
