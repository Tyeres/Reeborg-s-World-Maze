def turn_right():
    turn_left()
    turn_left()
    turn_left()


if not wall_on_right():
    while front_is_clear():
        move()
    while not wall_on_right():
        turn_left()

while not at_goal():
    if wall_on_right():
        if front_is_clear():
            move()
        else:
            turn_left()
    else:
        turn_right()
        move()
        if not wall_on_right():
            turn_right()
            move()