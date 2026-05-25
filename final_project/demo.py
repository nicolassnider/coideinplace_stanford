"""
Demo script for Battle Arena console game.
This script showcases the game mechanics without user input.
"""

from character import create_warrior, create_mage, create_rogue, create_enemy
from scenario import create_forest_scenario, create_volcano_scenario, create_castle_scenario
from combat import CombatSystem, generate_enemies


def demo_character_creation():
    """Demonstrate character creation and stats."""
    print("\n" + "="*60)
    print("DEMO: Character Creation")
    print("="*60 + "\n")
    
    # Create different character types
    warrior = create_warrior("Arthur")
    mage = create_mage("Merlin")
    rogue = create_rogue("Shadow")
    
    print("Created three different character classes:")
    print(warrior.display_status())
    print(mage.display_status())
    print(rogue.display_status())


def demo_combat_mechanics():
    """Demonstrate combat mechanics."""
    print("\n" + "="*60)
    print("DEMO: Combat Mechanics")
    print("="*60 + "\n")
    
    # Create two characters
    player = create_warrior("Hero")
    enemy = create_enemy("Monster", "normal")
    
    print(f"Player: {player}")
    print(f"Enemy: {enemy}\n")
    
    # Demonstrate physical attack
    print("--- Physical Attack ---")
    result = player.physical_attack(enemy)
    print(result["message"])
    print(f"Enemy HP after attack: {enemy.hp}/{enemy.max_hp}")
    print(f"Player AP after attack: {player.ap}/{player.max_ap}\n")
    
    # Reset player resources
    player.reset_turn_resources()
    
    # Demonstrate magic attack
    print("--- Magic Attack ---")
    result = player.magic_attack(enemy)
    print(result["message"])
    print(f"Enemy HP after attack: {enemy.hp}/{enemy.max_hp}")
    print(f"Player MP after attack: {player.mp}/{player.max_mp}\n")
    
    # Reset player resources
    player.reset_turn_resources()
    
    # Demonstrate healing
    print("--- Healing ---")
    player.hp = 30  # Reduce HP to show healing
    print(f"Player HP before heal: {player.hp}/{player.max_hp}")
    result = player.heal_self()
    print(result["message"])
    print(f"Player HP after heal: {player.hp}/{player.max_hp}\n")


def demo_scenario_effects():
    """Demonstrate scenario effects on characters."""
    print("\n" + "="*60)
    print("DEMO: Scenario Effects")
    print("="*60 + "\n")
    
    # Create a character
    warrior = create_warrior("Knight")
    mage = create_mage("Sorcerer")
    
    # Get a scenario
    forest = create_forest_scenario()
    print(forest.display_info())
    
    # Apply scenario effects to warrior
    print("\n--- Warrior in Forest Scenario ---")
    print(f"Before: HP={warrior.max_hp}, MP={warrior.max_mp}, AP={warrior.max_ap}")
    forest.apply_scenario_bonuses(warrior)
    forest.apply_scenario_penalties(warrior)
    print(f"After: HP={warrior.max_hp}, MP={warrior.max_mp}, AP={warrior.max_ap}")
    print(f"Advantage: {forest.get_pros_for_class('Warrior')}")
    print(f"Disadvantage: {forest.get_cons_for_class('Warrior')}")
    
    # Reset warrior
    warrior = create_warrior("Knight")
    
    # Apply scenario effects to mage
    print("\n--- Mage in Forest Scenario ---")
    print(f"Before: HP={mage.max_hp}, MP={mage.max_mp}, AP={mage.max_ap}")
    forest.apply_scenario_bonuses(mage)
    forest.apply_scenario_penalties(mage)
    print(f"After: HP={mage.max_hp}, MP={mage.max_mp}, AP={mage.max_ap}")
    print(f"Advantage: {forest.get_pros_for_class('Mage')}")
    print(f"Disadvantage: {forest.get_cons_for_class('Mage')}")


def demo_auto_battle():
    """Demonstrate an automated battle."""
    print("\n" + "="*60)
    print("DEMO: Automated Battle")
    print("="*60 + "\n")
    
    # Create player and scenario
    player = create_mage("Gandalf")
    scenario = create_volcano_scenario()
    
    print(f"Player: {player}")
    print(f"Scenario: {scenario.name}\n")
    
    # Apply scenario effects
    scenario.apply_scenario_bonuses(player)
    scenario.apply_scenario_penalties(player)
    
    print(f"Player stats after scenario effects:")
    print(f"  HP: {player.hp}/{player.max_hp}")
    print(f"  MP: {player.mp}/{player.max_mp}")
    print(f"  AP: {player.ap}/{player.max_ap}")
    print(f"  Magic Power: {player.magic_power}\n")
    
    # Generate enemies
    enemies = generate_enemies(scenario)
    print(f"Enemies appearing:")
    for enemy in enemies:
        print(f"  - {enemy.name} (HP: {enemy.hp}, MP: {enemy.mp}, AP: {enemy.ap})")
    
    # Create combat system
    combat = CombatSystem(player, enemies, scenario)
    
    # Run a few turns manually to show the battle
    print("\n" + "="*60)
    print("BATTLE SIMULATION (First 3 turns)")
    print("="*60 + "\n")
    
    for turn in range(1, 4):
        combat.turn_count = turn
        combat.display_battle_state()
        
        # Player turn - attack first enemy
        combat.player.reset_turn_resources()
        combat.log(f"\n{combat.player.name}'s turn!")
        
        alive_enemies = [e for e in combat.enemies if e.is_alive]
        if alive_enemies:
            target = alive_enemies[0]
            result = combat.player.magic_attack(target)
            combat.log(result["message"])
        
        # Check if battle ended
        battle_ended, winner = combat.check_battle_end()
        if battle_ended:
            break
        
        # Enemy turns
        combat.execute_enemy_turns()
        
        # Check if battle ended
        battle_ended, winner = combat.check_battle_end()
        if battle_ended:
            break
    
    # Show final state
    combat.display_battle_state()
    
    battle_ended, winner = combat.check_battle_end()
    if battle_ended:
        if winner == "player":
            print("\nVICTORY! Player has defeated all enemies!")
        else:
            print("\nDEFEAT! Player has fallen in battle...")
    else:
        print("\nBattle simulation ended after 3 turns.")


def run_all_demos():
    """Run all demo demonstrations."""
    print("\n" + "="*60)
    print("PYTHON AND DUNGEONS - DEMO SCRIPT")
    print("="*60)
    print("This script demonstrates the game mechanics:")
    print("1. Character Creation")
    print("2. Combat Mechanics")
    print("3. Scenario Effects")
    print("4. Automated Battle")
    print("="*60)
    
    demo_character_creation()
    demo_combat_mechanics()
    demo_scenario_effects()
    demo_auto_battle()
    
    print("\n" + "="*60)
    print("DEMO COMPLETE")
    print("="*60)
    print("\nTo play the interactive game, run: python main.py")
    print("="*60 + "\n")


if __name__ == "__main__":
    run_all_demos()
