import json
from pathlib import Path

# Path to the journal file — works on both Windows and Linux
JOURNAL_FILE = Path(__file__).parent.parent / "data" / "journal.json"


def load_journal() -> list:
    """Loads all journal entries from the JSON file. Returns an empty list if the file is empty."""
    if not JOURNAL_FILE.exists():
        return []
    with open(JOURNAL_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_journal_entry(entry: dict) -> None:
    """Appends a new trade entry to the journal file."""
    journal = load_journal()
    journal.append(entry)
    JOURNAL_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(JOURNAL_FILE, "w", encoding="utf-8") as f:
        json.dump(journal, f, indent=2, ensure_ascii=False)
