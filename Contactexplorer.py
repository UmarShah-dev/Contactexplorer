print("===== CONTACT BOOK =====")
# Empty dictionary for storing contacts
contacts = {}
while True:
    print("\n1. Add Contact")
    print("2. Search Contact")
    print("3. View All Contacts")
    print("4. Exit")
    choice = input("Enter your choice: ")
    # Add a new contact
    if choice == "1":
        name = input("Enter contact name: ").strip().title()
        phone = input("Enter phone number: ").strip()
        email = input("Enter email address: ").strip()
        if name == "" or phone == "" or email == "":
            print("All fields are required.")
        else:
            contacts[name] = {
                "phone": phone,
                "email": email
            }
            print("Contact added successfully.")
 # Search for a contact
    elif choice == "2":
        search_name = input(
            "Enter contact name to search: "
        ).strip().title()
        if search_name in contacts:
            print("\nContact found!")
            print("Name:", search_name)
            print("Phone:", contacts[search_name]["phone"])
            print("Email:", contacts[search_name]["email"])
        else:
            print("Contact not found.")
    # Display all contacts
    elif choice == "3":
        if len(contacts) == 0:
            print("No contacts are available.")
        else:
            print("\n===== ALL CONTACTS =====")
            for name, details in contacts.items():
                print("\nName:", name)
                print("Phone:", details["phone"])
                print("Email:", details["email"])
    # Exit the program
    elif choice == "4":
        print("Contact book closed.")
        break
    # Handle an incorrect menu choice
    else:
        print("Invalid choice. Enter 1, 2, 3, or 4.")