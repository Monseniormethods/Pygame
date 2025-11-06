import pygame
import sys
import random
from typing import List, Optional

pygame.init()

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Divine Combat: Pantheons of Legend')
clock = pygame.time.Clock()

DESERT_SAND = (194, 178, 128)
DARK_SAND = (160, 144, 94)
SKY_BLUE = (135, 206, 235)
SUN_YELLOW = (255, 223, 0)
HEALTH_RED = (220, 20, 60)
HEALTH_GREEN = (50, 205, 50)
STAT_BLUE = (100, 149, 237)
TEXT_WHITE = (255, 255, 255)
TEXT_BLACK = (30, 30, 30)
GOLD = (255, 215, 0)

class Weapon:
    def __init__(self, name: str, power_bonus: int, speed_modifier: int = 0):
        self.name = name
        self.power_bonus = power_bonus
        self.speed_modifier = speed_modifier

class Character:
    def __init__(self, name: str, pantheon: str, title: str, health: int, power: int, speed: int, defense: int):
        self.name = name
        self.pantheon = pantheon
        self.title = title
        self.max_health = health
        self.health = health
        self.base_power = power
        self.base_speed = speed
        self.defense = defense
        self.weapon: Optional[Weapon] = None
        self.x = 0
        self.y = 0
        
    @property
    def power(self):
        return self.base_power + (self.weapon.power_bonus if self.weapon else 0)
    
    @property
    def speed(self):
        return self.base_speed + (self.weapon.speed_modifier if self.weapon else 0)
    
    def attack(self, target: 'Character') -> int:
        base_damage = self.power
        damage_variation = random.randint(-5, 10)
        total_damage = max(0, base_damage + damage_variation - target.defense // 2)
        target.health = max(0, target.health - total_damage)
        return total_damage
    
    def is_alive(self) -> bool:
        return self.health > 0
    
    def equip_weapon(self, weapon: Weapon):
        self.weapon = weapon

SANTERIA_GODS = [
    Character("Changó", "Santeria", "God of Thunder & War", health=120, power=35, speed=25, defense=20),
    Character("Yemayá", "Santeria", "Goddess of the Sea", health=130, power=28, speed=22, defense=28),
    Character("Ochún", "Santeria", "Goddess of Love & Rivers", health=110, power=30, speed=30, defense=18),
    Character("Obatalá", "Santeria", "Father of Creation", health=140, power=25, speed=18, defense=32),
]

VODUN_GODS = [
    Character("Papa Legba", "Vodun", "Guardian of the Crossroads", health=115, power=32, speed=28, defense=22),
    Character("Baron Samedi", "Vodun", "Loa of Death", health=125, power=38, speed=20, defense=24),
    Character("Maman Brigitte", "Vodun", "Loa of Cemeteries", health=120, power=33, speed=24, defense=26),
    Character("Damballah", "Vodun", "Serpent God of Creation", health=135, power=30, speed=26, defense=30),
]

MAYA_GODS = [
    Character("Kukulkan", "Maya", "Feathered Serpent God", health=140, power=34, speed=27, defense=25),
    Character("Ixchel", "Maya", "Goddess of the Moon", health=115, power=31, speed=29, defense=20),
    Character("Ah Puch", "Maya", "God of Death", health=120, power=40, speed=18, defense=22),
    Character("Chaac", "Maya", "God of Rain & Lightning", health=130, power=36, speed=23, defense=27),
]

INCA_GODS = [
    Character("Inti", "Inca", "God of the Sun", health=150, power=32, speed=24, defense=30),
    Character("Mama Quilla", "Inca", "Goddess of the Moon", health=125, power=29, speed=28, defense=25),
    Character("Viracocha", "Inca", "Creator God", health=145, power=31, speed=20, defense=34),
    Character("Illapa", "Inca", "God of Thunder", health=135, power=37, speed=26, defense=23),
]

ALL_GODS = SANTERIA_GODS + VODUN_GODS + MAYA_GODS + INCA_GODS

WEAPONS = [
    Weapon("Divine Axe", power_bonus=15, speed_modifier=-3),
    Weapon("Sacred Spear", power_bonus=12, speed_modifier=2),
    Weapon("Celestial Blade", power_bonus=18, speed_modifier=-5),
    Weapon("Lightning Staff", power_bonus=10, speed_modifier=5),
    Weapon("Serpent Whip", power_bonus=8, speed_modifier=8),
]

class Game:
    def __init__(self):
        self.state = "menu"
        self.player: Optional[Character] = None
        self.opponent: Optional[Character] = None
        self.turn = "player"
        self.message = ""
        self.message_timer = 0
        self.quests_completed = 0
        self.available_weapon: Optional[Weapon] = None
        
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 36)
        self.font_small = pygame.font.Font(None, 28)
        self.font_tiny = pygame.font.Font(None, 22)
        
    def draw_desert_background(self):
        screen.fill(SKY_BLUE)
        
        pygame.draw.circle(screen, SUN_YELLOW, (1000, 100), 60)
        
        pygame.draw.rect(screen, DESERT_SAND, (0, SCREEN_HEIGHT - 200, SCREEN_WIDTH, 200))
        
        for i in range(5):
            x = 150 + i * 250
            y = SCREEN_HEIGHT - 200 + random.randint(-10, 10)
            pygame.draw.polygon(screen, DARK_SAND, [
                (x, y), (x + 60, y + 80), (x + 40, y + 100), (x - 40, y + 100), (x - 60, y + 80)
            ])
    
    def draw_menu(self):
        self.draw_desert_background()
        
        title = self.font_large.render("DIVINE COMBAT", True, GOLD)
        subtitle = self.font_medium.render("Pantheons of Legend", True, TEXT_WHITE)
        
        screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 100))
        screen.blit(subtitle, (SCREEN_WIDTH // 2 - subtitle.get_width() // 2, 160))
        
        pantheon_text = self.font_small.render("Choose Your God (Press Key):", True, TEXT_BLACK)
        screen.blit(pantheon_text, (50, 250))
        
        y_pos = 300
        
        key_sets = [
            ("Santeria", SANTERIA_GODS, ['Q', 'W', 'E', 'R']),
            ("Vodun", VODUN_GODS, ['A', 'S', 'D', 'F']),
            ("Maya", MAYA_GODS, ['Z', 'X', 'C', 'V']),
            ("Inca", INCA_GODS, ['T', 'G', 'H', 'B'])
        ]
        
        for pantheon_name, gods, keys in key_sets:
            pantheon_label = self.font_small.render(f"{pantheon_name}:", True, GOLD)
            screen.blit(pantheon_label, (50, y_pos))
            y_pos += 35
            
            for i, god in enumerate(gods):
                key = keys[i] if i < len(keys) else '?'
                god_text = self.font_tiny.render(
                    f"[{key}] {god.name} - {god.title} (H:{god.max_health} P:{god.base_power} S:{god.base_speed} D:{god.defense})",
                    True, TEXT_BLACK
                )
                screen.blit(god_text, (70, y_pos))
                y_pos += 30
            y_pos += 10
    
    def draw_combat(self):
        self.draw_desert_background()
        
        if self.player:
            self.draw_character_panel(self.player, 50, 50, "PLAYER")
        
        if self.opponent:
            self.draw_character_panel(self.opponent, SCREEN_WIDTH - 450, 50, "OPPONENT")
        
        if self.message and self.message_timer > 0:
            msg_surface = self.font_medium.render(self.message, True, GOLD)
            pygame.draw.rect(screen, TEXT_BLACK, 
                           (SCREEN_WIDTH // 2 - msg_surface.get_width() // 2 - 20,
                            SCREEN_HEIGHT // 2 - 40, 
                            msg_surface.get_width() + 40, 80))
            screen.blit(msg_surface, (SCREEN_WIDTH // 2 - msg_surface.get_width() // 2, SCREEN_HEIGHT // 2 - 20))
        
        instructions = self.font_small.render("Press SPACE to Attack", True, TEXT_WHITE)
        screen.blit(instructions, (SCREEN_WIDTH // 2 - instructions.get_width() // 2, SCREEN_HEIGHT - 100))
        
        if self.available_weapon:
            weapon_text = self.font_small.render(f"Press W to equip {self.available_weapon.name}", True, GOLD)
            screen.blit(weapon_text, (SCREEN_WIDTH // 2 - weapon_text.get_width() // 2, SCREEN_HEIGHT - 60))
    
    def draw_character_panel(self, char: Character, x: int, y: int, label: str):
        pygame.draw.rect(screen, (50, 50, 50, 200), (x, y, 400, 250))
        pygame.draw.rect(screen, GOLD, (x, y, 400, 250), 3)
        
        name_text = self.font_medium.render(f"{char.name}", True, GOLD)
        screen.blit(name_text, (x + 10, y + 10))
        
        label_text = self.font_tiny.render(label, True, TEXT_WHITE)
        screen.blit(label_text, (x + 10, y + 45))
        
        pantheon_text = self.font_tiny.render(f"{char.pantheon} - {char.title}", True, TEXT_WHITE)
        screen.blit(pantheon_text, (x + 10, y + 70))
        
        health_percent = char.health / char.max_health
        pygame.draw.rect(screen, HEALTH_RED, (x + 10, y + 100, 380, 25))
        pygame.draw.rect(screen, HEALTH_GREEN, (x + 10, y + 100, int(380 * health_percent), 25))
        health_text = self.font_small.render(f"Health: {char.health}/{char.max_health}", True, TEXT_WHITE)
        screen.blit(health_text, (x + 15, y + 102))
        
        stats_y = y + 140
        stats = [
            f"Power: {char.power}",
            f"Speed: {char.speed}",
            f"Defense: {char.defense}"
        ]
        for stat in stats:
            stat_text = self.font_tiny.render(stat, True, STAT_BLUE)
            screen.blit(stat_text, (x + 10, stats_y))
            stats_y += 25
        
        if char.weapon:
            weapon_text = self.font_tiny.render(f"Weapon: {char.weapon.name}", True, GOLD)
            screen.blit(weapon_text, (x + 10, y + 220))
    
    def select_god(self, index: int):
        if 0 <= index < len(ALL_GODS):
            self.player = Character(
                ALL_GODS[index].name,
                ALL_GODS[index].pantheon,
                ALL_GODS[index].title,
                ALL_GODS[index].max_health,
                ALL_GODS[index].base_power,
                ALL_GODS[index].base_speed,
                ALL_GODS[index].defense
            )
            
            available_opponents = [g for g in ALL_GODS if g.name != self.player.name]
            opponent_template = random.choice(available_opponents)
            self.opponent = Character(
                opponent_template.name,
                opponent_template.pantheon,
                opponent_template.title,
                opponent_template.max_health,
                opponent_template.base_power,
                opponent_template.base_speed,
                opponent_template.defense
            )
            
            self.state = "combat"
            self.turn = "player" if self.player.speed >= self.opponent.speed else "opponent"
    
    def player_attack(self):
        if self.player and self.opponent:
            damage = self.player.attack(self.opponent)
            self.message = f"{self.player.name} deals {damage} damage!"
            self.message_timer = 60
            
            if not self.opponent.is_alive():
                self.victory()
            else:
                self.turn = "opponent"
    
    def opponent_attack(self):
        if self.player and self.opponent:
            damage = self.opponent.attack(self.player)
            self.message = f"{self.opponent.name} deals {damage} damage!"
            self.message_timer = 60
            
            if not self.player.is_alive():
                self.defeat()
            else:
                self.turn = "player"
    
    def victory(self):
        self.quests_completed += 1
        self.message = f"VICTORY! Quest {self.quests_completed} Complete!"
        self.message_timer = 120
        
        if random.random() < 0.5:
            self.available_weapon = random.choice(WEAPONS)
        
        pygame.time.wait(2000)
        self.state = "menu"
        self.player = None
        self.opponent = None
    
    def defeat(self):
        self.message = "DEFEAT! The gods are disappointed..."
        self.message_timer = 120
        pygame.time.wait(2000)
        self.state = "menu"
        self.player = None
        self.opponent = None
    
    def equip_weapon(self):
        if self.available_weapon and self.player:
            self.player.equip_weapon(self.available_weapon)
            self.message = f"Equipped {self.available_weapon.name}!"
            self.message_timer = 60
            self.available_weapon = None
    
    def update(self):
        if self.message_timer > 0:
            self.message_timer -= 1
        
        if self.state == "combat" and self.turn == "opponent" and self.message_timer == 0:
            pygame.time.wait(800)
            self.opponent_attack()
    
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if event.type == pygame.KEYDOWN:
                    if self.state == "menu":
                        key_map = {
                            pygame.K_q: 0, pygame.K_w: 1, pygame.K_e: 2, pygame.K_r: 3,
                            pygame.K_a: 4, pygame.K_s: 5, pygame.K_d: 6, pygame.K_f: 7,
                            pygame.K_z: 8, pygame.K_x: 9, pygame.K_c: 10, pygame.K_v: 11,
                            pygame.K_t: 12, pygame.K_g: 13, pygame.K_h: 14, pygame.K_b: 15
                        }
                        if event.key in key_map:
                            self.select_god(key_map[event.key])
                    
                    elif self.state == "combat":
                        if event.key == pygame.K_SPACE and self.turn == "player" and self.message_timer == 0:
                            self.player_attack()
                        elif event.key == pygame.K_w and self.available_weapon:
                            self.equip_weapon()
            
            self.update()
            
            if self.state == "menu":
                self.draw_menu()
            elif self.state == "combat":
                self.draw_combat()
            
            pygame.display.flip()
            clock.tick(60)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
