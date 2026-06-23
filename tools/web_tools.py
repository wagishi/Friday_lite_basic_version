import webbrowser
from urllib.parse import quote_plus


def open_website(command):
    websites = {
        "open youtube": "https://www.youtube.com",
        "open google": "https://www.google.com",
        "open github": "https://github.com",
        "open chatgpt": "https://chatgpt.com",
    }

    if command in websites:
        webbrowser.open(websites[command])
        site_name = command.replace("open ", "")
        return f"Opening {site_name}."

    return None


def search_google(command):
    if command.startswith("search google "):
        query = command.replace("search google ", "", 1).strip()

        if not query:
            return "Please write what you want to search."

        search_url = f"https://www.google.com/search?q={quote_plus(query)}"
        webbrowser.open(search_url)

        return f"Searching Google for: {query}"

    return None