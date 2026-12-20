
import json
import os
import re

FILE_NAME = "contacts.json"


# Load contacts from JSON file
def load_contacts():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Warning: Could not read contacts file.")
            return []
    return []


# Save contacts to JSON file
def save_contacts(contacts):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(contacts, file, indent=4)
        return True
    except OSError:
        print("Error: Unable to save contacts.")
        return False


# Validate email
def valid_email(email):
    return re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) is not None


# Add a new contact
def add_contact(contacts):
    print("\n===== ADD CONTACT =====")

    name = input("Enter name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    phone = input("Enter phone number: ").strip()
    if not phone.isdigit() or len(phone) != 10:
        print("Please enter a valid 10-digit phone number.")
        return

    if any(contact["phone"] == phone for contact in contacts):
        print("This phone number already exists.")
        return

    email = input("Enter email: ").strip()
    if not valid_email(email):
        print("Please enter a valid email address.")
        return

    address = input("Enter address: ").strip()
    if not address:
        print("Address cannot be empty.")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)

    if save_contacts(contacts):
        print("Contact added successfully!")


# View all contacts
def view_contacts(contacts):
    print("\n===== CONTACT LIST =====")

    if not contacts:
        print("No contacts available.")
        return

    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        print("Name:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])
        print("Address:", contact["address"])


# Search contacts
def search_contact(contacts):
    print("\n===== SEARCH CONTACT =====")

    search = input("Enter name or phone number: ").strip().lower()

    results = [
        contact for contact in contacts
        if search in contact["name"].lower()
        or search in contact["phone"]
    ]

    if results:
        for contact in results:
            print("\nName:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("Address:", contact["address"])
    else:
        print("Contact not found.")


# Update contact
def update_contact(contacts):
    print("\n===== UPDATE CONTACT =====")

    phone = input("Enter phone number of contact to update: ").strip()

    for contact in contacts:
        if contact["phone"] == phone:

            new_name = input("Enter new name: ").strip()
            new_phone = input("Enter new phone number: ").strip()
            new_email = input("Enter new email: ").strip()
            new_address = input("Enter new address: ").strip()

            if not new_name or not new_address:
                print("Name and address cannot be empty.")
                return

            if not new_phone.isdigit() or len(new_phone) != 10:
                print("Invalid phone number.")
                return

            if any(
                item["phone"] == new_phone and item != contact
                for item in contacts
            ):
                print("This phone number already belongs to another contact.")
                return

            if not valid_email(new_email):
                print("Invalid email address.")
                return

            contact["name"] = new_name
            contact["phone"] = new_phone
            contact["email"] = new_email
            contact["address"] = new_address

            if save_contacts(contacts):
                print("Contact updated successfully!")
            return

    print("Contact not found.")


# Delete contact
def delete_contact(contacts):
    print("\n===== DELETE CONTACT =====")

    phone = input("Enter phone number to delete: ").strip()

    for contact in contacts:
        if contact["phone"] == phone:
            contacts.remove(contact)

            if save_contacts(contacts):
                print("Contact deleted successfully!")
            return

    print("Contact not found.")


# Main application
def main():
    contacts = load_contacts()

    while True:
        print("\n========== CONTACT BOOK ==========")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            update_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice! Please select 1-6.")


if __name__ == "__main__":
    main()
