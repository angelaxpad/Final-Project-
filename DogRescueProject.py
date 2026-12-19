# Dog Rescue Application
# This program stores information about rescue dogs.

#List to store dog information
dogs = []


#  Function to display the menu
def menu():
    print("\nDog Rescue")
    print("----------------")
    print("1. Add a Dog")
    print("2. View Dogs")
    print("3. Find Dog")
    print("4. Quit")


# Main Function 
def main():
    choice = ""

    while choice != "4":
        menu()

        choice = input("\nSelec a choice: ")

        if choice  == "1":
            print("Add a Dog")  

        elif choice =="2":
            print("View Dogs")

        elif choice == "3":
            print("Find Dog")

        elif choice == "$":
            print("Googbye!")

        else:
            print("Invalid choice. Try again")


# Start the program
main()
