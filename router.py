from core.brain import ask_local_ai
from core.intent import classify_intent
from tools.app_tools import open_app
from tools.web_tools import open_website, search_google
from tools.note_tools import save_note, show_notes, clear_notes
from tools.system_tools import get_time, get_date
from tools.tool_executor import execute_tool


def process_command(command):
    original_command = command.strip()
    normalized_command = original_command.lower()

    if normalized_command == "":
        return "Please type a command."

    if normalized_command == "exit":
        return "EXIT"

    if normalized_command == "help":
        return """
Available commands:

Direct commands:
open youtube
open google
open github
open chatgpt
search google your_query_here
open notepad
open calculator
open paint
time
date
note your_note_here
show notes
clear notes

Natural commands:
please open calculator
launch youtube
search for root locus tutorial
remember that I have to revise Machines-II
show my saved notes
what is the time
what is today's date

AI questions:
explain transformer winding
make 5 viva questions on synchronous motor
write a short project description for friday-lite

exit
"""

    # Old exact commands still work fast
    if normalized_command == "time":
        return get_time()

    if normalized_command == "date":
        return get_date()

    website_response = open_website(normalized_command)
    if website_response:
        return website_response

    search_response = search_google(normalized_command)
    if search_response:
        return search_response

    app_response = open_app(normalized_command)
    if app_response:
        return app_response

    note_response = save_note(original_command)
    if note_response:
        return note_response

    if normalized_command == "show notes":
        return show_notes()

    if normalized_command == "clear notes":
        return clear_notes()

    # New Phase 3: AI intent classification
    intent = classify_intent(original_command)

    action = intent.get("action", "chat")
    target = intent.get("target", original_command)

    if action == "chat":
        return ask_local_ai(original_command)

    tool_response = execute_tool(action, target)

    if tool_response:
        return tool_response

    return ask_local_ai(original_command)