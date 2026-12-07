contacts = {}

while True:
    print("\n1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. List all Contacts")
    print("5. Exit")

    choice = input("Enter your Choice (1-5): ")
    if choice == '5':
        print("Good bye")
        break
    elif choice == '1':
        name = input("Enter contact Name ").strip().title()
        number = input("Enter contact Number ")
        if not name:
            print("Name cannot be empty")
        else:
            contacts[name] = number
    elif choice == '2':
        name =  input("Enter contact name for search: ").strip().title()    
        if name in contacts:
            print(f"{name}: {contacts[name]}")
        else: 
            print("Contact not found")
    elif choice == '3':
        name = input("Enter the contact name to delete: ").strip().title()
        if name in contacts:
            del contacts[name]
            print(f"Contact {name} deleted. ")
        else:
            print("Contact not found")
    elif choice == '4':
        if not contacts:
            print("No contacts found.")
        else:
            print("Contacts List:")
            for name in sorted(contacts):
                print(f"{name}: {contacts[name]}")
    else:
        print("Invalid option")
