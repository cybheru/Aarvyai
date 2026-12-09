"""Allowlisted website shortcuts and web searches."""
import webbrowser
from urllib.parse import quote_plus

WEBSITES = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "gmail": "https://mail.google.com",
    "github": "https://github.com",
    "chatgpt": "https://chatgpt.com",
    "stackoverflow": "https://stackoverflow.com",
    "wikipedia": "https://www.wikipedia.org",
    "linkedin": "https://www.linkedin.com",
    "reddit": "https://www.reddit.com",
}

ALIASES = {
    "गूगल": "google", "यूट्यूब": "youtube", "जीमेल": "gmail",
    "गिटहब": "github", "लिंक्डइन": "linkedin",
    "विकिपीडिया": "wikipedia", "चैट जीपीटी": "chatgpt",
    "stack overflow": "stackoverflow",
}


def open_website(name: str) -> str:
    name = name.lower().strip()
    name = ALIASES.get(name, name)
    url = WEBSITES.get(name)
    if not url:
        return (
            "Website not found. Try Google, YouTube, Gmail, GitHub, ChatGPT, "
            "Wikipedia, LinkedIn, Reddit, or Stack Overflow."
        )
    try:
        webbrowser.open(url)
        return f"Opening {name}."
    except Exception as error:
        return f"Unable to open {name}: {error}"


def _search(query: str, url: str, label: str) -> str:
    query = query.strip()
    if not query:
        return "Please tell me what to search."
    try:
        webbrowser.open(url + quote_plus(query))
        return f"Searching {label} for {query}."
    except Exception as error:
        return f"Unable to search {label}: {error}"


def google_search(query: str) -> str:
    return _search(query, "https://www.google.com/search?q=", "Google")


def youtube_search(query: str) -> str:
    return _search(query, "https://www.youtube.com/results?search_query=", "YouTube")


def github_search(query: str) -> str:
    return _search(query, "https://github.com/search?q=", "GitHub")


def wikipedia_search(query: str) -> str:
    return _search(query, "https://en.wikipedia.org/wiki/Special:Search?search=", "Wikipedia")
