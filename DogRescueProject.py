
# Dog Rescue Application
# This program manages information about rescue dogs.

# List to store dog information
dogs = []


# Function to load dogs from a file
def load_dogs():
    try:
        file = open("dogs.txt", "r")

        for line in file:
            data = line.strip().split(",")

            if len(data) == 4:
                dog = {
                    "name": data[0],
                    "breed": data[1],
                    "age": data[2],
                    "weight": data[3]
                }

                dogs.append(dog)

        file.close()

    except FileNotFoundError:
        print("Starting a new dog list.")


# Function to save dogs to a file
def save_dogs():
    file = open("dogs.txt", "w")

    for dog in dogs:
        file.write(
            dog["name"] + "," +
            dog["breed"] + "," +
            dog["age"] + "," +
            dog["weight"] + "\n"
        )

    file.close()


# Function to add a dog
def add_dog():
    print("\nAdd a Dog")

    name = input("Enter dog name: ")
    breed = input("Enter dog breed: ")
    age = input("Enter dog age: ")
    weight = input("Enter dog weight: ")

    dog = {
        "name": name,
        "breed": breed,
        "age": age,
        "weight": weight
    }

    dogs.append(dog)
    save_dogs()

    print("Dog added successfully!")


# Function to view all dogs in a table
def view_dogs():
    print("\nDog List")
    print("-" * 65)
    print(f"{'Name':<15}{'Breed':<22}{'Age':<10}{'Weight':<10}")
    print("-" * 65)

    if len(dogs) == 0:
        print("No dogs registered.")
    else:
        for dog in dogs:
            print(
                f"{dog['name']:<15}"
                f"{dog['breed']:<22}"
                f"{dog['age']:<10}"
                f"{dog['weight']:<10}"
            )

    print("-" * 65)


# Function to find a dog
def find_dog():
    search_name = input("\nEnter the dog name to find: ")

    found = False

    for dog in dogs:
        if dog["name"].lower() == search_name.lower():
            print("\nDog Found!")
            print("Name:", dog["name"])
            print("Breed:", dog["breed"])
            print("Age:", dog["age"])
            print("Weight:", dog["weight"])

            found = True

    if found == False:
        print("Dog not found.")


# Function to display the menu
def menu():
    print("\nDog Rescue Application")
    print("----------------------")
    print("1. Add a Dog")
    print("2. View Dogs")
    print("3. Find Dog")
    print("4. Quit")


# Main function
def main():
    load_dogs()

    choice = ""

    while choice != "4":
        menu()

        choice = input("\nSelect a choice: ")

        if choice == "1":
            add_dog()

        elif choice == "2":
            view_dogs()

        elif choice == "3":
            find_dog()

        elif choice == "4":
            save_dogs()
            print("Thank you for using Dog Rescue!")

        else:
            print("Invalid choice. Try again.")


# Start the application
main()
