import argparse
import json
import logging
import os
from pydantic import BaseModel, EmailStr, ValidationError
from typing import Optional

# Logger named after this module ("__main__" when run directly) — real production
# pattern instead of print(), so actions are recorded with level/time, not just shown.
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Console handler: only INFO and above actually get printed (DEBUG stays hidden).
stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.INFO)

formatter = logging.Formatter(
    "%(asctime)s %(filename)s %(name)s %(levelname)s %(lineno)s %(message)s"
)
stream_handler.setFormatter(formatter)
logger.addHandler(stream_handler)  # without this, the logger has no real handler at all


# Pydantic model — validates every contact BEFORE it's ever saved to disk.
# EmailStr rejects a malformed email automatically; email itself is optional (defaults to None).
class Contact(BaseModel):
    name: str
    phone: str
    email: Optional[EmailStr] = None


# Storage file path — configurable via an environment variable, falls back to a
# sensible default. Lets this same code point at a different file without editing it.
CONTACTS_FILE = os.getenv("CONTACTS_FILE", "contacts.json")


def load_contacts():
    """Read CONTACTS_FILE and return a list of contact dicts. Empty list on first run."""
    try:
        with open(CONTACTS_FILE, "r") as f:
            contacts = f.read()
        return json.loads(contacts)  # text -> real Python list of dicts
    except FileNotFoundError:
        return []  # no file yet = no contacts yet, not an error


def save_contacts(contacts):
    """Overwrite CONTACTS_FILE with the full, current list of contact dicts."""
    with open(CONTACTS_FILE, "w") as f:
        json.dump(contacts, f, indent=2)  # indent=2 -> human-readable file, not one long line


def add_contact(args):
    # Validate first — if this raises, nothing gets saved.
    try:
        new_contact = Contact(name=args.name, phone=args.phone, email=args.email)
    except ValidationError as e:
        print(f"Error: {e}")
        return
    contacts = load_contacts()
    contacts.append(new_contact.model_dump())  # Pydantic object -> plain dict, for JSON
    save_contacts(contacts)
    logger.info("Contact saved")  # goes to the log
    print("Contact saved")  # goes to the user


def list_contacts(args):
    contacts = load_contacts()
    if contacts:
        for contact in contacts:
            print(contact)
    else:
        print("No contacts found")


def delete_contact(args):
    contacts = load_contacts()
    new_contacts = []
    for contact in contacts:
        if contact.get("name") == args.name:
            # matched — skip appending it, i.e. drop it from the new list
            logger.info(f"Contact {args.name} deleted")
            print(f"Contact {args.name} deleted")
            continue
        new_contacts.append(contact)
    # if nothing was dropped, the two lists are still the same length -> no match found
    if len(contacts) == len(new_contacts):
        print("Not found")
    save_contacts(new_contacts)


def search_contacts(args):
    contacts = load_contacts()
    queried_contacts = []
    for contact in contacts:
        # substring match, case-insensitive — "mir" should match "Miraan"
        if args.query.lower() in contact.get("name").lower():
            queried_contacts.append(contact)
    if queried_contacts:
        for contact in queried_contacts:
            print(contact)
    else:
        print("Not found")


def main():
    parser = argparse.ArgumentParser(
        prog="ContactBook", description="A simple contact book CLI"
    )
    parser.add_argument(
        "action", choices=["add", "list", "delete", "search"]
    )  # required, positional
    parser.add_argument("--name")  # used by add / delete
    parser.add_argument("--phone")  # used by add
    parser.add_argument("--email")  # used by add
    parser.add_argument("--query")  # used by search
    args = parser.parse_args()

    if args.action == "add":
        add_contact(args)
    elif args.action == "list":
        list_contacts(args)
    elif args.action == "delete":
        delete_contact(args)
    elif args.action == "search":
        search_contacts(args)


if __name__ == "__main__":
    main()
