import random


class Character:
    """Represents a character in the battle game with HP, MP, and AP stats."""
    
    def __init__(self, name, char_class, hp, mp, ap, strength=10, magic_power=10):
        """
        Initialize a character.
        
        Args:
            name (str): Character name
            char_class (str): Character class (e.g., Warrior, Mage, Rogue)
            hp (int): Health Points
            mp (int): Magic Points
            ap (int): Action Points
            strength (int): Physical attack power
            magic_power (int): Magic attack power
        """
        self.name = name
        self.char_class = char_class
        self.max_hp = hp
        self.hp = hp
        self.max_mp = mp
        self.mp = mp
        self.max_ap = ap
        self.ap = ap
        self.strength = strength
        self.magic_power = magic_power
        self.is_alive = True
    
    def is_defeated(self):
        """Check if character is defeated (HP <= 0)."""
        return self.hp <= 0
    
    def take_damage(self, damage):
        """
        Reduce HP by damage amount.
        
        Args:
            damage (int): Amount of damage to take
        """
        self.hp -= damage
        if self.hp <= 0:
            self.hp = 0
            self.is_alive = False
        return damage
    
    def heal(self, amount):
        """
        Restore HP by amount.
        
        Args:
            amount (int): Amount to heal
        """
        self.hp = min(self.hp + amount, self.max_hp)
        return amount
    
    def restore_mp(self, amount):
        """
        Restore MP by amount.
        
        Args:
            amount (int): Amount to restore
        """
        self.mp = min(self.mp + amount, self.max_mp)
        return amount
    
    def restore_ap(self, amount):
        """
        Restore AP by amount.
        
        Args:
            amount (int): Amount to restore
        """
        self.ap = min(self.ap + amount, self.max_ap)
        return amount
    
    def use_ap(self, amount):
        """
        Consume AP for physical actions.
        
        Args:
            amount (int): Amount of AP to consume
            
        Returns:
            bool: True if enough AP, False otherwise
        """
        if self.ap >= amount:
            self.ap -= amount
            return True
        return False
    
    def use_mp(self, amount):
        """
        Consume MP for magic actions.
        
        Args:
            amount (int): Amount of MP to consume
            
        Returns:
            bool: True if enough MP, False otherwise
        """
        if self.mp >= amount:
            self.mp -= amount
            return True
        return False
    
    def physical_attack(self, target, ap_cost=2):
        """
        Perform a physical attack on target.
        
        Args:
            target (Character): Target character
            ap_cost (int): AP cost for the attack
            
        Returns:
            dict: Attack result with damage and success status
        """
        if not self.use_ap(ap_cost):
            return {"success": False, "message": f"Not enough AP! Need {ap_cost}, have {self.ap}"}
        
        # Calculate damage based on strength with some randomness
        base_damage = self.strength
        variance = random.randint(-2, 2)
        damage = max(1, base_damage + variance)
        
        actual_damage = target.take_damage(damage)
        
        return {
            "success": True,
            "damage": actual_damage,
            "message": f"{self.name} attacks {target.name} for {actual_damage} damage!"
        }
    
    def magic_attack(self, target, mp_cost=3, spell_name="Magic Missile"):
        """
        Perform a magic attack on target.
        
        Args:
            target (Character): Target character
            mp_cost (int): MP cost for the spell
            spell_name (str): Name of the spell
            
        Returns:
            dict: Attack result with damage and success status
        """
        if not self.use_mp(mp_cost):
            return {"success": False, "message": f"Not enough MP! Need {mp_cost}, have {self.mp}"}
        
        # Calculate damage based on magic power with some randomness
        base_damage = self.magic_power
        variance = random.randint(-3, 3)
        damage = max(1, base_damage + variance)
        
        actual_damage = target.take_damage(damage)
        
        return {
            "success": True,
            "damage": actual_damage,
            "message": f"{self.name} casts {spell_name} on {target.name} for {actual_damage} damage!"
        }
    
    def heal_self(self, mp_cost=4, heal_amount=15):
        """
        Heal self using magic.
        
        Args:
            mp_cost (int): MP cost for healing
            heal_amount (int): Amount to heal
            
        Returns:
            dict: Heal result with amount healed and success status
        """
        if not self.use_mp(mp_cost):
            return {"success": False, "message": f"Not enough MP! Need {mp_cost}, have {self.mp}"}
        
        actual_heal = self.heal(heal_amount)
        
        return {
            "success": True,
            "healed": actual_heal,
            "message": f"{self.name} heals for {actual_heal} HP!"
        }
    
    def reset_turn_resources(self):
        """Reset AP and partially restore MP at the start of each turn."""
        self.ap = self.max_ap
        mp_restore = 2
        self.restore_mp(mp_restore)
    
    def __str__(self):
        """String representation of character stats."""
        return (f"{self.name} ({self.char_class}) - "
                f"HP: {self.hp}/{self.max_hp} | "
                f"MP: {self.mp}/{self.max_mp} | "
                f"AP: {self.ap}/{self.max_ap}")
    
    def display_status(self):
        """Display detailed character status."""
        status = f"\n{'='*50}\n"
        status += f"Name: {self.name}\n"
        status += f"Class: {self.char_class}\n"
        status += f"HP: {self.hp}/{self.max_hp}\n"
        status += f"MP: {self.mp}/{self.max_mp}\n"
        status += f"AP: {self.ap}/{self.max_ap}\n"
        status += f"Strength: {self.strength}\n"
        status += f"Magic Power: {self.magic_power}\n"
        status += f"Status: {'ALIVE' if self.is_alive else 'DEFEATED'}\n"
        status += f"{'='*50}\n"
        return status


def create_warrior(name):
    """Create a warrior character with high HP and strength."""
    return Character(
        name=name,
        char_class="Warrior",
        hp=100,
        mp=30,
        ap=10,
        strength=15,
        magic_power=5
    )


def create_mage(name):
    """Create a mage character with high MP and magic power."""
    return Character(
        name=name,
        char_class="Mage",
        hp=60,
        mp=80,
        ap=8,
        strength=5,
        magic_power=18
    )


def create_rogue(name):
    """Create a rogue character with balanced stats and high AP."""
    return Character(
        name=name,
        char_class="Rogue",
        hp=75,
        mp=50,
        ap=15,
        strength=12,
        magic_power=10
    )


def create_enemy(name, difficulty="normal"):
    """
    Create an enemy character based on difficulty.
    
    Args:
        name (str): Enemy name
        difficulty (str): Difficulty level (easy, normal, hard)
    """
    if difficulty == "easy":
        return Character(
            name=name,
            char_class="Enemy",
            hp=40,
            mp=20,
            ap=6,
            strength=8,
            magic_power=6
        )
    elif difficulty == "hard":
        return Character(
            name=name,
            char_class="Enemy",
            hp=90,
            mp=50,
            ap=10,
            strength=14,
            magic_power=14
        )
    else:  # normal
        return Character(
            name=name,
            char_class="Enemy",
            hp=60,
            mp=35,
            ap=8,
            strength=10,
            magic_power=10
        )
