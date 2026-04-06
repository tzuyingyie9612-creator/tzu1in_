"""
File: PotholeFilling.py
Name: tzu1in_
--------------------------
This program demonstrates how Karel fills multiple potholes
by using decomposition.

In this program, we will guide Karel to fix three potholes
on the road. Instead of writing all the commands in one place,
we will practice breaking a big task into smaller, reusable
functions to make the program clearer and easier to manage.
"""

from karel.stanfordkarel import *


def main():
    """TODO: 葉姿瑩"""
    for i in range(3):
        gin()
        p99()
        out()
def gin():
    move()
    right()
    move()
def out():
    turn_left()
    turn_left()
    move()
    right()
    move()
def right():
    turn_left()
    turn_left()
    turn_left()
def p99():
    for i in range(99):
        put_beeper()


# ----- DO NOT EDIT CODE BELOW THIS LINE ----- #
if __name__ == '__main__':
    execute_karel_task(main)
