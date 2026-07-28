# Avatar-battle-game
A turn-based battle game written in Python. The player is required to fight a goblin by choosing to attack or heal.
# Python Turn-Based Battle Game

A simple turn-based battle game written in Python. The player fights a goblin by choosing to attack or heal each turn until one character is defeated.

## Features

* Object-oriented design using a `Character` class
* Random attack damage (10–20)
* Random healing for the player (10–15 HP)
* Enemy automatically attacks each turn
* Enemy regenerates a small amount of health after attacking
* Simple command-line interface

## How It Works

1. The player starts with **100 HP**.
2. The goblin starts with **80 HP**.
3. Each turn, the player can choose to:

   * **Attack** – Deal 10–20 damage.
   * **Heal** – Recover 10–15 HP.
4. If the goblin survives, it:

   * Attacks the player for 10–20 damage.
   * Regenerates 1–3 HP.
5. The game ends when either the player or the goblin reaches 0 HP.

## Requirements

* Python 3.x

No external libraries are required. The game only uses Python's built-in `random` module.

## Running the Game

1. Save the code as `battle_game.py`.
2. Open a terminal in the project folder.
3. Run:

```bash
python battle_game.py
```

## Example Gameplay

```text
-------------
Hero HP: 100
Goblin HP: 80

1. Attack
2. Heal
Choose: 1

You dealt 17 damage!
Goblin dealt 13 damage!
The Goblin healed by 2 HP!
```

## Project Structure

```
battle_game.py
README.md
```

## Future Improvements

* Add a maximum health limit
* Add critical hits
* Add multiple enemy types
* Add player leveling and experience points
* Add inventory and healing potions
* Add different attack abilities
* Save and load game progress

## License

This project is open source and available under the MIT License.
