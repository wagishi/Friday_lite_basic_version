from tools.app_tools import open_app
from tools.web_tools import open_website, search_google
from tools.note_tools import save_note, show_notes, clear_notes
from tools.system_tools import get_time, get_date


ALLOWED_WEBSITES = {"youtube", "google", "github", "chatgpt"}
ALLOWED_APPS = {"calculator", "notepad", "paint"}


def execute_tool(action, target):
    target = target.strip()

    if action == "open_website":
        website = target.lower()

        if website not in ALLOWED_WEBSITES:
            return f"I can only open these websites right now: {', '.join(ALLOWED_WEBSITES)}."

        return open_website(f"open {website}")

    if action == "open_app":
        app = target.lower()

        if app == "calc":
            app = "calculator"

        if app not in ALLOWED_APPS:
            return f"I can only open these apps right now: {', '.join(ALLOWED_APPS)}."

        return open_app(f"open {app}")

    if action == "search_google":
        if not target:
            return "Please tell me what you want to search."

        return search_google(f"search google {target}")

    if action == "save_note":
        if not target:
            return "Please tell me what note you want to save."

        return save_note(f"note {target}")

    if action == "show_notes":
        return show_notes()

    if action == "clear_notes":
        return clear_notes()

    if action == "get_time":
        return get_time()

    if action == "get_date":
        return get_date()

    return None