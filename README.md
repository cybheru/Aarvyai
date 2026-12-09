# Aarvyai V7 — Wake-Word Voice Assistant

Aarvyai is a beginner-friendly Python voice assistant for Windows. V7 waits for the spoken wake phrase **“Hey Aarvya”**, then listens for one command. It supports common English, Hindi and Hinglish commands.

## Features

- Wake-word activation before command listening.
- Speech recognition using Google Speech Recognition, trying Hindi first and Indian English next. Internet access is required.
- Spoken replies using pyttsx3.
- Greetings, local time and date.
- Opens allowlisted apps: Calculator, Notepad, Paint, Chrome and VS Code.
- Opens common folders: Desktop, Downloads, Documents and Pictures.
- Searches filenames in Desktop, Downloads and Documents and prints up to 10 matches in the terminal. Search does not open or change files.
- Opens allowlisted websites and performs Google, YouTube, GitHub and Wikipedia searches.
- Reports CPU and RAM use; battery information is available when the computer has a battery.
- Includes tut1.html, a visual dashboard demo. Its sample readings and chat are illustrative; the page is not connected to the Python assistant or live PC data.

## Requirements

- Windows 10 or Windows 11.
- Python 3.9 or newer.
- A working microphone and speakers.
- Internet access for speech recognition and web searches.
- psutil for CPU, RAM and battery reports (installed with requirements.txt).

## Install

Open PowerShell in the Aarvyai project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PyAudio installation fails, use a supported Python version and a wheel that matches your Python version and Windows architecture. You can also run commands using the virtual environment's Python directly without activating it.

## Run

```powershell
python main.py
```

Wait for Aarvyai to say it is listening for the wake word. Say **“Hey Aarvya”**; after it responds, say one command. Press **Ctrl+C** to stop at any time. To exit by voice, activate it and say **“stop”**.

## Example voice commands

| Say after “Hey Aarvya” | Result |
|---|---|
| “Hello” or “Namaste” | Greets you |
| “Time kya hua hai?” or “Samay batao” | Speaks the current time |
| “Aaj ki date batao” or “What is today's date?” | Speaks today's date |
| “Calculator kholo” or “Open Calculator” | Opens Calculator |
| “Chrome kholo” | Opens Chrome if installed |
| “Downloads kholo” or “Open Downloads” | Opens your Downloads folder |
| “YouTube kholo” or “Open Gmail” | Opens the website |
| “Google par search karo Python” | Opens Google results |
| “YouTube par search karo music” | Opens YouTube results |
| “Search GitHub for speech recognition” | Opens GitHub results |
| “Wikipedia par search karo India” | Opens Wikipedia results |
| “Search file for budget” or “File dhundo budget” | Lists matching filenames in the terminal |
| “CPU dikhao”, “RAM dikhao”, “Battery dikhao” | Speaks system information |
| “Stop” or “Band karo” | Exits Aarvyai |

Recognition can vary with pronunciation and background noise. Try a short command or repeat it clearly if it is not understood.

## Project structure

```text
Aarvyai/
├── core/
│   ├── __init__.py
│   └── assistant.py
├── pc/
│   ├── __init__.py
│   └── pc_control.py
├── voice/
│   ├── __init__.py
│   └── voice.py
├── web/
│   ├── __init__.py
│   └── web_control.py
├── main.py
├── requirements.txt
├── tut1.html
├── VERSION
├── CHANGELOG.md
└── README.md
```

## Troubleshooting

- **Microphone error:** Check that Windows microphone access is enabled and the correct input device is selected.
- **No speech recognized:** Check internet access, speak clearly, and reduce background noise. Google recognition is online and language detection can vary.
- **PyAudio install error:** Check the Python version and 32-bit or 64-bit wheel match your installation.
- **App not found:** Install the app or add its launcher to PATH. Aarvyai does not install applications.
- **Folder not found:** Make sure the standard folder exists in your Windows user profile.
- **No battery details:** Desktop PCs and some devices do not expose battery information.

## Privacy and safety

Google Speech Recognition receives audio for recognition, including short clips while Aarvyai waits for its wake phrase. Voice recognition is not fully offline. Web search opens results in your browser. PC actions are limited to opening supported applications/folders and listing matching filenames; Aarvyai does not delete files or shut down Windows.

## Credits

Made by Bheru.
