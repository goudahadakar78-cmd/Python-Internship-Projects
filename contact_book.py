# TASK 5: CONTACT BOOK APPLICATION

import json
from pathlib import Path

FILE_NAME = Path(__file__).with_name("contacts.json")


def load_contacts():
    if FILE_NAME.exists():
        try:
            with FILE_NAME.open("r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            print("Could not read contacts.json. Starting with an empty contact list.")
    return []


def save_contacts():
    with FILE_NAME.open("w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4)


def show_contact(index, contact):
    print(f"\nContact {index}")
    print("Name:", contact["name"])
    print("Phone:", contact["phone"])
    print("Email:", contact["email"])
    print("Address:", contact["address"])


contacts = load_contacts()

while True:
    print("\n========== CONTACT BOOK ==========")
    print("1. Add Contact")
    print("2. View Contact List")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        name = input("Enter name: ").strip()
        phone = input("Enter phone number: ").strip()
        email = input("Enter email: ").strip()
        address = input("Enter address: ").strip()

        if not name or not phone:
            print("Name and phone number are required.")
            continue

        if any(contact["phone"] == phone for contact in contacts):
            print("A contact with this phone number already exists.")
            continue

        contacts.append({
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        })
        save_contacts()
        print("Contact added successfully!")

    elif choice == "2":
        if not contacts:
            print("No contacts saved.")
        else:
            print("\n---------- CONTACT LIST ----------")
            for index, contact in enumerate(contacts, start=1):
                print(f"{index}. {contact['name']} - {contact['phone']}")

    elif choice == "3":
        search = input("Search by name or phone number: ").strip().lower()
        matches = [
            contact for contact in contacts
            if search in contact["name"].lower()
            or search in contact["phone"].lower()
        ]

        if matches:
            for index, contact in enumerate(matches, start=1):
                show_contact(index, contact)
        else:
            print("Contact not found.")

    elif choice == "4":
        phone = input("Enter the current phone number of the contact: ").strip()
        contact = next((c for c in contacts if c["phone"] == phone), None)

        if contact is None:
            print("Contact not found.")
            continue

        print("Press Enter to keep the current value.")
        name = input(f"New name [{contact['name']}]: ").strip()
        new_phone = input(f"New phone [{contact['phone']}]: ").strip()
        email = input(f"New email [{contact['email']}]: ").strip()
        address = input(f"New address [{contact['address']}]: ").strip()

        if new_phone and any(
            c["phone"] == new_phone and c is not contact for c in contacts
        ):
            print("Another contact already uses that phone number.")
            continue

        if name:
            contact["name"] = name
        if new_phone:
            contact["phone"] = new_phone
        if email:
            contact["email"] = email
        if address:
            contact["address"] = address

        save_contacts()
        print("Contact updated successfully!")

    elif choice == "5":
        phone = input("Enter the phone number of the contact to delete: ").strip()
        contact = next((c for c in contacts if c["phone"] == phone), None)

        if contact is None:
            print("Contact not found.")
        else:
            contacts.remove(contact)
            save_contacts()
            print("Contact deleted successfully!")

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice. Please select 1 to 6.")
