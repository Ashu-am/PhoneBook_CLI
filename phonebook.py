def PhoneBook():

    Contacts = {}

    while True:

        print("\n===== PHONEBOOK MENU =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. Show All Contacts")
        print("5. Exit")

        choice = input("Choose an option: ")

        # ADD CONTACT
        if choice == "1":

            Name = input("Enter Name: ").strip().title()

            # Empty name validation
            if Name == "":
                print("Name cannot be empty.")
                continue

            Number = input("Enter Phone Number: ").strip()

            # Validate phone number
            if not Number.isdigit():
                print("Phone number should contain only digits.")
                continue

            if len(Number) != 10:
                print("Phone number must be 10 digits.")
                continue

            # Handle duplicate names
            if Name in Contacts:
                Contacts[Name].append(Number)
                print(f"Added another number for {Name}.")
            else:
                Contacts[Name] = [Number]
                print("Contact added successfully.")

        # SEARCH CONTACT
        elif choice == "2":

            search_name = input("Enter Name to Search: ").strip().title()

            if search_name in Contacts:

                print(f"\nContact Found: {search_name}")

                for index, number in enumerate(Contacts[search_name], start=1):
                    print(f"{index}. {number}")

            else:
                print("Contact not found.")

        # DELETE CONTACT
        elif choice == "3":

            delete_name = input("Enter Name to Delete: ").strip().title()

            if delete_name in Contacts:

                print(f"\nNumbers for {delete_name}:")

                for index, number in enumerate(Contacts[delete_name], start=1):
                    print(f"{index}. {number}")

                delete_choice = input(
                    "Delete entire contact? (yes/no): "
                ).lower()

                if delete_choice == "yes":
                    del Contacts[delete_name]
                    print("Contact deleted successfully.")
                else:
                    print("Deletion cancelled.")

            else:
                print("Contact not found.")

        # SHOW ALL CONTACTS
        elif choice == "4":

            if not Contacts:
                print("Phonebook is empty.")

            else:
                print("\n===== ALL CONTACTS =====")

                for name, numbers in Contacts.items():

                    print(f"\n{name}")

                    for number in numbers:
                        print(f" - {number}")

        # EXIT
        elif choice == "5":

            print("Exiting PhoneBook...")
            break

        # INVALID INPUT
        else:
            print("Invalid option. Please choose between 1-5.")


PhoneBook()