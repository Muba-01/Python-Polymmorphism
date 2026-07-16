# Vehicle Garage System (Python Polymorphism Project)

A clean, interactive Python simulation showing Object-Oriented Programming (OOP) concepts in action: **Abstract Base Classes (ABCs)**, **Method Overriding**, **`super()` inheritance**, and **Runtime Polymorphism**.

## 🚀 Key Features

- **Polymorphic Vehicles**: Choose between a **Car**, **Boat**, and **Racecar**, all sharing the same unified interface but with unique movement and stopping behaviors.
- **Interactive Garage Menu**:
  1. **Move**: Triggers vehicle-specific drive/sail/zoom speeds and states.
  2. **Stop**: Brakes or anchors the vehicle. The `Racecar` subclass overrides the parent stop routine and calls `super().stop()` to deploy a recovery parachute.
  3. **Use Feature**: Triggers unique mechanical features (Car's Turbo Boost, Boat's Distress Flare, and Racecar's DRS).
  4. **Display Stats**: Prints current statistics (Fuel level, Speed, Handling, Acceleration).
  5. **Race!**: Initiates an interactive race simulator.
- **Race Simulation Mode**:
  - Race against three AI opponents: **Street Racer**, **Pro Drifter**, and **Turbo Champion**.
  - Computes a weighted performance score across a 3-lap race using a formula based on `Speed`, `Handling`, `Acceleration`, and a random `Luck` factor.
  - If you win, you can choose a stat to permanently upgrade by `+1` (capped at a maximum of `10/10`).

---

## 🏗 Class Hierarchy & Design

```
         +-----------------------------+
         |        Vehicle (ABC)        |
         +-----------------------------+
         | - fuel, speed, handling,    |
         |   acceleration              |
         +--------------+--------------+
                        |
         +--------------+--------------+
         |                             |
  +------v------+               +------v------+
  |  Car Class  |               |  Boat Class |
  +------+------+               +-------------+
         |
  +------v------+
  |   Racecar   |
  +-------------+
```

### 1. Abstract Base Class: `Vehicle`
Defines the required constructor and blueprint interface:
*   **Abstract Methods**: `move()`, `stop()`, `use_feature()`
*   **Concrete Methods**: `display_stats()`, `upgrade_stats()`, `race_score()`
*   **Instantiation**: Direct instantiation of `Vehicle` raises a `TypeError`.

### 2. Concrete Subclasses
*   **Car** (Fuel: `80%` | Top Speed: `6`, Handling: `7`, Acceleration: `6`):
    *   Turbo Boost sets next movement speed to `200 km/h` (standard is `120 km/h`).
*   **Boat** (Fuel: `50%` | Top Speed: `4`, Handling: `5`, Acceleration: `4`):
    *   Standard movement at `60 km/h`, drops anchor to stop, fires distress flares.
*   **Racecar** (Fuel: `40%` | Top Speed: `9`, Handling: `8`, Acceleration: `9`):
    *   Inherits from `Car`. Overrides `move()` to zoom at `300 km/h` (or `350 km/h` with DRS active) but includes a `40%` chance of a funny backfire gag.
    *   Overrides `stop()` to call `super().stop()` and then deploys a parachute for emergency stopping.
    *   Feature activates DRS (Drag Reduction System) boosting top speed on the next move.

---

## 🎮 How to Run

Execute the main interactive garage menu:
```bash
python garage_system.py
```

## 🧪 Running Self-Check Tests

Verify all constraints (abstract class blocks, stat upgrade caps, features, and calculations) using the included test suite:
```bash
python test_garage.py
```
