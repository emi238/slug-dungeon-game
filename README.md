# slug-dungeon-game
Slug Dungeon Game using object-oriented programming and the Apple Model-View-Controller (MVC) design pattern. 

How to Play:

SlugDungeon takes place on a 2D grid called a board, where each < row, col > position on the board
is represented by a tile. In the dungeon, there are also entities, which move around the board and
potentially attack other entities.

Each game consists of one player entity, and a number of slug entities. Entities have a health and
poison stat, and may optionally have an equipped weapon. An entity dies when their health is
reduced to 0. At the end of each turn, if an entity is poisoned (has a poison stat greater than 0) the
entity takes damage equal to its poison amount before its poison stat is reduced by 1. Each turn,
the player makes one move (either moving one square up, down, left, or right or remaining where
they are). 

All entities attack every turn, but slugs can only move every second turn.
Weapons have an effect and a range (depending on their type). Weapon’s effects can alter the health
and poison stats of the entities at positions within their range.
