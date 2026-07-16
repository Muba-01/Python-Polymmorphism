import random
from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, fuel, speed, handling, acceleration):
        self.fuel = fuel
        self.speed = speed
        self.handling = handling
        self.acceleration = acceleration

    @abstractmethod
    def move(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    @abstractmethod
    def use_feature(self):
        pass

    def display_stats(self):
        print(f"\n=== {self.__class__.__name__.upper()} STATS ===")
        print(f"Fuel level:   {self.fuel}%")
        print(f"Speed:        {self.speed}/10")
        print(f"Handling:     {self.handling}/10")
        print(f"Acceleration: {self.acceleration}/10")

    def upgrade_stats(self, stat_name):
        stat_name = stat_name.lower().strip()
        if stat_name == "speed":
            if self.speed < 10:
                self.speed += 1
                print(f"Success! Top Speed boosted to {self.speed}/10.")
            else:
                print("Top Speed is already at maximum (10/10)!")
        elif stat_name == "handling":
            if self.handling < 10:
                self.handling += 1
                print(f"Success! Handling boosted to {self.handling}/10.")
            else:
                print("Handling is already at maximum (10/10)!")
        elif stat_name == "acceleration":
            if self.acceleration < 10:
                self.acceleration += 1
                print(f"Success! Acceleration boosted to {self.acceleration}/10.")
            else:
                print("Acceleration is already at maximum (10/10)!")
        else:
            print("Invalid stat name choice!")

    def race_score(self):
        # Weighted score: speed (40%), handling (30%), acceleration (30%)
        # Plus a random luck factor (1 to 10)
        # Stats are on 1-10 scale, so multiplying by 4, 3, 3 yields a base score out of 100
        base = (self.speed * 4) + (self.handling * 3) + (self.acceleration * 3)
        luck = random.randint(1, 10)
        return base + luck


class Car(Vehicle):
    def __init__(self):
        super().__init__(fuel=80, speed=6, handling=7, acceleration=6)
        self.turbo_active = False

    def move(self):
        if self.turbo_active:
            print("Car drives on the road at 200 km/h! TURBO BOOST active!")
            self.turbo_active = False
        else:
            print("Car drives on the road at 120 km/h!")

    def stop(self):
        print("Car brakes smoothly and parks.")

    def use_feature(self):
        self.turbo_active = True
        print("TURBO BOOST engaged!")


class Boat(Vehicle):
    def __init__(self):
        super().__init__(fuel=50, speed=4, handling=5, acceleration=4)

    def move(self):
        print("Boat sails across the water at 60 km/h!")

    def stop(self):
        print("Boat drops anchor.")

    def use_feature(self):
        print("Boat fires a distress flare!")


class Racecar(Car):
    def __init__(self):
        super().__init__()
        # Override Racecar specific parameters
        self.fuel = 40
        self.speed = 9
        self.handling = 8
        self.acceleration = 9
        self.drs_active = False

    def move(self):
        if random.random() < 0.4:
            print("BANG! Racecar backfires with a loud pop and black smoke!")
        
        if self.drs_active:
            print("Racecar zooms down the track at 350 km/h! DRS active!")
            self.drs_active = False
        else:
            print("Racecar zooms down the track at 300 km/h!")

    def stop(self):
        # Calls parent stop() first
        super().stop()
        print("Racecar deploys parachute — for emergency stop!")

    def use_feature(self):
        self.drs_active = True
        print("DRS active! Drag reduced, speed boosted for next move!")


def race_menu(vehicle):
    print("\n--- RACE MODE ---")
    print("Choose your opponent:")
    print("1. Street Racer (Speed: 7, Handling: 6, Acceleration: 7)")
    print("2. Pro Drifter (Speed: 5, Handling: 9, Acceleration: 6)")
    print("3. Turbo Champion (Speed: 9, Handling: 7, Acceleration: 9)")
    
    choice = input("Enter choice (1-3): ").strip()
    if choice == "1":
        opponent_name = "Street Racer"
        # Instantiate opponent as a Car with custom stats
        opponent = Car()
        opponent.speed = 7
        opponent.handling = 6
        opponent.acceleration = 7
    elif choice == "2":
        opponent_name = "Pro Drifter"
        opponent = Car()
        opponent.speed = 5
        opponent.handling = 9
        opponent.acceleration = 6
    elif choice == "3":
        opponent_name = "Turbo Champion"
        opponent = Racecar()
        opponent.speed = 9
        opponent.handling = 7
        opponent.acceleration = 9
    else:
        print("Invalid opponent choice! Returning to garage.")
        return

    print(f"\nRacing against {opponent_name}!")
    print("The race is 3 laps long. Let's begin!")
    
    player_total = 0
    opponent_total = 0
    
    for lap in range(1, 4):
        print(f"\n--- LAP {lap} ---")
        player_lap = vehicle.race_score()
        opponent_lap = opponent.race_score()
        
        print(f"Your Lap Score:       {player_lap}")
        print(f"{opponent_name} Lap Score: {opponent_lap}")
        
        player_total += player_lap
        opponent_total += opponent_lap
        
    print("\n=== FINAL RESULTS ===")
    print(f"Your Total Score:       {player_total}")
    print(f"{opponent_name} Total Score: {opponent_total}")
    
    if player_total > opponent_total:
        print("\n🏆 Congratulations! You won the race!")
        print("Choose a stat to upgrade:")
        print("1. Speed")
        print("2. Handling")
        print("3. Acceleration")
        upgrade_choice = input("Enter choice (1-3): ").strip()
        if upgrade_choice == "1":
            vehicle.upgrade_stats("speed")
        elif upgrade_choice == "2":
            vehicle.upgrade_stats("handling")
        elif upgrade_choice == "3":
            vehicle.upgrade_stats("acceleration")
        else:
            print("Invalid upgrade choice! No stats were upgraded.")
    elif player_total < opponent_total:
        print(f"\n❌ You lost to {opponent_name}. Better luck next time!")
    else:
        print("\n🤝 It's a tie!")


def garage_menu(vehicle):
    while True:
        print("\n=== GARAGE MENU ===")
        print("1. Move")
        print("2. Stop")
        print("3. Use Feature")
        print("4. Display Stats")
        print("5. Race!")
        print("6. Exit")
        
        choice = input("Enter choice (1-6): ").strip()
        if choice == "1":
            vehicle.move()
        elif choice == "2":
            vehicle.stop()
        elif choice == "3":
            vehicle.use_feature()
        elif choice == "4":
            vehicle.display_stats()
        elif choice == "5":
            race_menu(vehicle)
        elif choice == "6":
            print("Exiting garage. Goodbye!")
            break
        else:
            print("Invalid selection! Please enter a number between 1 and 6.")


def main():
    print("=== WELCOME TO THE VEHICLE GARAGE ===")
    print("Choose a vehicle to start:")
    print("1. Car")
    print("2. Boat")
    print("3. Racecar")
    
    choice = input("Enter choice (1-3): ").strip()
    if choice == "1":
        vehicle = Car()
    elif choice == "2":
        vehicle = Boat()
    elif choice == "3":
        vehicle = Racecar()
    else:
        print("Invalid vehicle selection. Defaulting to Car.")
        vehicle = Car()
        
    garage_menu(vehicle)


if __name__ == "__main__":
    main()
