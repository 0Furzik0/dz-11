import sqlite3

DB_NAME = 'tamagotchi.db'




def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS pet_state (id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                pet_type TEXT NOT NULL,
                hunger INTEGER NOT NULL,
                happiness INTEGER NOT NULL)''')
    conn.commit()
    conn.close()


def save_pet(name, pet_type, hunger, happiness):
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute("DELETE FROM pet_state")
        c.execute("INSERT INTO pet_state (name, pet_type, hunger, happiness) VALUES(?,?,?,?)",
                  (name, pet_type, hunger, happiness))
        conn.commit()


def load_pet():
    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute("SELECT name, pet_type, hunger, happiness FROM pet_state LIMIT 1")
        return c.fetchone()


def delete_pet_from_db():

    with sqlite3.connect(DB_NAME) as conn:
        c = conn.cursor()
        c.execute("DELETE FROM pet_state")
        conn.commit()


# --- КЛАСИ ООП ---

class Pet:
    def __init__(self, name, hunger=50, happiness=50):
        self.name = name
        self.hunger = hunger
        self.happiness = happiness

    def feed(self):
        self.hunger = max(0, self.hunger - 25)
        print(f"You fed {self.name}. Hunger decreased!")

    def play(self):
        self.happiness = min(100, self.happiness + 25)
        print(f"You played with {self.name}. Happiness increased!")

    def pass_time(self):
        self.hunger = min(100, self.hunger + 10)
        self.happiness = max(0, self.happiness - 5)

    def is_alive(self):

        if self.hunger >= 100 or self.happiness <= 0:
            return False
        return True

    def make_sound(self):
        return ""


class Cat(Pet):
    def make_sound(self):
        return "meow"


class Dog(Pet):
    def make_sound(self):
        return "woof"


class Pig(Pet):
    def make_sound(self):
        return "Oink"


class Hamster(Pet):
    def make_sound(self):
        return "squeak"




def create_new_pet():
    print("\nChoose new pet")
    print("1. Cat")
    print("2. Dog")
    print("3. Pig")
    print("4. Hamster")

    try:
        choose = int(input("Choose (1-4): "))
    except ValueError:
        choose = 1

    name = input("Enter pet name: ").strip()
    if not name:
        name = "Unnamed"

    if choose == 1:
        pet = Cat(name)
        pet_type = "cat"
    elif choose == 2:
        pet = Dog(name)
        pet_type = "dog"
    elif choose == 3:
        pet = Pig(name)
        pet_type = "pig"
    elif choose == 4:
        pet = Hamster(name)
        pet_type = "hamster"
    else:
        print("Invalid choice, let's try again.")
        return create_new_pet()

    save_pet(pet.name, pet_type, pet.hunger, pet.happiness)
    print(f" New pet created! It is a {pet_type}, its name is {pet.name}")
    return pet



def main():
    init_db()
    pet = None

    saved_data = load_pet()

    if saved_data:
        name, pet_type, hunger, happiness = saved_data
        print(f"Found your saved pet! His name is {name}!")
        choice = input("Continue game? (Y/N): ").lower()

        if choice == 'y':
            if pet_type == "cat":
                pet = Cat(name, hunger, happiness)
            elif pet_type == "dog":
                pet = Dog(name, hunger, happiness)
            elif pet_type == "pig":
                pet = Pig(name, hunger, happiness)
            elif pet_type == "hamster":
                pet = Hamster(name, hunger, happiness)
            else:
                pet = create_new_pet()
        else:
            pet = create_new_pet()
    else:
        pet = create_new_pet()


    while True:
        print(f"\n--- Tamagotchi: {pet.name} ---")
        print(f"Stat: Hunger [{pet.hunger}/100] | Happiness [{pet.happiness}/100]")
        print(f"Sound: {pet.make_sound()}")

        if pet.hunger >= 70:
            print(f"Warning: {pet.name} is starving! Feed them quickly!")
        if pet.happiness <= 30:
            print(f"Warning: {pet.name} is very sad! Play with them!")

        print("1. Feed")
        print("2. Play")
        print("3. Save and quit")

        action = input("Choose (1-3): ")

        if action == "1":
            pet.feed()
        elif action == "2":
            pet.play()
        elif action == "3":
            current_type = type(pet).__name__.lower()
            save_pet(pet.name, current_type, pet.hunger, pet.happiness)
            print("Game saved! Goodbye!")
            break
        else:
            print("Invalid choice.")

        pet.pass_time()


        if not pet.is_alive():
            print(f"\nOh no! {pet.name} has died because of poor care. ")
            delete_pet_from_db()
            print("The save file has been deleted. Start a new game next time.")
            break


if __name__ == "__main__":
    main()