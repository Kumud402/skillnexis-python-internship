#contact book dictionary
#add search update delete contact
contacts={}
while True:
    print("1. Add")
    print("2. Search ")
    print("3. Update")
    print("4. Delete")
    print("5. Show all contacts")
    print("6. Exit")
    choice=int(input("Enter your choice:"))

    if choice==1:
        name=input("Enter your name:")
        phone=input("Enter your phone:")
        contacts[name]=phone
        print("Contact added")

    elif choice==2:
        name=input("Enter name to search:")
        if name in contacts:
            print("Contact found",contacts[name])
        else:
            print("Contact not found")

    elif choice==3:
        name = input("Enter name to update:")
        if name in contacts:
            phone=input("Enter new phone:")
            contacts[name]=phone
            print("Contact updated")
        else:
            print("Contact not found")

    elif choice==4:
        name=input("Enter name to delete:")
        if name in contacts:
            del contacts[name]
            print("Contact deleted")
        else:
            print("Contact not found")

    elif choice==5:
        print(contacts)

    elif choice==6:
        break
