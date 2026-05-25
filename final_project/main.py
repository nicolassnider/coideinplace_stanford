import random
from character import create_warrior, create_mage, create_rogue
from scenario import select_scenario, get_all_scenarios
from combat import start_battle


def display_title():
    """Display game title."""
    print("\n" + "="*60)
    print("     PYTHON AND DUNGEONS")
    print("="*60 + "\n")


def initialize_seed():
    """
    Ask user for a seed to control randomness.
    
    Returns:
        int or None: Seed value if provided, None for random
    """
    print("Seed Configuration:")
    print("Enter a seed number to control randomness (same seed = same results)")
    print("Leave empty for completely random gameplay")
    
    while True:
        seed_input = input("\nEnter seed (or press Enter for random): ").strip()
        if seed_input == "":
            print("Using random seed...")
            return None
        try:
            seed = int(seed_input)
            print(f"Using seed: {seed}")
            return seed
        except ValueError:
            print("Invalid input. Please enter a number or leave empty.")


def select_character_class():
    """
    Let the player select their character class.
    
    Returns:
        Character: Selected character
    """
    print("Choose your character class:")
    print("1. Warrior - High HP and Strength, Low MP")
    print("2. Mage - High MP and Magic Power, Low HP")
    print("3. Rogue - Balanced stats, High AP")
    
    while True:
        try:
            choice = int(input("\nEnter your choice (1-3): "))
            if choice == 1:
                name = input("Enter your character name: ")
                return create_warrior(name)
            elif choice == 2:
                name = input("Enter your character name: ")
                return create_mage(name)
            elif choice == 3:
                name = input("Enter your character name: ")
                return create_rogue(name)
            else:
                print("Invalid choice. Please select a number between 1 and 3.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    """Main game entry point."""
    display_title()
    
    # Initialize seed for randomness control
    seed = initialize_seed()
    if seed is not None:
        random.seed(seed)
    
    # Select character
    player = select_character_class()
    print(f"\nYou have chosen: {player.display_status()}")
    
    # Select scenario
    scenario = select_scenario()
    print(scenario.display_info())
    
    # Show scenario effects on player
    print(f"\nScenario effects applied to {player.name}:")
    print(f"  Advantages: {scenario.get_pros_for_class(player.char_class)}")
    print(f"  Disadvantages: {scenario.get_cons_for_class(player.char_class)}")
    
    # Start battle
    print("\n" + "="*60)
    print("STARTING BATTLE!")
    print("="*60)
    
    winner = start_battle(player, scenario)
    
    # Display result
    print("\n" + "="*60)
    if winner == "player":
        print(f"VICTORY! {player.name} has defeated all enemies!")
    else:
        print(f"DEFEAT! {player.name} has fallen in battle...")
    print("="*60 + "\n")
    
    # Ask if player wants to play again
    play_again = input("Do you want to play again? (y/n): ").lower()
    if play_again == 'y':
        main()
    else:
        print("\nThanks for playing Python and Dungeons!")


if __name__ == "__main__":
    main()
