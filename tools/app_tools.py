import subprocess


def open_app(command):
    try:
        apps = {
            "open notepad": "notepad.exe",
            "open calculator": "calc.exe",
            "open paint": "mspaint.exe",
        }

        if command in apps:
            subprocess.Popen(apps[command])
            app_name = command.replace("open ", "")
            return f"Opening {app_name}."

    except Exception as e:
        return f"Sorry, I could not open the app. Error: {e}"

    return None