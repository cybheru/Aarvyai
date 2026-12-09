
from voice.voice import (
    speak,
    listen,
    wait_for_wake_word,
    engine
)

from core.assistant import handle_command


def main():

    print("=" * 45)
    print("       AARVYA AI - VERSION 7")
    print("       WAKE WORD ASSISTANT")
    print("=" * 45)

    speak("Hello! AARVYA AI version 7 is ready.")
    speak("Say Hey AARVYA to activate me.")

    try:
        while True:

            # Wait for Hey AARVYA
            activated = wait_for_wake_word()

            if not activated:
                print("Wake word listening stopped.")
                break

            # Wake word detected
            speak("Yes, how can I help?")

            # Listen for user's command
            command = listen()

            if not command:
                speak("I could not hear your command.")
                continue

            # Handle command using V6 command system
            keep_running = handle_command(command, speak)

            if not keep_running:
                break

    except KeyboardInterrupt:
        print("\nAARVYA AI stopped by keyboard.")

    finally:
        try:
            engine.stop()
        except Exception:
            pass

        print("AARVYA AI closed.")


if __name__ == "__main__":
    main()
