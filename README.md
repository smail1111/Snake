# Snake

Using pygame, I will make the game 'Snake.'

I will add different configurations that can be enabled by pressing number keys.

## How To Run

1. Clone Repository

`gh repo clone smail1111/Snake`

2. Run `main.py`

`python3 main.py`
* This game will work on `python 3.14`, but `pygame` as a whole does not support `python` versions after 3.13.

## Game Info

1. Controls

Start Game -> Enter

Move Around -> Arrow Keys

2. Modes

Normal Mode - Regular Snake. If you collect a fruit you will increase in length and a new fruit will spawn.
You will lose if the head of your snake overlaps any other segment of your snake or if the head of your snake is offscreen.

Box Mode - Activate by pressing 1 - A box and a hole will spawn instead of fruits. You must push the box with the head of your snake until it overlaps the hole, spawning a fruit.

Wall Mode - Activate by pressing 2 - Every time the screen is refreshed a wall will be spawned as well. If your head overlaps a wall, you lose.

Crumble Mode - Activate by pressing 3 - Every time you collect a fruit, walls will be spawned overlapping every segment of your snake except your head.

Portal Mode - Activate by pressing 4 - You will be teleported to a random other fruit on screen if there is another fruit on screen after collecting a fruit.

Mine Mode - Activate by pressing 5 - Every time the screen is refreshed a mine will be spawned as well. 
The mine will activate if the head of your snake overlaps the mine.
If the head of your snake overlaps the mine when the mine's timer reaches 0, you lose.

Looping - Activate by pressing 6 - You will loop around to the other side of the screen instead of losing when the head of your snake is offscreen.

## Notes

You can activate multiple modes at once.

You can change the values set in `constants.py` if you want to mess around with the game.
