import random

class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health
    
    def attack(self):
        return random.randint(10, 20)
    
player = Character("Hero", 100)
enemy = Character("Goblin", 80)

while player.health > 0 and enemy.health > 0:
    print("\n-------------")
    print("Hero HP:", player.health)
    print("Goblin HP:", enemy.health)

    print("\n1. Attack")
    print("2. Heal")

    choice = input("Choose: ")
    if choice == "1":
        damage = player.attack()
        enemy.health -= damage
        print("You dealt", damage, "damage!")
    elif choice == "2":
        heal = random.randint(10, 15)
        player.health = player.health + heal
        print("You healed", heal, "HP!")
    else:
        print("Invalid choice")
    if enemy.health <= 0:
        break
    
    enemy_damage = enemy.attack()
    player.health -= enemy_damage
    print("Goblin dealt", enemy_damage, "damage!")
    enemy_heal = random.randint(1, 3)
    enemy.health = enemy.health + enemy_heal
    print("The Goblin healed by", enemy_heal, "HP!")

if player.health > 0:
    print("\nYou defeated the goblin")
else:
    print("\nYou were defeated")