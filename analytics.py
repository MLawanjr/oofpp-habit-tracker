from datetime import date

def habits_by_periodicity(habits, periodicity):
    return list(filter(lambda h: h.periodicity == periodicity, habits))

def habit_streaks(habits):
    return {h.name: h.streak for h in habits}

def missed_habits(habits):
    today = date.today()
    missed = []

    for habit in habits:
        if not habit.completions:
            missed.append(habit)
            continue

        last_done = max(habit.completions)
        days_since = (today - last_done).days

        if habit.periodicity == "daily" and days_since > 1:
            missed.append(habit)
        elif habit.periodicity == "weekly" and days_since > 7:
            missed.append(habit)

    return missed
