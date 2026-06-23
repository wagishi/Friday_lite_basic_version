from pathlib import Path
from datetime import datetime


DATA_DIR = Path("data")
NOTES_FILE = DATA_DIR / "notes.txt"


def ensure_data_folder():
    DATA_DIR.mkdir(exist_ok=True)


def save_note(command):
    if command.startswith("note "):
        ensure_data_folder()

        note_text = command.replace("note ", "", 1).strip()

        if not note_text:
            return "Please write something after note."

        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(NOTES_FILE, "a", encoding="utf-8") as file:
            file.write(f"[{time_now}] {note_text}\n")

        return "Note saved."

    return None


def show_notes():
    ensure_data_folder()

    if not NOTES_FILE.exists():
        return "No notes found yet."

    with open(NOTES_FILE, "r", encoding="utf-8") as file:
        notes = file.read().strip()

    if not notes:
        return "Your notes file is empty."

    return f"Here are your notes:\n\n{notes}"


def clear_notes():
    ensure_data_folder()

    with open(NOTES_FILE, "w", encoding="utf-8") as file:
        file.write("")

    return "All notes cleared."