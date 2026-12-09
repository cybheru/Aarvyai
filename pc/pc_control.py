
import os
import subprocess
import importlib
from pathlib import Path

try:
    psutil = importlib.import_module("psutil")
except ImportError:
    psutil = None


def open_application(app_name, speak):

    applications = {
        "calculator": ["calc.exe"],
        "notepad": ["notepad.exe"],
        "paint": ["mspaint.exe"],
        "chrome": ["chrome.exe"],
        "vs code": ["code"]
    }

    try:
        if app_name not in applications:
            speak("Application not supported.")
            return

        subprocess.Popen(applications[app_name])
        speak(f"Opening {app_name}.")

    except FileNotFoundError:
        speak(f"{app_name} is not installed or not found.")

    except Exception as error:
        speak(f"Unable to open application. {error}")


def open_folder(folder_name, speak):

    folders = {
        "desktop": Path.home() / "Desktop",
        "downloads": Path.home() / "Downloads",
        "documents": Path.home() / "Documents",
        "pictures": Path.home() / "Pictures"
    }

    try:
        folder = folders.get(folder_name)

        if folder and folder.exists():
            os.startfile(str(folder))
            speak(f"Opening {folder_name}.")
        else:
            speak("Folder not found.")

    except Exception as error:
        speak(f"Unable to open folder. {error}")


def search_file(filename, speak):

    locations = [
        Path.home() / "Desktop",
        Path.home() / "Downloads",
        Path.home() / "Documents"
    ]

    matches = []

    for location in locations:

        if not location.exists():
            continue

        try:
            for item in location.rglob("*"):

                if item.is_file() and filename.lower() in item.name.lower():
                    matches.append(item)

                if len(matches) >= 10:
                    break

        except PermissionError:
            continue

        if len(matches) >= 10:
            break

    if matches:
        print("\nFiles found:")

        for item in matches:
            print(item)

        speak(f"I found {len(matches)} matching files. Check the terminal.")

    else:
        speak("No matching files found.")


def show_cpu(speak):

    if psutil is None:
        speak("System monitoring is unavailable because psutil is not installed.")
        return

    cpu = psutil.cpu_percent(interval=1)

    speak(f"CPU usage is {cpu} percent.")


def show_ram(speak):

    if psutil is None:
        speak("System monitoring is unavailable because psutil is not installed.")
        return

    ram = psutil.virtual_memory()

    used = round(ram.used / (1024 ** 3), 2)
    total = round(ram.total / (1024 ** 3), 2)

    speak(f"RAM usage is {used} GB out of {total} GB.")


def show_battery(speak):

    if psutil is None:
        speak("Battery information is unavailable because psutil is not installed.")
        return

    battery = psutil.sensors_battery()

    if battery is None:
        speak("Battery information is unavailable.")
        return

    speak(f"Battery level is {battery.percent} percent.")

    if battery.power_plugged:
        speak("Charger is connected.")
    else:
        speak("Charger is not connected.")


def show_system_info(speak):

    if psutil is None:
        speak("System monitoring is unavailable because psutil is not installed.")
        return

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()

    used = round(ram.used / (1024 ** 3), 2)
    total = round(ram.total / (1024 ** 3), 2)

    speak(
        f"CPU usage is {cpu} percent. "
        f"RAM usage is {used} GB out of {total} GB."
    )
