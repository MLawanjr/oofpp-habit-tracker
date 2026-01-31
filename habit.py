from datetime import date, timedelta

class Habit:
    def __init__(self, name, description, periodicity):
        self.name = name
        self.description = description
        self.periodicity = periodicity  # "daily" or "weekly"
        self.completions = []
        self.streak = 0

    def mark_complete(self, completed_on=None):
        if completed_on is None:
            completed_on = date.today()

        if completed_on not in self.completions:
            self.completions.append(completed_on)
            self._update_streak()

    def _update_streak(self):
        if not self.completions:
            self.streak = 0
            return

        dates = sorted(self.completions, reverse=True)
        streak = 1

        for i in range(1, len(dates)):
            diff = dates[i - 1] - dates[i]

            if self.periodicity == "daily" and diff == timedelta(days=1):
                streak += 1
            elif self.periodicity == "weekly" and diff == timedelta(weeks=1):
                streak += 1
            else:
                break

        self.streak = streak

    def to_dict(self):
        return {
            "name": self.name,
            "description": self.description,
            "periodicity": self.periodicity,
            "completions": [d.isoformat() for d in self.completions],
            "streak": self.streak
        }

    @classmethod
    def from_dict(cls, data):
        habit = cls(
            data["name"],
            data["description"],
            data["periodicity"]
        )
        habit.completions = [date.fromisoformat(d) for d in data["completions"]]
        habit.streak = data["streak"]
        return habit
