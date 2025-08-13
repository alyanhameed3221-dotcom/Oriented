# This file shows pet game implemented without classes using just global
# variables and functions.

print("🐾 Welcome to the Pet Game!")

name = input("Name your pet: ")
species = input("Species: ")

hunger = 5
energy = 5
happiness = 5

def feed():
    
    # 'global' tells Python that we are updating a global variable
    # Without this line, we will be creating a variable in local scope
    # instead of updating global one.
    
    global hunger

    if hunger > 0:
        hunger -= 1
        print(f"{name} was fed. Hunger is now {hunger}.")
    else:
        print(f"{name} is already full!")

def play():
    global happiness, energy, hunger
    if energy > 0:
        happiness += 1
        energy -= 1
        hunger += 1
        print(f"{name} played! Happiness: {happiness}, Energy: {energy}, Hunger: {hunger}")
    else:
        print(f"{name} is too tired to play.")

def rest():
    global energy
    if energy < 10:
        energy += 2
        print(f"{name} rested. Energy is now {energy}.")
    else:
        print(f"{name} is already full of energy!")

def status():
    print(f"\n--- {name}'s Status ---")
    print(f"Species: {species}")
    print(f"Hunger: {hunger}")
    print(f"Energy: {energy}")
    print(f"Happiness: {happiness}")
    print("-------------------------\n")

while True:
    print("\nWhat would you like to do?")
    print("1. Feed")
    print("2. Play")
    print("3. Rest")
    print("4. Show Status")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == '1':
        feed()
    elif choice == '2':
        play()
    elif choice == '3':
        rest()
    elif choice == '4':
        status()
    elif choice == '5':
        print(f"Goodbye! {name} will miss you!")
        break
    else:
        print("Invalid choice. Try again.")