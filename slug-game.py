import tkinter as tk
from tkinter import messagebox, filedialog
from typing import Callable, Optional

from support import *

#Constants
DAMAGE = "damage"
HEALING = "healing"
POISON = "poison"
WEAPON = "Weapon"
ENTITY = "Entity"
PLAYER = "Player"
SLUG = "Slug"
NICE_SLUG = "NiceSlug"
ANGRY_SLUG = "AngrySlug"
SCARED_SLUG = "ScaredSlug"
WEAPON_NAME = "AbstractWeapon"
POISON_DART_NAME = "PoisonDart"
POISON_SWORD_NAME= "PoisonSword"
HEALING_NAME= "HealingRock"

#4.1.1
class Weapon:
    """Abstract class from which all instantiated types of weapon inherit."""    
    def __init__(self):
        """Constructor for all weapons."""
        self._name = WEAPON_NAME
        self._symbol = WEAPON_SYMBOL
        self._effect = {}
        self._range = 0
        self._class_name = self.__class__.__name__
        
    def get_name(self) :
        """Returns the name of the weapon."""
        return self._name

    def get_symbol(self):
        """Returns the symbol of the weapon."""
        return self._symbol
    
    def get_effect(self) -> dict[str, int]:
        """Returns a dictionary representing the weapon's effects."""
        return self._effect

    def get_targets(self, position: Position) -> list[Position]:
        """Finds positions that the weapon can attack within its range.

           Parameters:
               position: list of all positions avaliable in the range of the
                         selected weapon.
           Returns:
               A list of all positions avaliable in the range of the
               selected weapon.                  
        """
        row, col = position
        range_num = self._range
        target_positions = []

        #Up and Down Positions
        for row_moves in range(1, range_num+1):
            target_positions.append((row - row_moves, col))
            target_positions.append((row + row_moves, col))

        #Left and Right Positions
        for col_moves in range(1, range_num+1):
            target_positions.append((row, col-col_moves))
            target_positions.append((row, col+col_moves))
    
        return target_positions

    #Helper method
    def get_range(self) -> int:
        """Returns number of tiles from position up, down, left and right."""
        return self._range
                    
    def  __str__(self) -> str:
        """Returns the name of the weapon."""
        return f"{self._name}"

    def __repr__(self) -> str:
        """Returns a string to constract a new instance identical to self."""
        return f"{self._class_name}()"

#4.1.2
class PoisonDart(Weapon):
    """PoisonDart class which inherits from abstract class Weapon."""    
    def __init__(self):
        """Constructor for PoisonDart."""
        super().__init__()
        self._name = POISON_DART_NAME
        self._symbol = POISON_DART_SYMBOL
        self._effect = {POISON: 2}
        self._range = 2

#4.1.3
class PoisonSword(Weapon):
    """PoisonSword class which inherits from abstract class Weapon."""    
    def __init__(self):
        """Constructor for PoisonSword."""
        super().__init__()
        self._name = POISON_SWORD_NAME
        self._symbol = POISON_SWORD_SYMBOL
        self._effect = {DAMAGE: 2, POISON: 1}
        self._range = 1

#4.1.4
class HealingRock(Weapon):
    """HealingRock class which inherits from abstract class Weapon."""    
    def __init__(self):
        """Constructor for HealingRock."""
        super().__init__()
        self._name = HEALING_NAME
        self._symbol = HEALING_ROCK_SYMBOL
        self._effect = {HEALING: 2}
        self._range = 2

#4.1.5
class Tile():
    """Class representing individual tile positions in the dungeon."""
    def __init__(self, symbol: str, is_blocking: bool) -> None:
        """Constructs a new tile with symbol and blocking status.

           Parameters:
               symbol: A single charecter representing the selected symbol
                       of a slug, player, weapon or tile.
               is_blocking: True or False boolean
                            to check whether the tile is blocked or not. 
        """
        self._symbol = symbol
        self._isblocking = is_blocking
        self._weapon = None

    def is_blocking(self) -> bool:
        """Returns True if tile is blocking, False otherwise."""
        if not self._isblocking:
            return False
        return True

    def get_weapon(self) -> Optional[Weapon]:
        """Returns the weapon that is present on tile, otherwise return None."""
        return self._weapon
    
    def set_weapon(self, weapon: Weapon) -> None:
        """Sets weapon on tile, overwrites any existing weapon.

           Parameter:
               weapon: The selecte weapon to set on the Tile.  
        """
        self._weapon = weapon

    def remove_weapon(self) -> None:
        """Removes the present weapon in tile."""
        self._weapon = None

    def __str__(self) -> str:
        "Returns the symbol associated with the tile."""
        return self._symbol
        
    def __repr__(self) -> str:
        """Returns a string to constract a new instance identical to self."""
        return f"Tile('{self._symbol}', {self._isblocking})"

#4.1.6
def create_tile(symbol: str) -> Tile:
    """Constructs and returns an instance of Tile based on the given string.

       Parameters:
           symbol: A single charecter representing the selected symbol:
                   wall, floor, goal or a weapon tile.
       Returns:
           If tile is blocking or not blocking and the assigned tile type.
    """
    if symbol == WALL_TILE:
        return Tile(symbol, True)
    elif symbol == FLOOR_TILE:
        return Tile(symbol, False)
    elif symbol == GOAL_TILE:
        return Tile(symbol, False)
    elif symbol in [POISON_DART_SYMBOL, POISON_SWORD_SYMBOL, \
                    HEALING_ROCK_SYMBOL]:
        tile = Tile(FLOOR_TILE, False)
        
        if symbol == POISON_DART_SYMBOL:
            tile.set_weapon(PoisonDart())
        elif symbol == POISON_SWORD_SYMBOL:
            tile.set_weapon(PoisonSword())
        elif symbol == HEALING_ROCK_SYMBOL:
            tile.set_weapon(HealingRock())
        return tile
    else:
        return Tile(" ", False)

#4.1.7
class Entity:
    """Abstract class from which all instantiated types of entity inherit."""
    def __init__(self, max_health: int) -> None:
        """Constructs a new entity with maxiumum health."""
        self._max_health = max_health
        self._health = max_health
        self._poison = 0
        self._weapon = None
        self._symbol = ENTITY_SYMBOL
        self._name = ENTITY
        self._class_name = self.__class__.__name__

    def get_symbol(self) -> str:
        """Returns the symbol associated with this entity."""
        return self._symbol

    def get_name(self) -> str:
        """Returns the name associated with this entity."""
        return self._name
        
    def get_health(self) -> str:
        """Returns the entity's current health stat."""
        return self._health

    def get_poison(self) -> str:
        """Returns the entity's current poison stat."""
        return self._poison

    def get_weapon(self) -> Optional[Weapon]:
        """Returns the weapon currently held by the entity, or None at all."""
        return self._weapon

    def equip(self, weapon: Weapon) -> None:
        """Sets the entity's weapon to weapon, overwritting any existing
           weapons.

           Parameters:
               weapon: Current weapon held on Tile.
        """
        self._weapon = weapon

    def get_weapon_targets(self, position: Position) -> list[Position]:
        """Finds the target tiles to attack based on the weapon range.

           Parameters:
                position: Current position of the weapon.

           Returns:
               The positions the entity can attack with its weapon
               from the given position. Returns Empty if entity has no weapon.
        """
        if not self._weapon:
            return []

        weapon_range = self._weapon.get_range()
        
        row, col = position
        range_num = weapon_range
        weapon_attack_positions = []

        #Up and Down Positions
        for row_moves in range(1, range_num+1):
            weapon_attack_positions.append((row - row_moves, col))
            weapon_attack_positions.append((row + row_moves, col))

        #Left and Right Positions
        for col_moves in range(1, range_num+1):
            weapon_attack_positions.append((row, col-col_moves))
            weapon_attack_positions.append((row, col+col_moves))
    
        return weapon_attack_positions

    def get_weapon_effect(self) -> dict[str, int]:
        """Returns the effect of the entity's weapon. If there is no weapon,
            it returns empty dictionary.
        """
        if not self._weapon:
            return {}
        
        return self._weapon.get_effect()

    def apply_effects(self, effects: dict[str, int]) -> None:
        """Applies each effect in the effects dictionary to the entity.

           Parameters:
               effects: A dictionary outlining each type of effect from
                        weapon and it's respective magnitude. 
           Precondition:
               Does not handle reducing of poison stat. 
        """
        damage = effects.get(DAMAGE, 0)
        healing = effects.get(HEALING, 0)
        poison = effects.get(POISON, 0)

        self._poison += poison

        self._health = self._health + healing - damage

        if self._health > self._max_health: 
            self._health = self._max_health
        elif self._health < 0:
            self._health = 0
    
    def apply_poison(self) -> None:
        """Reduces the entity's health by its poison amount and
            decrements the poison stat (capping at health 0).
        """
        deduct_poison = self.get_poison()

        if self._poison > 0:
            self._health = self._health - deduct_poison
            self._poison -= 1

        if self._health < 0:
            self._health = 0

    def is_alive(self) -> bool:
        """Returns True if entity is alive, False otherwise.
        """
        if self._health <= 0:
            return False
        return True      

    def __str__(self) -> str:
        """Returns the name of the entity."""
        return f"{self._name}"

    def __repr__(self) -> str:
        """Returns a string to constract a new instance identical to self."""
        return f"{self._class_name}({self._max_health})"
    
#4.1.8
class Player(Entity):
    """Player class which inherits from abstract class Entity.""" 
    def __init__(self, max_health) -> None:
        """Constructor of Player"""
        super().__init__(max_health)
        self._symbol = PLAYER_SYMBOL
        self._name = PLAYER

#4.1.9
class Slug(Entity):
    """Slug class is an abstract class which inherits from superclass
        Entity and from which all instantiated types of slugs inherit."""
    def __init__(self, max_health) -> None:
        """Constructor for Slugs."""
        super().__init__(max_health)
        self._symbol = SLUG_SYMBOL
        self._name = SLUG
        self._can_move = True

    def __str__(self) -> str:
        """Returns the name of the entity."""
        return f"{self._name}"

    def __repr__(self) -> str:
        """Returns a string to constract a new instance identical to self."""
        return f"Slug({self._max_health})"

    def choose_move(self, candidates: list[Position], \
                    current_position: Position, \
                    player_position: Position) -> Position:
        """Abstract Slug class that raises an NotImplementedError

           Parameters:
               candidates: List of avaliable positons to move
               current_position: Current position of the Slug  
               player_position: Current position of the player

           Returns:
               The position the slug should move to, assuming the slug can move.
        """
        raise NotImplementedError(
            "Slug subclasses must implement a choose_move method.")
    
    def can_move(self) -> bool:
        """Returns True if the slug can move on this turn and False otherwise.
        """
        return self._can_move
    
    def end_turn(self) -> None:
        """Registers that the slug has completed another turn."""
        self._can_move = not self._can_move

#4.1.10
class NiceSlug(Slug):
    """NiceSlug class which inherits from abstract class Slug and superclass
        Entity.""" 
    def __init__(self) -> None:
        """Constructor for NiceSlug."""
        self._name = NICE_SLUG
        self._symbol = NICE_SLUG_SYMBOL
        self._max_health = 10
        self._health = self._max_health
        self._poison = 0
        self._weapon = HealingRock()
        self._can_move = True

    def __repr__(self) -> str:
        """Returns a string to constract a new instance identical to self."""
        return f"NiceSlug()"
    
    def choose_move(self, candidates: list[Position], \
                    current_position: Position, \
                    player_position: Position) -> Position:
        """Chooses the selected move of NiceSlug based on its behaviour. 

           Parameters:
               candidates: List of avaliable positons to move
               current_position: Current position of the Slug  
               player_position: Current position of the player

           Returns:
               The position the slug should move to, assuming the slug can move.
        """
        return current_position 

#4.1.11
class AngrySlug(Slug):
    """AngrySlug class which inherits from abstract class Slug and superclass
    Entity."""
    def __init__(self) -> None:
        """Constructor for AngrySlug"""
        self._name = ANGRY_SLUG
        self._symbol = ANGRY_SLUG_SYMBOL
        self._max_health = 5
        self._health = self._max_health
        self._poison = 0
        self._weapon = PoisonSword()
        self._can_move = True

    def __repr__(self) -> str:
        """Returns a string to constract a new instance identical to self."""
        return f"AngrySlug()"
    
    def choose_move(self, candidates: list[Position], \
                    current_position: Position, \
                    player_position: Position) -> Position:
        """Chooses the selected move of AngrySlug based on its behaviour. 

           Parameters:
               candidates: List of avaliable positons to move
               current_position: Current position of the Slug  
               player_position: Current position of the player

           Returns:
               The position the slug should move to, assuming the slug can move.
        """
        closest_position = current_position
        min_distance = float('inf')

        if candidates == []:
            return current_position

        candidates = sorted(candidates)

        for position in candidates:
            row, col = position
            p_row, p_col = player_position
            euclidean_distance = ((row - p_row)**2 + (col - p_col)**2)**(1/2)
        
            if euclidean_distance < min_distance:
                min_distance = euclidean_distance
                closest_position = position

            elif euclidean_distance == min_distance:
                if position < closest_position:
                    closest_position = position
        return closest_position

#4.1.12
class ScaredSlug(Slug):
    """ScaredSlug class which inherits from abstract class Slug and superclass
       Entity."""
    def __init__(self) -> None:
        """Constructor for ScaredSlug."""
        self._name = SCARED_SLUG
        self._symbol = SCARED_SLUG_SYMBOL
        self._max_health = 3
        self._health = self._max_health
        self._poison = 0
        self._weapon = PoisonDart()
        self._can_move = True

    def __repr__(self) -> str:
        """Returns a string to constract a new instance identical to self."""
        return f"ScaredSlug()"
    
    def choose_move(self, candidates: list[Position], \
                    current_position: Position, \
                    player_position: Position) -> Position:
        """Chooses the selected move of ScaredSlug based on its behaviour. 

           Parameters:
               candidates: List of avaliable positons to move
               current_position: Current position of the Slug  
               player_position: Current position of the player

           Returns:
               The position the slug should move to, assuming the slug can move.
        """
        furthest_position = current_position
        max_distance = 0

        if candidates == []:
            return current_position

        candidates = sorted(candidates)

        for position in candidates:
            row, col = position
            p_row, p_col = player_position
            euclidean_distance = ((row - p_row)**2 + (col - p_col)**2)**(1/2)
        
            if euclidean_distance > max_distance:
                max_distance = euclidean_distance
                furthest_position = position

            elif euclidean_distance == max_distance:
                if position > furthest_position:
                    furthest_position = position 
        return furthest_position
    
#4.1.13
class SlugDungeonModel():
    """Models the logical state of a game of SlugDungeon."""
    def __init__(self, tiles: list[list[Tile]], \
                 slugs: dict[Position, Slug], \
                 player: Player, player_position: Position) -> None:
        """Initializes a new SlugDungeonModel().

           Parameters:
               tiles: lists of Tile instances where each internal list
                      represents a row.
               slugs: dictionary mapping slug positions
               player: player instance
               player_position: player's starting position
        """
        self._tiles = tiles
        self._slugs = slugs
        self._player = player
        self._player_position = player_position
        self._old_player_position = self._player_position
        
    def get_tiles(self) -> list[list[Tile]]:
        """Returns the tiles for this game in the same format provided
        to __init__."""
        return self._tiles

    def get_slugs(self) -> dict[Position, Slug]:
        """Returns a dictionary mapping slug positions to the Slug instances
        at those positions.
        """
        return self._slugs

    def get_player(self) -> Player:
        """Returns the player instance."""
        return self._player

    def get_player_position(self) -> Position:
        """Returns the player’s current position."""
        return self._player_position

    def get_tile(self, position: Position) -> Tile:
        """Gets the tile at point of game.

           Parameters:
               position: Current position of Tile.

           Returns:
               The tile at the given position.
        """
        row, col = position
        return self._tiles[row][col]

    def get_dimensions(self) -> tuple[int, int]:
        """Returns the dimensions of the board as (#rows, #columns)."""
        row = len(self._tiles)
        col = len(self._tiles[0])
        return row, col 

    def get_valid_slug_positions(self, slug: Slug) -> list[Position]:
        """Finds avaliable and valid positions for slug to move.

           Parameters:
               slug: Selected slug at point of time.
               
           Returns:
               List of valid positions that slug can move.
        """
        if not slug.can_move():
            return []

        if slug is None:
            return []

        current_position = None

        valid_positions = []

        for position, selected_slug in self._slugs.items():
            if selected_slug == slug:
                current_position = position
                valid_positions.append(current_position)

        rows, cols = self.get_dimensions()
        row, col = current_position

        possible_positions = [current_position,       
            (row - 1, col),  # Up
            (row + 1, col),  # Down
            (row, col - 1),  # Left
            (row, col + 1)   # Right
        ]

        for row, col in possible_positions:
            tile = self.get_tile((row, col))
            if not tile.is_blocking() and (row, col) not in self._slugs and \
               (row, col) != self._player_position:
                valid_positions.append((row, col))
        return valid_positions
        
    def perform_attack(self, entity: Entity, position: Position) -> None:
        """Allows the entity to attack from current position.

           Parameters:
               entity: Current selected Entity.
               position: Current position of selected Entity.
        """
        weapon = entity.get_weapon()

        if not weapon:
            return
        
        effects = weapon.get_effect()
        target_positions = weapon.get_targets(position)

        for targetpos in target_positions:
            
            #Check if entity is a player:
            if entity == self._player:
                if targetpos in self._slugs:
                    attacked_entity = self._slugs[targetpos]
                    attacked_entity.apply_effects(effects)
                
            #Check if entity is a slug:
            else:
                if targetpos == self._player_position:
                    attacked_entity = self._player
                    attacked_entity.apply_effects(effects)
    
    def end_turn(self) -> None:
        """Apply player poison, apply slug poison, move slug position and
           allow remaining slugs to move and perform attack.
        """
        #Apply poison damage to the player
        self._player.apply_poison()

        #Apply posion damage to the slug and remove slugs
        removed_slugs = []
        for position, slug in self._slugs.items():
            slug.apply_poison()
            if slug.get_health() <= 0:
                removed_slugs.append(position)
                old_slug_weapon = slug.get_weapon()
                died_tile = self.get_tile(position)
                died_tile.set_weapon(old_slug_weapon)

        remaining_slugs = {}
        for pos, slug in self._slugs.items():
            if pos not in removed_slugs:
                remaining_slugs[pos] = slug
                
        self._slugs = remaining_slugs

        #Move remaining slugs
        player_position = self._old_player_position
        new_position_slugs = {}

        current_positions = self._slugs.copy()

        for position, slug in current_positions.items():
            valid_pos = self.get_valid_slug_positions(slug)
            
            if valid_pos:
                selected_pos = slug.choose_move(valid_pos, position, \
                                                player_position)
                if selected_pos != position:
                    self._slugs.pop(position)
                    self._slugs[selected_pos] = slug 
                new_position_slugs[selected_pos] = slug

            else:
                new_position_slugs[position] = slug       

        self._slugs = new_position_slugs

        #Perform attack from remaining slugs
        for position, slug in self._slugs.items():
            self.perform_attack(slug, position)

        #End turn for slugs
        for slug in self._slugs.values():
            slug.end_turn()
                 
                        
    def handle_player_move(self, position_delta: Position) -> None:
        """Moves player by displacement to the current position given move is
           valid. If the tile contains a weapon, the player equips weapon.

           Parameters:
               position_delta: The displacement of entity movement based on
                               (row, col). 
        """
        self._old_player_position = self.get_player_position()

        current_pos = self.get_player_position()

        chosen_pos = (current_pos[0] + position_delta[0], \
                            current_pos[1] + position_delta[1])
        
        rows, cols = self.get_dimensions()
        chosen_tile = self.get_tile(chosen_pos)
        
        if chosen_tile.is_blocking() or chosen_pos in self._slugs:
            return
        
        #If player remains at same spot
        if position_delta == (0, 0):
            self.perform_attack(self._player, chosen_pos)
            self.end_turn()
            return

        #Player picks up weapon and equip
        self._player_position = chosen_pos

        exists_weapon = chosen_tile.get_weapon()
        if exists_weapon:
            self._player.equip(exists_weapon)
            chosen_tile.remove_weapon()

        self.perform_attack(self._player, chosen_pos)
        self.end_turn()
        
    def has_won(self) -> bool:
        """Returns True if the player has won the game by killing all slugs and
           reached goal tile. False otherwise."""
        
        for slug in self._slugs.values():
            if slug.get_health() > 0:
                return False

        player_position = self.get_player_position()
        current_tile = self.get_tile(player_position)
        return str(current_tile) == GOAL_TILE

    def has_lost(self) -> bool:
        """Returns True if the player has lost the by dying. False otherwise."""
        return self._player.is_alive() == False

#4.1.14
def load_level(filename: str) -> SlugDungeonModel:
    """Function that reads the file at the given filename and initalizes and
       returns the corresponding SlugDungeonModel instance.

       Parameters:
           filename: Selected filename ontaining board instructions.
           
       Returns:
           The SlugDungeonModel class and parameters.
    """
    with open(filename, 'r') as file:
        lines = file.readlines()

    max_health = int(lines[0].strip())
   
    board = []
    for line in lines[1:]:
        board.append(line.strip())

    tiles = []
    for row in board:
        row_list = []
        for cell in row:
            row_list.append(cell)
        tiles.append(row_list)

    slugs = {}
    player = Player(max_health)
    player_position = None

    for row_index, row in enumerate(tiles):
        for col_index, cell in enumerate(row):
            if cell == NICE_SLUG_SYMBOL:
                slugs[(row_index, col_index)] = NiceSlug()
                tiles[row_index][col_index] = create_tile(cell)
            elif cell == ANGRY_SLUG_SYMBOL:
                slugs[(row_index, col_index)] = AngrySlug()
                tiles[row_index][col_index] = create_tile(cell)
            elif cell == SCARED_SLUG_SYMBOL:
                slugs[(row_index, col_index)] = ScaredSlug()
                tiles[row_index][col_index] = create_tile(cell)
            elif cell == PLAYER_SYMBOL:
                player_position = (row_index, col_index)
                tiles[row_index][col_index] = create_tile(cell)
            else:
                tiles[row_index][col_index] = create_tile(cell)

    return SlugDungeonModel(tiles, slugs, player, player_position)

#4.2 GUI Component
#4.2.1 VIEW
class DungeonMap(AbstractGrid):
    """DungeonMap inherits from the AbstractGrid Class. It is a view
       that displays the dungeon.
    """
    def __init__(self, master, dimensions, size, **kwargs):
        """Initialize the dungeon map display.

           Parameters:
               master: The tkinter root widget
               dimensions: Grid dimensions (row, col)
               size: Display size in pixels (width, height)       
        """
        super().__init__(master, dimensions, size, **kwargs)

    def redraw(self, tiles: list[list[Tile]], \
               player_position: Position, slugs: dict[Position, Slug]) -> None:
        """Redraws the dungeon map with updated game state.

           Parameters:
               tiles: Dictionary mapping tile position and types.
               player_position: row and col position of player.
               slugs: Dictionary of position and slugs.
        """
        self.clear()

        #Draw grid and tiles
        for row in range(len(tiles)):
            for col in range(len(tiles[0])):
                position = (row, col)
                grids = self.get_bbox(position)
                tile = tiles[row][col]           
            
                #Color Blocking Tiles
                if tile.is_blocking() and tile._symbol == WALL_TILE:
                    self.create_rectangle(*grids, fill=WALL_COLOUR)
                    
                #Place Weapon Symbol on tiles
                if not tile.is_blocking() and tile._symbol == FLOOR_TILE:
                    self.create_rectangle(*grids, fill=FLOOR_COLOUR)

                    if tile.get_weapon():
                        rows, cols = self.get_midpoint(position)
                        self.create_text(rows, cols, \
                                         text=f"{tile.get_weapon().get_symbol()}", font=REGULAR_FONT)

                #Color Goal Tile
                if tile._symbol == GOAL_TILE:
                    self.create_rectangle(*grids, fill=GOAL_COLOUR)
                    
        #Place players
        if player_position:
            grids = self.get_bbox(player_position)
            self.create_rectangle(*grids, fill=FLOOR_COLOUR)
        
            row, col = self.get_midpoint((player_position[0], player_position[1]))
            row_radius = self.get_cell_size()[0] // 2
            col_radius = self.get_cell_size()[1] // 2
            
            # Draw Player circle
            self.create_oval(row-row_radius, col-col_radius, row+row_radius, \
                             col+col_radius,
                           fill=PLAYER_COLOUR)
            self.create_text(row, col, text=PLAYER, font=REGULAR_FONT)
            
        #Place slugs
        for pos, slug in slugs.items():
            grids = self.get_bbox(pos)
            self.create_rectangle(*grids, fill=FLOOR_COLOUR)
        
            row, col = self.get_midpoint((pos[0], pos[1]))
            row_radius = self.get_cell_size()[0] // 2
            col_radius = self.get_cell_size()[1] // 2
            
            # Draw slug circle
            self.create_oval(row-row_radius, col-col_radius, row+row_radius, \
                             col+col_radius, 
                           fill=SLUG_COLOUR)
            
            slug_name = str(slug)
            result = []
            for index, char in enumerate(slug_name):
                if index > 0 and char.isupper():
                    result.append('\n') 
                result.append(char)
            slug_name = ''.join(result)
            self.create_text(row, col, text=f"{slug_name}", font=REGULAR_FONT)

#4.2.2
class DungeonInfo(AbstractGrid):
    """DungeonInfo inherits from the AbstractGrid class. It is a view that
       displays information about a set of entities. 
    """
    def __init__(self, master, dimensions, size, **kwargs):
        """View component that displays information about a set of entities

           Parameters: 
               master: The Tkinter root widget
               dimensions: Grid dimensions (row, col)
               size: Display size in pixels (width, height)
        """
        super().__init__(master, dimensions, size, **kwargs)
        
    def redraw(self, entities: dict[Position, Entity]) -> None:
        """Clears and redraws information of the given entities.

           Parameters:
               entities: A dictionary outlining the position of the
                         entity as the key and Entity instance as the value. 
        """
        self.clear()

        row = 0

        title_font = TITLE_FONT
        regular_font = REGULAR_FONT
    
        #Header of Info Bar
        self.annotate_position([row, 0], "Name", title_font)
        self.annotate_position([row, 1], "Position", title_font)
        self.annotate_position([row, 2], "Weapon", title_font)
        self.annotate_position([row, 3], "Health", title_font)
        self.annotate_position([row, 4], "Poison", title_font)
        
        #Variables in Info Bar
        row = 1
        
        for pos in entities:
            self.annotate_position([row, 0], entities[pos].get_name(),
                                   font=REGULAR_FONT)
            self.annotate_position([row, 1], str(pos), regular_font)
            weapon = entities[pos].get_weapon()
            if not weapon:
                weapon_display = "None"
            else:
                weapon_display = entities[pos].get_weapon()

            self.annotate_position([row, 2], weapon_display,
                                   regular_font)
            self.annotate_position([row, 3], str(entities[pos].get_health()),
                                   regular_font)
            self.annotate_position([row, 4], str(entities[pos].get_poison()),
                                   regular_font)
            row += 1

#4.2.3
class ButtonPanel(tk.Frame):
    """ButtonPanel Inherits from tk.Frame and contains two buttons:
       one to load a new game and the other to quit game.
    """
    def __init__(self, root, on_load, on_quit):
        """Constructor for the Button Panel.

           Parameters:
               root: Main window of GUI.
               on_load: Function to load a new game.
               on_quit: Function to quit game. 
        """
        super().__init__(root)
            
        onload_button = tk.Button(self, text="Load Game", command=on_load)
        onload_button.pack(side=tk.LEFT, expand=tk.TRUE)

        onquit_button = tk.Button(self, text="Quit", command=on_quit)
        onquit_button.pack(side=tk.RIGHT, expand=tk.TRUE)
    
#4.3 CONTROLLER
class SlugDungeon():
    """SlugDungeon class is a controller to create and maintain instances,
       handle events and communicate between the model and view class. 
    """
    def __init__(self, root, filename) -> None:
        """Constructor for the SlugDungeon Model.

           Parameters:
               root: Main window of GUI.
               filename: Filename based on selected level. 
        """
        self._root = root
        self._filename = filename
        self._model = load_level(filename)
        self._root.title("Slug Dungeon")
        
        #Game frame
        self._game_frame = tk.Frame(root)
        self._game_frame.pack(side=tk.TOP)
        
        #DungeonMap
        dimensions = self._model.get_dimensions()
        self._dungeonmap = DungeonMap(self._game_frame, dimensions, \
                                      (DUNGEON_MAP_SIZE))
        self._dungeonmap.pack(side=tk.LEFT)
        
        #Info Bar for Slugs
        self._slug_infoview = DungeonInfo(self._game_frame, (7, 5), \
                                          (SLUG_INFO_SIZE))
        self._slug_infoview.pack(side=tk.RIGHT, expand=tk.TRUE, fill=tk.X)

        #Info Bar for Player
        self._player_infoview = DungeonInfo(root, (2, 5), (PLAYER_INFO_SIZE))
        self._player_infoview.pack(side=tk.TOP)

        #Buttons
        self._buttonview = ButtonPanel(root, self.load_level, self.on_quit)
        self._buttonview.pack(side=tk.TOP, fill=tk.X, pady=10)
        
        root.bind("<KeyPress>", self.handle_key_press)

        self.redraw()
        
    def redraw(self) -> None:
        """Redraws the Info Panel and DungeonMap functions within each
           respective classes.
        """
        #Info Panel Redraw
        self._slug_infoview.redraw(self._model.get_slugs())
        player_entity = {self._model.get_player_position(): \
                         self._model.get_player()}
        self._player_infoview.redraw(player_entity)
        
        #DungeonMap Redraw
        tiles = self._model.get_tiles()
        player_position = self._model.get_player_position()
        slugs = self._model.get_slugs()
        self._dungeonmap.redraw(tiles, player_position, slugs)
        
    def handle_key_press(self, event: tk.Event) -> None:
        """Handles a single keypress event from the user: up, down,
           left and right. Checks dynamically whether movement
           causes player to lose or win to display messagebox. 

           Parameter:
               event: The Thinker instance.
        """        
        valid_keypress = ['a', 'w', 's', 'd', 'space']

        key = event.keysym.lower()
        
        if key not in valid_keypress:
            return

        if key == 'a':
            position_delta = POSITION_DELTAS[1]
        elif key == 'w':
            position_delta = POSITION_DELTAS[3]
        elif key == 's':
            position_delta = POSITION_DELTAS[2]
        elif key == 'd':
            position_delta = POSITION_DELTAS[0]
        elif key == 'space':
            position_delta = (0, 0)

        self._model.handle_player_move(position_delta)

        self.redraw()

        self._root.update_idletasks()

        #Check to see if movement caused player to lose or win:
        if self._model.has_won() or self._model.has_lost():
            if self._model.has_won():
                title = WIN_TITLE
                message = WIN_MESSAGE
            else: 
                title = LOSE_TITLE
                message = LOSE_MESSAGE
                
            message = messagebox.askyesno(title=title, message=message)

            if message:
                self.on_load() 
            else: 
                self.on_quit()
            return
                         
    def load_level(self) -> None:
        """Prompts the user to select a file to load. 
        """
        load_game_file = filedialog.askopenfilename()
        self._model = load_level(load_game_file)
        dimensions = self._model.get_dimensions()
        self._dungeonmap.set_dimensions(dimensions)
        self.redraw()

    def on_quit(self) -> None:
        """Quits the program gracefully."""
        self._root.destroy()

    def on_load(self) -> None:
        """Loads same level when selected."""
        self._model = load_level(self._filename)
        dimensions = self._model.get_dimensions()
        self._dungeonmap.set_dimensions(dimensions)
        self.redraw()
        
#4.4
def play_game(root: tk.Tk, file_path: str) -> None:
    """Constructs the controller instance and ensures the root window stays
       open.

       Parameters:
           root: Main window of GUI. 
           file_path: file path of selected level file and board.
    """
    controller = SlugDungeon(root, file_path)
    root.mainloop()

#4.5 
def main() -> None:
    """Main function simulates the play_game function."""
    root = tk.Tk()
    play_game(root, 'levels/level2.txt')
  
if __name__ == "__main__":
    main()
