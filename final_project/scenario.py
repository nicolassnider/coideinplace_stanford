class Scenario:
    """Represents a battle scenario with pros and cons for different character types."""
    
    def __init__(self, name, description, pros, cons, enemy_count_range=(1, 3)):
        """
        Initialize a scenario.
        
        Args:
            name (str): Scenario name
            description (str): Scenario description
            pros (dict): Dictionary mapping character classes to bonus descriptions
            cons (dict): Dictionary mapping character classes to penalty descriptions
            enemy_count_range (tuple): Range of enemies (min, max)
        """
        self.name = name
        self.description = description
        self.pros = pros
        self.cons = cons
        self.enemy_count_range = enemy_count_range
    
    def get_pros_for_class(self, char_class):
        """Get pros for a specific character class."""
        return self.pros.get(char_class, "No special advantages")
    
    def get_cons_for_class(self, char_class):
        """Get cons for a specific character class."""
        return self.cons.get(char_class, "No special disadvantages")
    
    def get_enemy_count(self):
        """Get a random number of enemies within the range."""
        import random
        return random.randint(self.enemy_count_range[0], self.enemy_count_range[1])
    
    def apply_scenario_bonuses(self, character):
        """
        Apply scenario bonuses to a character.
        
        Args:
            character (Character): Character to apply bonuses to
        """
        char_class = character.char_class
        
        if char_class in self.pros:
            bonus = self.pros[char_class]
            if "HP" in bonus:
                character.max_hp += 10
                character.hp += 10
            if "MP" in bonus:
                character.max_mp += 10
                character.mp += 10
            if "AP" in bonus:
                character.max_ap += 3
                character.ap += 3
            if "Strength" in bonus:
                character.strength += 3
            if "Magic" in bonus:
                character.magic_power += 3
    
    def apply_scenario_penalties(self, character):
        """
        Apply scenario penalties to a character.
        
        Args:
            character (Character): Character to apply penalties to
        """
        char_class = character.char_class
        
        if char_class in self.cons:
            penalty = self.cons[char_class]
            if "HP" in penalty:
                character.max_hp = max(10, character.max_hp - 10)
                character.hp = min(character.hp, character.max_hp)
            if "MP" in penalty:
                character.max_mp = max(5, character.max_mp - 10)
                character.mp = min(character.mp, character.max_mp)
            if "AP" in penalty:
                character.max_ap = max(3, character.max_ap - 2)
                character.ap = min(character.ap, character.max_ap)
            if "Strength" in penalty:
                character.strength = max(3, character.strength - 2)
            if "Magic" in penalty:
                character.magic_power = max(3, character.magic_power - 2)
    
    def display_info(self):
        """Display scenario information."""
        info = f"\n{'='*60}\n"
        info += f"SCENARIO: {self.name}\n"
        info += f"{'='*60}\n"
        info += f"{self.description}\n\n"
        info += "Class Advantages:\n"
        for char_class, advantage in self.pros.items():
            info += f"  - {char_class}: {advantage}\n"
        info += "\nClass Disadvantages:\n"
        for char_class, disadvantage in self.cons.items():
            info += f"  - {char_class}: {disadvantage}\n"
        info += f"\nEnemies: {self.enemy_count_range[0]} to {self.enemy_count_range[1]}\n"
        info += f"{'='*60}\n"
        return info


def create_forest_scenario():
    """Create a forest scenario with advantages for Rogues."""
    return Scenario(
        name="Enchanted Forest",
        description="A mystical forest filled with ancient trees and magical creatures. "
                   "The terrain is difficult to navigate, but stealthy warriors thrive here.",
        pros={
            "Rogue": "+5 AP, +3 Strength (Stealth advantage)",
            "Mage": "+10 MP (Magical atmosphere)"
        },
        cons={
            "Warrior": "-5 AP (Difficult terrain)"
        },
        enemy_count_range=(1, 2)
    )


def create_volcano_scenario():
    """Create a volcano scenario with advantages for Mages."""
    return Scenario(
        name="Volcanic Cavern",
        description="A scorching hot cavern near an active volcano. "
                   "The intense heat favors those who can harness fire magic.",
        pros={
            "Mage": "+5 Magic Power, +10 MP (Fire magic enhanced)",
            "Warrior": "+10 HP (Heat resistance)"
        },
        cons={
            "Rogue": "-5 AP (Heat exhaustion)"
        },
        enemy_count_range=(2, 3)
    )


def create_castle_scenario():
    """Create a castle scenario with advantages for Warriors."""
    return Scenario(
        name="Ancient Castle",
        description="An old castle with stone walls and open courtyards. "
                   "Perfect for traditional combat and honorable duels.",
        pros={
            "Warrior": "+5 Strength, +10 HP (Combat advantage)",
            "Rogue": "+3 AP (Many hiding spots)"
        },
        cons={
            "Mage": "-5 Magic Power (Anti-magic wards)"
        },
        enemy_count_range=(1, 3)
    )


def create_dungeon_scenario():
    """Create a dungeon scenario with mixed effects."""
    return Scenario(
        name="Dark Dungeon",
        description="A dark, damp dungeon filled with traps and monsters. "
                   "Only the most adaptable survive here.",
        pros={
            "Rogue": "+5 AP, +3 Strength (Trap expertise)",
            "Warrior": "+5 HP (Tough constitution)"
        },
        cons={
            "Mage": "-10 MP (Dampening field)",
            "Rogue": "-5 HP (Dangerous environment)"
        },
        enemy_count_range=(2, 3)
    )


def get_all_scenarios():
    """Return a list of all available scenarios."""
    return [
        create_forest_scenario(),
        create_volcano_scenario(),
        create_castle_scenario(),
        create_dungeon_scenario()
    ]


def select_scenario():
    """
    Let the user select a scenario from available options.
    
    Returns:
        Scenario: Selected scenario
    """
    scenarios = get_all_scenarios()
    
    print("\nAvailable Scenarios:")
    print("=" * 60)
    for i, scenario in enumerate(scenarios, 1):
        print(f"{i}. {scenario.name}")
    
    while True:
        try:
            choice = int(input("\nSelect a scenario (1-4): "))
            if 1 <= choice <= len(scenarios):
                return scenarios[choice - 1]
            else:
                print("Invalid choice. Please select a number between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number.")
