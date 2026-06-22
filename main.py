from router import process_command


def speak_text(text):
    print(f"FRIDAY: {text}")


def main():
    speak_text("FRIDAY-Lite Phase 1 is online.")
    speak_text("Type 'help' to see available commands.")

    while True:
        user_input = input("\nYou: ")
        response = process_command(user_input)

        if response == "EXIT":
            speak_text("Goodbye, Wagishi.")
            break

        speak_text(response)


if __name__ == "__main__":
    main()