import json

FILE_NAME = "contacts.json"

def load_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Warning: Contacts file is empty or invalid.")
        return []

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact added successfully!")

def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    for contact in contacts:
        print("\nName:", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])

def search_contact(contacts):
    name = input("Enter name to search: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print("\nContact found!")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            return

    print("Contact not found.")

def delete_contact(contacts):
    name = input("Enter name to delete: ")

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            contacts.remove(contact)
            save_contacts(contacts)
            print("Contact deleted successfully!")
            return

    print("Contact not found.")

contacts = load_contacts()

while True:
    print("\nCONTACT MANAGER")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_contact(contacts)

        elif choice == 2:
            view_contacts(contacts)

        elif choice == 3:
            search_contact(contacts)

        elif choice == 4:
            delete_contact(contacts)

        elif choice == 5:
            print("Thank you for using Contact Manager!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number.")
