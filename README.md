# comp120_assignment3
COMP120_versioncontrol

# Tic-Tac-Toe

## Group Members
- Ezekiel Klien I. Macagba
- Danniele Miranda Tagliacossi

## Game Description
A simple two-player Tic-Tac-Toe game developed using
Python and Tkinter with a black-and-white interface.

## Objective
Get three matching symbols in a horizontal, vertical,
or diagonal row before the other player.

## Game Rules
- Player X goes first.
- Players alternate placing X and O.
- Occupied squares cannot be selected again.
- Three matching symbols in a row wins the game.
- If the board is full without a winner, the game ends
  in a draw.

## How to Run
Make sure Python 3 and Tkinter are installed.

Run the following command:

    python3 main.py

## Controls
- Left mouse click: Place a symbol.
- Restart button: Start a new game.

## Main Classes
- Game: Manages the interface and gameplay.
- Board: Stores the board and checks winning conditions.
- Player: Abstract parent class for players.
- XPlayer: Draws the X symbol.
- OPlayer: Draws the O symbol.

## Object-Oriented Programming

### Encapsulation
The Board class protects its internal data using
the private __cells attribute.

### Inheritance
XPlayer and OPlayer inherit from the Player class.

### Polymorphism
XPlayer and OPlayer implement the same draw()
method differently to display their symbols.

### Abstraction
The Player class uses ABC and @abstractmethod
to define the required drawing behavior.

## Python Libraries
- tkinter
- abc

## Testing
- Application launch
- Player turn switching
- Horizontal, vertical and diagonal wins
- Draw detection
- Invalid move prevention
- Restart functionality

## Group Contributions
- Ezekiel: Initial game development and GitHub setup.
- [Teammate]: [Actual programming contribution]

## GitHub Repository
https://github.com/EzekielKlien0817/comp120_assignment3
