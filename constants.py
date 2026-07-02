SNAKE_COLOR = "green"
FRUIT_SPAWN_AMOUNT = 2

BOX_MODE = False # Spawn boxes that need to be placed in holes to spawn fruits.

WALL_MODE = False # Spawn walls whenever the screen is refreshed.
WALL_SPAWN_AMOUNT = 1

CRUMBLE_MODE = False # Spawn walls corresponding to the Snakes's non-head segments whenever a fruit is collected.

PORTAL_MODE = True # Snake head will be teleported to a random other fruit after collectiong a fruit.

MINE_MODE = True # Spawn mines that activate whenever the Snake head overlaps with them and explode whenever their timer reaches 0.
MINE_TIMER = 4
MINE_SIZE = 3
MINE_SPAWN_AMOUNT = 1

LOOPING = False # The player will loop around the screen instead of losing if the Snake's head is beyond the screen.

GRID_SIZE = 16
GAME_SPEED = 16