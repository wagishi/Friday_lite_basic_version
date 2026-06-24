import json
import re
import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:1b"


ALLOWED_ACTIONS = {
    "open_website",
    "search_google",
    "open_app",
    "save_note",
    "show_notes",
    "clear_notes",
    "get_time",
    "get_date",
    "chat"
}


INTENT_PROMPT = """
You are the intent router for FRIDAY-Lite.

Your job is to classify the user's command into ONE safe action.

Allowed actions:
1. open_website
2. search_google
3. open_app
4. save_note
5. show_notes
6. clear_notes
7. get_time
8. get_date
9. chat

Allowed websites:
- youtube
- google
- github
- chatgpt

Allowed apps:
- calculator
- notepad
- paint

Return ONLY valid JSON.

JSON format:
{
  "action": "one_allowed_action",
  "target": "target_text_or_empty_string"
}

Rules:
- If user wants to open YouTube, Google, GitHub, or ChatGPT, use open_website.
- If user wants to search something online/on Google, use search_google.
- If user wants to open calculator, notepad, or paint, use open_app.
- If user wants to save/remember/note something, use save_note.
- If user wants to see notes, use show_notes.
- If user wants to clear/delete all notes, use clear_notes.
- If user asks time, use get_time.
- If user asks date/day/today's date, use get_date.
- For study questions, coding questions, explanations, advice, or anything else, use chat.
- Never invent new actions.
- Never include explanation outside JSON.

Examples:

User: open calculator
{"action": "open_app", "target": "calculator"}

User: launch youtube
{"action": "open_website", "target": "youtube"}

User: search google for synchronous motor
{"action": "search_google", "target": "synchronous motor"}

User: remember that I have to revise power system
{"action": "save_note", "target": "I have to revise power system"}

User: show my notes
{"action": "show_notes", "target": ""}

User: explain transformer winding
{"action": "chat", "target": "explain transformer winding"}
"""


def extract_json(text):
    """
    Tries to extract JSON even if model returns extra text.
    """
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            pass

    return None


def validate_intent(intent, user_command):
    if not isinstance(intent, dict):
        return fallback_intent(user_command)

    action = intent.get("action", "chat")
    target = intent.get("target", "")

    if action not in ALLOWED_ACTIONS:
        return fallback_intent(user_command)

    if not isinstance(target, str):
        target = str(target)

    return {
        "action": action,
        "target": target.strip()
    }


def fallback_intent(command):
    """
    Backup rule-based classifier.
    This helps when small local models fail JSON.
    """
    original = command.strip()
    cmd = original.lower()

    if "time" in cmd:
        return {"action": "get_time", "target": ""}

    if "date" in cmd or "day today" in cmd:
        return {"action": "get_date", "target": ""}

    if "show" in cmd and "note" in cmd:
        return {"action": "show_notes", "target": ""}

    if ("clear" in cmd or "delete" in cmd) and "note" in cmd:
        return {"action": "clear_notes", "target": ""}

    if cmd.startswith("note "):
        return {"action": "save_note", "target": original[5:].strip()}

    if cmd.startswith("remember "):
        return {"action": "save_note", "target": original[9:].strip()}

    if "save note" in cmd:
        target = original.lower().replace("save note", "", 1).strip()
        return {"action": "save_note", "target": target}

    if "youtube" in cmd and any(word in cmd for word in ["open", "launch", "start"]):
        return {"action": "open_website", "target": "youtube"}

    if "google" in cmd and any(word in cmd for word in ["open", "launch", "start"]):
        return {"action": "open_website", "target": "google"}

    if "github" in cmd and any(word in cmd for word in ["open", "launch", "start"]):
        return {"action": "open_website", "target": "github"}

    if "chatgpt" in cmd and any(word in cmd for word in ["open", "launch", "start"]):
        return {"action": "open_website", "target": "chatgpt"}

    if "calculator" in cmd or "calc" in cmd:
        return {"action": "open_app", "target": "calculator"}

    if "notepad" in cmd:
        return {"action": "open_app", "target": "notepad"}

    if "paint" in cmd:
        return {"action": "open_app", "target": "paint"}

    if "search" in cmd or "google for" in cmd:
        target = original
        target = target.replace("search google for", "", 1)
        target = target.replace("search google", "", 1)
        target = target.replace("search for", "", 1)
        target = target.replace("search", "", 1)
        target = target.strip()

        if target:
            return {"action": "search_google", "target": target}

    return {"action": "chat", "target": original}


def classify_intent(user_command):
    prompt = f"""
{INTENT_PROMPT}

User: {user_command}
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        response.raise_for_status()

        data = response.json()
        model_text = data.get("response", "").strip()

        intent = extract_json(model_text)
        return validate_intent(intent, user_command)

    except Exception:
        return fallback_intent(user_command)