# Python and Dungeons: Console Strategy Game

A turn-based console battle game where you control a hero fighting against enemies in various dungeons. Use strategy to manage your Health Points (HP), Magic Points (MP), and Action Points (AP) to defeat your opponents!

## Features

- **Dynamic Scenarios**: Each battle takes place in a unique scenario with pros and cons for different character types
- **Strategic Combat System**: 
  - Physical attacks consume Action Points (AP)
  - Magic spells consume Magic Points (MP)
  - Manage your resources wisely to survive
- **Multiple Enemies**: Face 1 to 3 enemy characters in each battle
- **Character Stats**: Each character has HP, MP, and AP that determine their capabilities
- **Seed System**: Control randomness with a seed number for reproducible gameplay

## How to Play

1. Run the game: `python main.py`
2. Enter a seed number to control randomness (optional - leave empty for random)
3. Choose your character class
4. Select a scenario for battle
5. Take turns attacking enemies using physical moves or magic spells
6. Defeat all enemies to win!

## Game Mechanics

### Character Stats
- **HP (Health Points)**: When HP reaches 0, the character is defeated
- **MP (Magic Points)**: Consumed by magic spells and actions
- **AP (Action Points)**: Consumed by physical moves and attacks

### Combat
- Physical moves deal damage based on character strength but consume AP
- Magic spells can have various effects (damage, healing, buffs) but consume MP
- Each turn, you can choose which action to take based on your available resources
- Enemies will also take turns attacking you

### Seed System
- Enter a seed number at the start to control all random events in the game
- Using the same seed will produce identical results for:
  - Damage variance in attacks
  - Enemy action choices
  - Enemy generation (names and difficulty)
  - Number of enemies per scenario
- Leave empty for completely random gameplay
- Useful for testing strategies or sharing reproducible game scenarios

## Project Structure

```
final_project/
├── README.md
├── main.py           # Main game entry point
├── character.py      # Character class definition
├── scenario.py       # Dungeon scenario class with pros/cons
├── combat.py         # Combat system and game loop
└── demo.py           # Demo script showcasing the game
```

## Requirements

- Python 3.6 or higher

## Future Enhancements

- More character classes with unique abilities
- Additional dungeons with environmental effects
- Item system for potions and equipment
- Experience and leveling system
- Save/load game functionality

## Author

**Nicolás Snider**

- GitHub: https://github.com/nicolassnider/
- LinkedIn: https://www.linkedin.com/in/nicolas-snider-7a362b39/

Created for Stanford Code In Place 2026 Final Project
