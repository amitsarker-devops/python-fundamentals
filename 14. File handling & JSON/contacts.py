import json
from pathlib import Path

CONTACTS_FILE = Path("contacts.json")


def load_contacts() -> dict[str, str]:
    """Load contacts from a JSON file as a name-to-phone dictionary."""
    try:
        with CONTACTS_FILE.open("r", encoding="utf-8") as file:
            contacts = json.load(file)
    except FileNotFoundError:
        print("Contacts file not found. Returning an empty dictionary.")
        return {}
    except json.JSONDecodeError:
        print("Error decoding JSON. Returning an empty dictionary.")
        return {}

    if not isinstance(contacts, dict):
        print("Contacts JSON is not an object. Returning an empty dictionary.")
        return {}

    return contacts


def save_contacts(contacts: dict[str, str]) -> None:
    """Save contacts to a JSON file."""
    with CONTACTS_FILE.open("w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4)


contacts = load_contacts()
contacts["John"] = "9876543210"
contacts["Alice"] = "1234567890"
contacts["Bob"] = "5555555555"
contacts["Charlie"] = "1112223333"

save_contacts(contacts)