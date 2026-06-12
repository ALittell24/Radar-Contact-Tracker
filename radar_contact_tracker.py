import json
from datetime import datetime

contacts = []


def save_data():
    with open("radar_contacts.json", "w") as file:
        json.dump(contacts, file, indent=4)


def load_data():
    global contacts
    try:
        with open("radar_contacts.json", "r") as file:
            contacts = json.load(file)
    except FileNotFoundError:
        contacts = []


def add_contact():
    contact_id = input("Enter contact ID: ")
    bearing = float(input("Enter bearing in degrees: "))
    range_km = float(input("Enter range in kilometers: "))
    altitude_ft = int(input("Enter altitude in feet: "))
    speed_mph = int(input("Enter speed in mph: "))
    classification = input("Enter classification (Unknown / Friendly / Hostile): ")

    contact = {
        "contact_id": contact_id,
        "bearing": bearing,
        "range_km": range_km,
        "altitude_ft": altitude_ft,
        "speed_mph": speed_mph,
        "classification": classification,
        "time_detected": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    contacts.append(contact)
    save_data()
    print("Contact added successfully.")


def view_contacts():
    if len(contacts) == 0:
        print("No contacts found.")
        return

    sorted_contacts = sorted(contacts, key=lambda contact: contact["range_km"])

    for contact in sorted_contacts:
        print("\n--- Contact ---")
        print(f"Contact ID: {contact['contact_id']}")
        print(f"Bearing: {contact['bearing']} degrees")
        print(f"Range: {contact['range_km']} km")
        print(f"Altitude: {contact['altitude_ft']} ft")
        print(f"Speed: {contact['speed_mph']} mph")
        print(f"Classification: {contact['classification']}")
        print(f"Detected: {contact.get('time_detected', 'Not recorded')}")
        print(f"Threat Level: {calculate_threat_level(contact)}")


def search_contact():
    search_id = input("Enter contact ID to search: ")

    for contact in contacts:
        if contact["contact_id"] == search_id:
            print("\nContact Found:")
            print(f"Contact ID: {contact['contact_id']}")
            print(f"Bearing: {contact['bearing']} degrees")
            print(f"Range: {contact['range_km']} km")
            print(f"Altitude: {contact['altitude_ft']} ft")
            print(f"Speed: {contact['speed_mph']} mph")
            print(f"Classification: {contact['classification']}")
            print(f"Detected: {contact.get('time_detected', 'Not recorded')}")
            print(f"Threat Level: {calculate_threat_level(contact)}")
            return

    print("Contact not found.")


def update_contact():
    search_id = input("Enter contact ID to update: ")

    for contact in contacts:
        if contact["contact_id"] == search_id:
            contact["bearing"] = float(input("Enter updated bearing: "))
            contact["range_km"] = float(input("Enter updated range in kilometers: "))
            contact["altitude_ft"] = int(input("Enter updated altitude in feet: "))
            contact["speed_mph"] = int(input("Enter updated speed in mph: "))
            contact["classification"] = input("Enter updated classification: ")

            save_data()
            print("Contact updated successfully.")
            return

    print("Contact not found.")


def delete_contact():
    search_id = input("Enter contact ID to delete: ")

    for contact in contacts:
        if contact["contact_id"] == search_id:
            contacts.remove(contact)
            save_data()
            print("Contact deleted successfully.")
            return

    print("Contact not found.")

def calculate_threat_level(contact):
    classification = contact["classification"].lower()
    range_km = contact["range_km"]
    speed_mph = contact["speed_mph"]

    if classification == "hostile" and range_km <= 50:
        return "HIGH"
    elif classification == "hostile" and range_km <= 100:
        return "MEDIUM"
    elif classification == "unknown" and speed_mph >= 700:
        return "MEDIUM"
    else:
        return "LOW"

def generate_threat_report():
    if len(contacts) == 0:
        print("No contacts available for report.")
        return

    high_priority = []
    medium_priority = []
    low_priority = []

    for contact in contacts:
        threat_level = calculate_threat_level(contact)

        if threat_level == "HIGH":
            high_priority.append(contact)
        elif threat_level == "MEDIUM":
            medium_priority.append(contact)
        else:
            low_priority.append(contact)

    print("\n--- Threat Report ---")
    print(f"High Priority Contacts: {len(high_priority)}")
    print(f"Medium Priority Contacts: {len(medium_priority)}")
    print(f"Low Priority Contacts: {len(low_priority)}")

    print("\nHigh Priority Details:")
    for contact in high_priority:
        print(
            f"{contact['contact_id']} | "
            f"Range: {contact['range_km']} km | "
            f"Speed: {contact['speed_mph']} mph | "
            f"Classification: {contact['classification']}"
        )

def radar_summary():
    friendly_count = 0
    hostile_count = 0
    unknown_count = 0

    for contact in contacts:
        classification = contact["classification"].lower()

        if classification == "friendly":
            friendly_count += 1
        elif classification == "hostile":
            hostile_count += 1
        elif classification == "unknown":
            unknown_count += 1

    print("\n--- Radar Summary ---")
    print(f"Total Contacts: {len(contacts)}")
    print(f"Friendly: {friendly_count}")
    print(f"Hostile: {hostile_count}")
    print(f"Unknown: {unknown_count}")

def main_menu():
    while True:
        print("\n--- Radar Contact Tracker ---")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Generate Threat Report")
        print("7. Radar Summary")
        print("8. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            generate_threat_report()
        elif choice == "7":
            radar_summary()
        elif choice == "8":
            print("Exiting Radar Contact Tracker.")
            break
        else:
            print("Invalid option. Please choose 1-8.")


load_data()
main_menu()
