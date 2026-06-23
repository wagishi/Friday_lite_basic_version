import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:1b"


SYSTEM_PROMPT = """
You are FRIDAY-Lite, a helpful local AI assistant for Wagishi.

You are currently in Phase 2.
Rules:
- Answer clearly and simply.
- Help with study, coding, electrical engineering, AI/ML, and projects.
- Do not claim you opened apps or files.
- If the user asks to perform a computer action, tell them that tool-control will come in the next phase.
- Keep answers concise unless the user asks for detail.
"""


def ask_local_ai(user_prompt):
    full_prompt = f"""
{SYSTEM_PROMPT}

User: {user_prompt}

FRIDAY:
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": full_prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        response.raise_for_status()

        data = response.json()
        return data.get("response", "I did not receive a proper response from the local model.").strip()

    except requests.exceptions.ConnectionError:
        return (
            "I cannot connect to Ollama. Please make sure Ollama is installed and running. "
            "Try running: ollama run gemma3:1b"
        )

    except requests.exceptions.Timeout:
        return "The local model took too long to respond. Try again or use a smaller model."

    except Exception as e:
        return f"Something went wrong while contacting the local AI model: {e}"