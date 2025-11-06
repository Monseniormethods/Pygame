# Divine Combat: Pantheons of Legend

## Overview

Divine Combat is a turn-based fighting game built with Pygame where players control gods and goddesses from Santeria, Vodun, Maya, and Inca pantheons. The game features a combat system with character stats (health, power, speed, defense), weapon mechanics earned as quest rewards, and visual rendering of battles in a desert-themed arena. Players select their deity using letter keys and battle AI-controlled opponents in turn-based combat.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Game Engine**: Pygame-based rendering system
- **Display**: Fixed 1200x800 pixel game window
- **Visual Design**: Desert/arena theme with custom color palette
- **UI Components**: Character stats display, health bars, and combat visuals

**Design Rationale**: Pygame provides a simple, self-contained framework for 2D game development without requiring complex web frontend infrastructure. The fixed resolution ensures consistent visual experience across different systems.

### Game Logic Architecture
- **Character System**: Object-oriented design with Character class managing stats and state
- **Weapon System**: Separate Weapon class that modifies character attributes through composition
- **Stat Calculation**: Property-based dynamic stat calculation (power and speed modified by equipped weapons)
- **Pantheon Structure**: 16 characters organized across four pantheons - Santeria (Changó, Yemayá, Ochún, Obatalá), Vodun (Papa Legba, Baron Samedi, Maman Brigitte, Damballah), Maya (Kukulkan, Ixchel, Ah Puch, Chaac), and Inca (Inti, Mama Quilla, Viracocha, Illapa)

**Design Rationale**: The property decorator pattern for stats allows weapons to transparently modify character attributes without storing duplicate data. This makes the system extensible for future items or buffs.

### Combat Mechanics
- **Turn-based System**: Sequential combat with speed determining turn order
- **Damage Calculation**: Power stat offset by defense stat with random variation
- **Health Management**: Max health tracking with current health depletion
- **Weapon Bonuses**: Weapons modify both offensive power and combat speed
- **Quest System**: Victory grants quest completion; 50% chance to earn a weapon reward
- **Letter-based Selection**: Q/W/E/R (Santeria), A/S/D/F (Vodun), Z/X/C/V (Maya), T/G/H/B (Inca)

**Design Rationale**: Turn-based combat simplifies game state management and makes the game accessible to players of all skill levels. The speed-based turn order adds strategic depth to character and weapon selection. Letter-based selection ensures all 16 gods are easily accessible without numerical ambiguity.

### Code Organization
- **Single File Structure**: All game logic contained in main.py
- **Type Hints**: Optional typing for better code clarity and IDE support
- **Constants**: Color and dimension constants defined at module level

**Design Rationale**: For a game of this scope, a single-file structure keeps the codebase simple and easy to navigate. As the project grows, it may benefit from splitting into modules (characters.py, weapons.py, combat.py, rendering.py).

## External Dependencies

### Required Libraries
- **Pygame**: Core game engine for rendering, event handling, and game loop management
  - Handles screen display, graphics rendering, and frame timing
  - Manages keyboard/mouse input and game events

### Python Standard Library
- **sys**: System-specific parameters and functions (used for game exit)
- **random**: Random number generation for combat mechanics and procedural elements
- **typing**: Type hint support for better code documentation

**Note**: This is a standalone desktop game with no external API calls, database connections, or network features. All game state is managed in-memory during runtime.