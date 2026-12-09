"""Aarvyai voice command routing for V7 (English, Hindi and Hinglish)."""
import datetime
import re

from web.web_control import open_website, google_search, youtube_search, github_search, wikipedia_search
from pc.pc_control import (
    open_application, open_folder, search_file,
    show_cpu, show_ram, show_battery, show_system_info,
)


def clean_command(command: str) -> str:
    """Normalize case, punctuation and repeated spaces."""
    command = command.lower().strip()
    command = re.sub(r"[^\w\s]", " ", command, flags=re.UNICODE)
    return re.sub(r"\s+", " ", command).strip()


def handle_command(command: str, speak) -> bool:
    """Handle a command and return False only when Aarvyai should exit."""
    command = clean_command(command)
    if not command:
        return True

    exit_commands = {
        "exit", "quit", "stop", "goodbye", "stop aarvyai", "aarvyai band karo",
        "band karo", "band ho jao", "रुक जाओ", "बंद करो", "बंद हो जाओ",
        "आरव्या बंद करो", "आरव्या बंद हो जाओ",
    }
    if command in exit_commands:
        speak("Goodbye! Aarvyai is closing.")
        return False

    greetings = {
        "hello", "hi", "hey", "hello aarvyai", "namaste", "namaskar",
        "नमस्ते", "नमस्कार", "हेलो", "हाय आरव्या",
    }
    if command in greetings:
        speak("Hello! Namaste. Main Aarvyai hoon. How can I help?")
        return True

    time_commands = {
        "time", "tell me the time", "what is the time", "what time is it",
        "time batao", "time kya hua hai", "abhi time kya hua hai",
        "samay batao", "samay kya hua hai", "abhi kitne baje hain",
        "अभी कितना समय हुआ है", "समय बताओ", "टाइम बताओ", "अभी कितने बजे हैं",
    }
    if command in time_commands or "time batao" in command or "kitne baje" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {now}.")
        return True

    date_commands = {
        "date", "today date", "what is today's date", "what is today s date",\n        "what is todays date", "what is the date today",
        "date batao", "aaj ki date batao", "aaj date batao",
        "aaj ki tareekh batao", "tareekh batao", "tarikh batao",
        "आज की तारीख बताओ", "तारीख बताओ", "आज कौन सी तारीख है",
    }
    if command in date_commands or "date batao" in command or "tareekh batao" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {today}.")
        return True

    if any(phrase in command for phrase in (
        "system information", "system info", "system ki jankari",
        "सिस्टम जानकारी", "सिस्टम की जानकारी",
    )):
        show_system_info(speak)
        return True
    if any(word in command for word in ("cpu", "processor", "सीपीयू")):
        show_cpu(speak)
        return True
    if any(word in command for word in ("ram", "memory", "रैम")):
        show_ram(speak)
        return True
    if any(word in command for word in ("battery", "बैटरी")):
        show_battery(speak)
        return True

    file_prefixes = (
        "search files for ", "search file for ", "search for file ",
        "find file ", "file search ", "file dhundo ", "file khojo ",
        "फाइल ढूंढो ", "फ़ाइल ढूंढो ", "फाइल खोजो ", "फ़ाइल खोजो ",
    )
    for prefix in file_prefixes:
        if command.startswith(prefix):
            query = command[len(prefix):].strip()
            if query:
                search_file(query, speak)
            else:
                speak("Please tell me the file name.")
            return True

    search_patterns = (
        ("search google for ", google_search),
        ("google par search karo ", google_search),
        ("google pe search karo ", google_search),
        ("google par search ", google_search),
        ("गूगल पर सर्च करो ", google_search),
        ("गूगल पर खोजो ", google_search),
        ("search youtube for ", youtube_search),
        ("youtube par search karo ", youtube_search),
        ("youtube pe search karo ", youtube_search),
        ("youtube par search ", youtube_search),
        ("यूट्यूब पर सर्च करो ", youtube_search),
        ("यूट्यूब पर खोजो ", youtube_search),
        ("search github for ", github_search),
        ("github par search karo ", github_search),
        ("github pe search karo ", github_search),
        ("गिटहब पर सर्च करो ", github_search),
        ("search wikipedia for ", wikipedia_search),
        ("wikipedia par search karo ", wikipedia_search),
        ("विकिपीडिया पर खोजो ", wikipedia_search),
    )
    for prefix, search_function in search_patterns:
        if command.startswith(prefix):
            query = command[len(prefix):].strip()
            speak(search_function(query) if query else "Please tell me what to search.")
            return True

    if command.startswith("search for "):
        query = command[len("search for "):].strip()
        speak(google_search(query) if query else "Please tell me what to search.")
        return True

    app_commands = {
        "calculator": (
            "open calculator", "calculator open karo", "calculator kholo",
            "calculator khol do", "calculator chalao", "खोलो कैलकुलेटर",
            "कैलकुलेटर खोलो", "कैलकुलेटर खोल दो", "ओपन कैलकुलेटर",
        ),
        "notepad": (
            "open notepad", "notepad open karo", "notepad kholo",
            "notepad khol do", "खोलो नोटपैड", "नोटपैड खोलो", "ओपन नोटपैड",
        ),
        "paint": (
            "open paint", "paint open karo", "paint kholo",
            "paint khol do", "पेंट खोलो", "ओपन पेंट",
        ),
        "chrome": (
            "open chrome", "chrome open karo", "chrome kholo",
            "chrome khol do", "क्रोम खोलो", "ओपन क्रोम",
        ),
        "vs code": (
            "open vs code", "open vscode", "open visual studio code",
            "vs code open karo", "vs code kholo", "vscode kholo",
            "वीएस कोड खोलो", "ओपन वीएस कोड",
        ),
    }
    for app, phrases in app_commands.items():
        if command in phrases:
            open_application(app, speak)
            return True

    folder_commands = {
        "desktop": ("open desktop", "desktop kholo", "खोलो डेस्कटॉप", "डेस्कटॉप खोलो"),
        "downloads": (
            "open downloads", "downloads kholo", "downloads khol do",
            "खोलो डाउनलोड", "डाउनलोड खोलो", "डाउनलोड्स खोलो",
        ),
        "documents": (
            "open documents", "documents kholo", "documents khol do",
            "खोलो डॉक्यूमेंट", "डॉक्यूमेंट खोलो", "डॉक्यूमेंट्स खोलो",
        ),
        "pictures": (
            "open pictures", "pictures kholo", "खोलो पिक्चर्स",
            "फोटो फोल्डर खोलो", "पिक्चर्स खोलो",
        ),
    }
    for folder, phrases in folder_commands.items():
        if command in phrases:
            open_folder(folder, speak)
            return True

    website_aliases = {
        "google": "google", "गूगल": "google",
        "youtube": "youtube", "यूट्यूब": "youtube",
        "gmail": "gmail", "जीमेल": "gmail",
        "github": "github", "गिटहब": "github",
        "linkedin": "linkedin", "लिंक्डइन": "linkedin",
        "wikipedia": "wikipedia", "विकिपीडिया": "wikipedia",
        "chatgpt": "chatgpt", "chat gpt": "chatgpt", "चैट जीपीटी": "chatgpt",
        "reddit": "reddit", "stackoverflow": "stackoverflow",
        "stack overflow": "stackoverflow",
    }
    website_phrases = {
        "google": ("open google", "google kholo", "google khol do", "google open karo", "गूगल खोलो", "गूगल खोल दो", "खोलो गूगल", "ओपन गूगल"),
        "youtube": ("open youtube", "youtube kholo", "youtube khol do", "youtube open karo", "यूट्यूब खोलो", "यूट्यूब खोल दो", "खोलो यूट्यूब", "ओपन यूट्यूब"),
        "gmail": ("open gmail", "gmail kholo", "gmail khol do", "जीमेल खोलो", "खोलो जीमेल", "ओपन जीमेल"),
        "github": ("open github", "github kholo", "github khol do", "गिटहब खोलो", "खोलो गिटहब", "ओपन गिटहब"),
        "chatgpt": ("open chatgpt", "chatgpt kholo", "chat gpt kholo", "चैट जीपीटी खोलो"),
        "linkedin": ("open linkedin", "linkedin kholo", "लिंक्डइन खोलो"),
        "wikipedia": ("open wikipedia", "wikipedia kholo", "विकिपीडिया खोलो"),
        "reddit": ("open reddit", "reddit kholo"),
        "stackoverflow": ("open stackoverflow", "open stack overflow", "stackoverflow kholo"),
    }
    for site, phrases in website_phrases.items():
        if command in phrases:
            speak(open_website(site))
            return True

    for prefix in ("open ", "open karo ", "kholo ", "khol do ", "ओपन ", "खोलो ", "खोल दो "):
        if command.startswith(prefix):
            target = command[len(prefix):].strip()
            target = website_aliases.get(target, target)
            speak(open_website(target))
            return True

    speak("Sorry, I did not understand. Please try saying the command again.")
    return True
