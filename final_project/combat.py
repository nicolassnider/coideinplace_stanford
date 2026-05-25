import random
from character import Character, create_enemy
from scenario import Scenario

# ANSI color codes for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
RESET = '\033[0m'


class CombatSystem:
    """Manages turn-based combat between player and enemies."""
    
    def __init__(self, player, enemies, scenario):
        """
        Initialize combat system.
        
        Args:
            player (Character): Player character
            enemies (list): List of enemy characters
            scenario (Scenario): Current battle scenario
        """
        self.player = player
        self.enemies = enemies
        self.scenario = scenario
        self.turn_count = 0
        self.battle_log = []
    
    def log(self, message, color=None):
        """
        Add a message to the battle log.
        
        Args:
            message (str): Message to log
            color (str): ANSI color code (GREEN, RED, or None)
        """
        self.battle_log.append(message)
        if color:
            print(f"{color}{message}{RESET}")
        else:
            print(message)
    
    def display_battle_state(self):
        """Display current battle state."""
        print("\n" + "="*60)
        print(f"TURN {self.turn_count}")
        print("="*60)
        print(f"\n{self.player.display_status()}")
        print("\nEnemies:")
        for i, enemy in enumerate(self.enemies, 1):
            if enemy.is_alive:
                print(f"{i}. {enemy}")
        print("="*60 + "\n")
    
    def get_player_action(self):
        """
        Get player's action choice.
        
        Returns:
            str: Action choice
        """
        print("Choose your action:")
        print("1. Physical Attack (2 AP)")
        print("2. Magic Attack (3 MP)")
        print("3. Heal Self (4 MP, 15 HP)")
        print("4. View Battle Log")
        print("5. View Enemy Stats")
        
        while True:
            choice = input("\nEnter your choice (1-5): ")
            if choice in ['1', '2', '3', '4', '5']:
                return choice
            print("Invalid choice. Please enter a number between 1 and 5.")
    
    def select_target(self):
        """
        Let player select a target from alive enemies.
        
        Returns:
            Character: Selected enemy
        """
        alive_enemies = [e for e in self.enemies if e.is_alive]
        
        if len(alive_enemies) == 1:
            return alive_enemies[0]
        
        print("\nSelect target:")
        for i, enemy in enumerate(alive_enemies, 1):
            print(f"{i}. {enemy.name} (HP: {enemy.hp}/{enemy.max_hp})")
        
        while True:
            try:
                choice = int(input("\nEnter target number: "))
                if 1 <= choice <= len(alive_enemies):
                    return alive_enemies[choice - 1]
                print(f"Invalid choice. Please enter a number between 1 and {len(alive_enemies)}.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    
    def execute_player_turn(self):
        """Execute player's turn."""
        self.player.reset_turn_resources()
        self.log(f"\n{self.player.name}'s turn!")
        
        while True:
            action = self.get_player_action()
            
            if action == '1':  # Physical Attack
                target = self.select_target()
                result = self.player.physical_attack(target)
                if result["success"]:
                    self.log(result["message"], GREEN)
                    break
                else:
                    self.log(result["message"], RED)
            
            elif action == '2':  # Magic Attack
                target = self.select_target()
                result = self.player.magic_attack(target)
                if result["success"]:
                    self.log(result["message"], GREEN)
                    break
                else:
                    self.log(result["message"], RED)
            
            elif action == '3':  # Heal
                result = self.player.heal_self()
                if result["success"]:
                    self.log(result["message"], GREEN)
                    break
                else:
                    self.log(result["message"], RED)
            
            elif action == '4':  # View Battle Log
                self.display_battle_log()
            
            elif action == '5':  # View Enemy Stats
                for enemy in self.enemies:
                    if enemy.is_alive:
                        print(enemy.display_status())
    
    def execute_enemy_turn(self, enemy):
        """
        Execute enemy's turn.
        
        Args:
            enemy (Character): Enemy character
        """
        enemy.reset_turn_resources()
        self.log(f"\n{enemy.name}'s turn!")
        
        # Simple AI: Randomly choose between physical and magic attack
        action = random.choice(['physical', 'magic'])
        
        if action == 'physical' and enemy.ap >= 2:
            result = enemy.physical_attack(self.player)
            if result["success"]:
                self.log(result["message"], RED)
            else:
                self.log(result["message"], GREEN)
        elif enemy.mp >= 3:
            result = enemy.magic_attack(self.player)
            if result["success"]:
                self.log(result["message"], RED)
            else:
                self.log(result["message"], GREEN)
        elif enemy.ap >= 2:
            result = enemy.physical_attack(self.player)
            if result["success"]:
                self.log(result["message"], RED)
            else:
                self.log(result["message"], GREEN)
        else:
            self.log(f"{enemy.name} cannot attack and skips their turn!")
    
    def execute_enemy_turns(self):
        """Execute all enemies' turns."""
        for enemy in self.enemies:
            if enemy.is_alive and self.player.is_alive:
                self.execute_enemy_turn(enemy)
    
    def display_battle_log(self):
        """Display the battle log."""
        print("\n" + "="*60)
        print("BATTLE LOG")
        print("="*60)
        for entry in self.battle_log:
            print(entry)
        print("="*60 + "\n")
    
    def check_battle_end(self):
        """
        Check if the battle has ended.
        
        Returns:
            tuple: (bool, str) - (battle_ended, winner)
        """
        if not self.player.is_alive:
            return (True, "enemies")
        
        alive_enemies = [e for e in self.enemies if e.is_alive]
        if not alive_enemies:
            return (True, "player")
        
        return (False, None)
    
    def run_battle(self):
        """
        Run the main battle loop.
        
        Returns:
            str: Winner of the battle ("player" or "enemies")
        """
        self.log(f"\nBattle begins in {self.scenario.name}!")
        self.log(f"{self.player.name} vs {len(self.enemies)} enemy(ies)")
        
        while True:
            self.turn_count += 1
            self.display_battle_state()
            
            # Player's turn
            self.execute_player_turn()
            
            # Check if battle ended
            battle_ended, winner = self.check_battle_end()
            if battle_ended:
                self.display_battle_state()
                return winner
            
            # Enemies' turn
            self.execute_enemy_turns()
            
            # Check if battle ended
            battle_ended, winner = self.check_battle_end()
            if battle_ended:
                self.display_battle_state()
                return winner


def generate_enemies(scenario):
    """
    Generate enemies based on scenario.
    
    Args:
        scenario (Scenario): Current scenario
        
    Returns:
        list: List of enemy characters
    """
    enemy_count = scenario.get_enemy_count()
    enemies = []
    
    enemy_names = ["Goblin", "Orc", "Skeleton", "Dark Knight", "Shadow Mage"]
    difficulties = ["easy", "normal", "hard"]
    
    for i in range(enemy_count):
        name = f"{random.choice(enemy_names)} {i+1}"
        difficulty = random.choice(difficulties)
        enemy = create_enemy(name, difficulty)
        enemies.append(enemy)
    
    return enemies


def start_battle(player, scenario):
    """
    Start a battle with the given player and scenario.
    
    Args:
        player (Character): Player character
        scenario (Scenario): Battle scenario
        
    Returns:
        str: Winner of the battle
    """
    # Apply scenario effects
    scenario.apply_scenario_bonuses(player)
    scenario.apply_scenario_penalties(player)
    
    # Generate enemies
    enemies = generate_enemies(scenario)
    
    print(f"\nEnemies appearing:")
    for enemy in enemies:
        print(f"  - {enemy.name} ({enemy.char_class})")
    
    # Create and run combat system
    combat = CombatSystem(player, enemies, scenario)
    winner = combat.run_battle()
    
    return winner
