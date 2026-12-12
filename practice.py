import argparse
import json
import logging
import os
from pydantic import BaseModel, EmailStr, ValidationError
from typing import Optional

# 1. set up a logger named __name__, with a StreamHandler + Formatter

# 2. define Contact(BaseModel): name: str, phone: str, email: Optional[EmailStr] = None

# 3. CONTACTS_FILE = os.getenv("CONTACTS_FILE", "contacts.json")



logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

stream_handler = logging.StreamHandler()
stream_handler.setLevel(logging.INFO)

formatter = logging.Formatter("%(asctime)s %(filename)s %(name)s %(levelname)s %(lineno)s %(message)s")
stream_handler.setFormatter(formatter)

logger.addHandler(stream_handler)


class Contact(BaseModel):
    name: str
    phone : str
    email : Optional[EmailStr] = None

CONTACTS_FILE = os.getenv("CONTACTS_FILE", "contacts.json")


def load_contacts():
    # read CONTACTS_FILE if it exists, return a list of dicts (empty list if file doesn't exist)
    try:
        with open(CONTACTS_FILE, "r") as f:
            contacts = f.read()
        return json.loads(contacts)
    except FileNotFoundError as e:
        return []

def save_contacts(contacts):
    # write the list of dicts back to CONTACTS_FILE as JSON
    with open(CONTACTS_FILE, "w") as f:
        json.dump(contacts, f)


def add_contact(args):
    # validate args.name/phone/email via Contact(...), catch ValidationError
    # load existing contacts, append the new one (as a dict via .model_dump()), save
    # log it, print a confirmation
    try:
        new_contact = Contact(name = args.name, phone = args.phone, email = args.email)
    except ValidationError as e:
        print(f"Error : {e}")
        return
    contacts = load_contacts()
    contacts.append(new_contact.model_dump())
    save_contacts(contacts)
    logger.info("Contact saved")
    print("Contact saved")





def list_contacts(args):
    # load contacts, print each one nicely
    contacts = load_contacts()
    if contacts:
        for contact in contacts:
            print(contact)
    else:
        print("No contacts found")




def delete_contact(args):
    # load contacts, remove the one matching args.name, save, log, print confirmation
    # handle "not found" case
    contacts = load_contacts()
    new_contacts = []
    for contact in contacts:
        if contact.get("name") == args.name:
            logger.info(f"Contact {args.name} deleted")
            print(f"Contact {args.name} deleted")
            continue
        new_contacts.append(contact)
    if len(contacts) == len(new_contacts):
        print("Not found")
    save_contacts(new_contacts)

def search_contacts(args):
    # load contacts, filter by args.query matching name (case-insensitive), print matches
    contacts = load_contacts()
    queried_contacts = []
    for contact in contacts:
        if args.query.lower() in contact.get("name").lower():
            queried_contacts.append(contact)
    if len(queried_contacts) > 0:
        for contact in queried_contacts:
            print(contact)
    else:
        print("Not found")


def main():
    parser = argparse.ArgumentParser(prog="ContactBook", description="A simple contact book CLI")
    parser.add_argument("action", choices=["add", "list", "delete", "search"])
    parser.add_argument("--name")
    parser.add_argument("--phone")
    parser.add_argument("--email")
    parser.add_argument("--query")
    args = parser.parse_args()

    # 4. dispatch: if args.action == "add": add_contact(args) ... etc.

    if args.action == "add":
        add_contact(args)
    elif args.action == "list":
        list_contacts(args)
    elif args.action == "delete":
        delete_contact(args)
    elif args.action == "search":
        search_contacts(args)
    else:
        print("Invalid action")

if __name__ == "__main__":
    main()


