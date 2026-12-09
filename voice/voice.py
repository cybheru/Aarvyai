
import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

recognizer = sr.Recognizer()


def speak(text):
    print("AARVYA AI:", text)
    engine.say(text)
    engine.runAndWait()


def recognize_audio(audio):
    """
    Try Hindi first, then Indian English.
    """
    for language in ["hi-IN", "en-IN"]:
        try:
            command = recognizer.recognize_google(
                audio,
                language=language
            )
            return command.lower().strip()

        except sr.UnknownValueError:
            continue

    return ""


def wait_for_wake_word():
    """
    Keep listening until Hey Guru is detected.
    Returns True when wake word is detected.
    """

    wake_words = [
        "hey aarvya",
        "hey, aarvya",
        "हे अर्व्या",
        "ए अर्व्या",
        "हाय अर्व्या"
    ]

    print("\nAARVYA AI is waiting for wake word: Hey AARVYA")

    try:
        with sr.Microphone() as source:

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.7
            )

            while True:
                try:
                    audio = recognizer.listen(
                        source,
                        timeout=2,
                        phrase_time_limit=3
                    )

                    command = recognize_audio(audio)

                    if command:
                        print("Detected:", command)

                    # Match wake word in recognized phrase
                    if any(word in command for word in wake_words):
                        print("Wake word detected!")
                        return True

                except sr.WaitTimeoutError:
                    continue

                except sr.UnknownValueError:
                    continue

                except sr.RequestError:
                    print("Internet or speech recognition service unavailable.")
                    return False

    except OSError:
        print("Microphone error. Please check your microphone.")
        return False

    except Exception as error:
        print("Wake word error:", error)
        return False


def listen():
    """
    Listen for one command after wake word.
    """

    try:
        with sr.Microphone() as source:

            print("\nListening for your command...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

        print("Recognizing...")

        command = recognize_audio(audio)

        if command:
            print("You:", command)
            return command

        print("Could not understand your command.")
        return ""

    except sr.WaitTimeoutError:
        print("No command detected.")
        return ""

    except sr.RequestError:
        print("Speech recognition service unavailable.")
        return ""

    except OSError:
        print("Microphone error.")
        return ""

    except Exception as error:
        print("Voice error:", error)
        return ""
