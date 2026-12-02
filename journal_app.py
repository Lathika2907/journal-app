import json
from datetime import datetime

DATA_FILE = "journal_data.json"
MOODS = ["Happy", "Excited", "Normal", "Tired", "Sad", "Stressed"]


def clean_mood(mood):
    """Normalize mood text so 'happy', ' Happy ' and 'HAPPY' all become 'Happy'."""
    return str(mood).strip().capitalize()


def clean_habits(habits):
    """Strip whitespace from each habit and drop empty ones."""
    return [h.strip() for h in habits if h and h.strip()]


class JournalEntry:
    def __init__(self, date, text, mood, habits):
        self.date = date
        self.text = text
        self.mood = clean_mood(mood)
        self.habits = clean_habits(habits)

    def to_dict(self):
        return {
            "date": self.date,
            "text": self.text,
            "mood": self.mood,
            "habits": self.habits,
        }


class Journal:
    def __init__(self):
        self.entries = []

    def add_entry(self, entry):
        self.entries.append(entry)

    def save_to_file(self, filename):
        data = [entry.to_dict() for entry in self.entries]
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_from_file(self, filename):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
        except FileNotFoundError:
            return  # first run: no file yet
        except json.JSONDecodeError:
            print(f"Warning: {filename} is not valid JSON. Starting with an empty journal.")
            return

        for entry_dict in data:
            self.entries.append(
                JournalEntry(
                    entry_dict["date"],
                    entry_dict["text"],
                    entry_dict["mood"],
                    entry_dict["habits"],
                )
            )


def choose_mood():
    """Show a numbered mood menu and keep asking until the choice is valid."""
    print("How are you feeling today?")
    for i, mood in enumerate(MOODS, start=1):
        print(f"  {i}. {mood}")

    while True:
        choice = input(f"Choose a mood (1-{len(MOODS)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(MOODS):
            return MOODS[int(choice) - 1]
        print("Invalid choice, try again.")


def add_entry_flow(journal):
    mood = choose_mood()
    habits = clean_habits(input("Habits done today (comma-separated): ").split(","))

    text = ""
    while not text:
        text = input("Write your journal entry: ").strip()
        if not text:
            print("Entry can't be empty.")

    date = datetime.now().strftime("%Y-%m-%d")
    journal.add_entry(JournalEntry(date, text, mood, habits))

    journal.save_to_file(DATA_FILE)  # save right away so a crash can't lose it
    print("Entry saved successfully!")


def view_entries(journal):
    if len(journal.entries) == 0:
        print("No entries yet.")
        return

    for entry in journal.entries:
        print("-" * 30)
        print(f"Date: {entry.date}")
        print(f"Mood: {entry.mood}")
        print(f"Habits: {', '.join(entry.habits) if entry.habits else 'None'}")
        print(f"Entry: {entry.text}")
    print("-" * 30)


def main():
    journal = Journal()
    journal.load_from_file(DATA_FILE)

    while True:
        print("\n--- Journal Menu ---")
        print("1. Add Entry")
        print("2. View All Entries")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        try:
            if choice == "1":
                add_entry_flow(journal)
            elif choice == "2":
                view_entries(journal)
            elif choice == "3":
                journal.save_to_file(DATA_FILE)
                print("Journal saved. Goodbye!")
                break
            else:
                print("Invalid choice, try again.")
        except Exception as e:
            print(f"Something went wrong: {e}")


if __name__ == "__main__":
    main()
