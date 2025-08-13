from pet_game_with_class import Pet

def show_menu(pets):
    """Show menu with pet names and return selection"""
    print("\nSelect a pet:")
    for i, pet in enumerate(pets, 1):
        print(f"{i}. {pet.name} ({pet.species})")
    print(f"{len(pets)+1}. Exit")

    while True:
        try:
            choice = int(input("Choose pet (number): "))
            if 1 <= choice <= len(pets):
                return pets[choice-1]
            elif choice == len(pets)+1:
                return None
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a number.")

def action_menu(pet):
    """Show action menu for selected pet"""
    while True:
        print(f"\n{pet.name}'s Actions:")
        print("1. Feed")
        print("2. Play")
        print("3. Rest")
        print("4. Status")
        print("5. Back to pets")

        choice = input("Choose action: ")
        if choice == '1':
            pet.feed()
        elif choice == '2':
            pet.play()
        elif choice == '3':
            pet.rest()
        elif choice == '4':
            pet.status()
        elif choice == '5':
            break
        else:
            print("Invalid choice. Try again.")

def main():
    print("🐾 Welcome to the Multi-Pet Game!")
    pets = []

    # Create pets
    num_pets = int(input("How many pets? "))
    for i in range(num_pets):
        print(f"\nPet #{i+1}:")
        name = input("Name: ")
        species = input("Species: ")
        pets.append(Pet(name, species))

    # Main game loop
    while True:
        selected_pet = show_menu(pets)
        if selected_pet is None:
            print("Goodbye!")
            break
        action_menu(selected_pet)

if __name__ == '__main__':
    main()