def task():
    task=[]
    print("---------Contact Book---------")
    print("******Main Menu********")

    while True:
        print("------------------------------------")
        print("1.Add new Contact\n 2. Update contact\n 3. View contact list \n 4. Search" \
        "Contact\n 5.Delete Contact\n 6.Exit/STop\n")
        operation=int(input("Enter your choice: "))
        if operation==1:
            add_contact= int(input("Enter how many contacts you want to add in your contact book: "))
            for i in range(1,add_contact+1):
                print(f"Add contact {i}")
                print("Enter the contact information: ")
                name=input("Enter the user name: ")
                number=input(f"Enter the {name} Contact no.: ")
                if len(number)!=10 or not number.isdigit():
                    print("Invalid contact no.(Length of contact no. should be 10)")
                    continue
                email=input(f"Enter the email address of {name}: ")
                address=input(f"Enter the address of the {name}: ")
                task.append(name)
                task.append(number)
                task.append(email)
                task.append(address)
                print("contact added successfully")
                print("------------------------------------------------")
            
        elif operation==2:
            print("1.Update name\n 2. Update contact no. \n 3. Update email \n 4. Update address\n")
            choice=int(input("\nEnter the choice which you want to update: "))
            if choice==1:
                updated_val=input("Enter the user name which you want to update: ")
                if updated_val in task:
                    up=input("Enter new contact name= ")
                    ind=task.index(updated_val)
                    task[ind]=up
                    print(f"Updated task {up}")
                else:
                    print("Contact not found")
            elif choice==3:
                updated_val=input("Enter the user email which you want to update: ")
                if updated_val in task:
                    up=input("Enter new email= ")
                    ind=task.index(updated_val)
                    task[ind]=up
                    print(f"Updated email {up}")
                else:
                    print("Contact not found")
            elif choice==2:
                updated_val=input("Enter the user contactno. which you want to update: ")
                if updated_val in task:
                    up=input("Enter new contactno.= ")
                    if len(up)!=10 or not up.isdigit():
                     print("Invalid contact number")
                    else:
                        ind=task.index(updated_val)
                    task[ind]=up
                    print(f"Updated contact no. {up}")

            elif choice==4:
                updated_val=input("Enter the user address which you want to update: ")
                if updated_val in task:
                    up=input("Enter new address= ")
                    ind=task.index(updated_val)
                    task[ind]=up
                    print(f"Updated address {up}")
                else:
                    print("Contact not found")

            else:
                print("Invalid choice")

        elif operation==3:
            print("----Contact Book-----")
            for i in range(0, len(task), 4):
                print("Name:", task[i])
                print("Phone:", task[i+1])
                print("Email:", task[i+2])
                print("Address:", task[i+3])
                print("----------------")
        elif operation==4:
            searchnumber=input("Enter the name which contact you want to search: ")
            if searchnumber in task:
                    print("Contact Found")
                    ind=task.index(searchnumber)
                    print("Name:", task[ind])
                    print("Phone:", task[ind+1])
                    print("Email:", task[ind+2])
                    print("Address:", task[ind+3])
            else:
                    print("Conact does not Found")
        elif operation==5:
            del_val=input("Enter which conact name do you want to delete: ")
            if del_val in task:
                ind=task.index(del_val)
                del task[ind:ind+4]
                print(f"Contact {del_val} has been deleted.....")
            else:
                print("Contact Not Found")
        elif operation==6:
            print("Closing the Program............")
            break
        else:
            print("Invalid output")

task()




