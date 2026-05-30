from contact_book import ContactBook

book = ContactBook()

while True:

    print("\n----- SMART CONTACT BOOK -----")

    print("1. Add Contact")
    print("2. Display Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Update Contact")
    print("6. Sort Contacts A-Z")
    print("7. Sort Contacts Z-A")
    print("8. Contact Suggestions")
    print("9. Export CSV")
    print("10. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")

        book.add_contact(
            name,
            phone,
            email
        )

    elif choice == "2":

        book.display_contacts()

    elif choice == "3":

        search_entry = input("Enter name to search: ")
        book.search_contact(search_entry)

    elif choice == "4":
        delete_name = input("Enter name to delete: ")

        book.delete_contact(delete_name)

    elif choice  == "5":
        upd = input("Enter name to update: ")
        book.update_contact(upd)

    elif choice == "6":
        book.sort_contacts()

    elif choice == "7":
        book.sort_contacts(True)

    elif choice == "8":
        prefix = input("Enter Prefix: ")
        book.suggest_contacts(prefix)

    elif choice == "9":
        book.export_contact()
    
    elif choice == "10":

        print("Exiting...")
        break

    else:
        print("Invalid Choice")
