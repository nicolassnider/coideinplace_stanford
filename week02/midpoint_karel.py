from karel.stanfordkarel import *

"""
Assignment
As an exercise in solving algorithmic problems, you will program to find the midpoint of 1st Street. Say Karel starts in the 5x5 world. Karel should end in the center of 1st row facing East.



Before:





After:





Note that the final configuration of the world should have only a single beeper at the midpoint of the 1st row. Along the way, Karel is allowed to place additional beepers wherever it wants to, but must pick them all up again before it finishes. Similarly, if Karel paints/colors any of the corners in the world, they must all be uncolored before Karel finishes.



In solving this problem, you may count on the following facts about the world:

Karel starts at bottom left corner of the world, facing east.

The initial state of the world includes no interior walls or beepers.

The world need not be square, but you may assume that it is at least as tall as it is wide.

If the width of the world is odd, Karel must put the beeper in the center square. If the width is even, Karel must drop a beeper on the left most of the two squares.



There are many different algorithms you can use to solve this problem so feel free to be creative!

You should design your program to run successfully in all possible worlds.
"""

def main():
    # loading the world with beepers
    beeps()

    # pick one beeper off in the rightmost corner
    # this is done to assist in the main engine when conditional beepers_present is run
    pick_beeper()

    # re-orient Karel back to the beginning facing west
    if front_is_blocked():
        turn_around()
    while front_is_clear():
        move()

    # the main engine, picking off beepers at the far ends
    while beepers_present():
        pick_beeper()
        turn_around()
        move()
        while beepers_present():
            move()
        if no_beepers_present():
            turn_around()
            move()
            turn_around()

    # final beeper drop off and exit to far east corner
    turn_around()
    put_beeper()
    #move_to_wall()
    while not_facing_east():
        turn_left()


def beeps():
    """Function for beeper fillup."""
    put_beeper()
    while front_is_clear():
        move()
        put_beeper()


def move_to_wall():
    """Function for moving to the corners."""
    while front_is_clear():
        move()

def turn_around():
    turn_left()
    turn_left()

if __name__ == '__main__':
    main()