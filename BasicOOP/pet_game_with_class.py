# In this file, we will implement the pet game using classes (object oriented programming)


# Define the Pet class.
# Inside the class, create a constructor method and the play, rest, and status methods.
# Each method should do have the same functionality as in pet_game_without_class

class Pet:
  def __init__(self, name, species):
      self.name = name
      self.species = species
      self.hunger = 5
      self.energy = 5
      self.happiness = 5

  def feed(self):
      if self.hunger > 0:
          self.hunger -= 1
          print(f"{self.name} was fed. Hunger: {self.hunger}")
      else:
          print(f"{self.name} is full!")

  def play(self):
      if self.energy > 0:
          self.happiness += 1
          self.energy -= 1
          self.hunger += 1
          print(f"{self.name} played! Stats - Happiness: {self.happiness}, Energy: {self.energy}, Hunger: {self.hunger}")
      else:
          print(f"{self.name} is too tired!")

  def rest(self):
      if self.energy < 10:
          self.energy += 2
          print(f"{self.name} rested. Energy: {self.energy}")
      else:
          print(f"{self.name} is energized!")

  def status(self):
      print(f"\n--- {self.name}'s Status ---")
      print(f"Species: {self.species}")
      print(f"Hunger: {self.hunger}")
      print(f"Energy: {self.energy}")
      print(f"Happiness: {self.happiness}")
      print("-------------------------")


# Define a main function to test your class

def main():
      print("🐾 Welcome to the Pet Game!")
      pet = Pet(input("Name your pet: "), input("Species: "))

      while True:
          choice = input("\n1.Feed 2.Play 3.Rest 4.Status 5.Exit\nChoose: ")
          if choice == '1': pet.feed()
          elif choice == '2': pet.play()
          elif choice == '3': pet.rest()
          elif choice == '4': pet.status()
          elif choice == '5':
              print(f"Goodbye! {pet.name} will miss you!")
              break


# Call your main function using __name__ == '__main__' approach
if __name__ == '__main__':
  main()