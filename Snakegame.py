import turtle
import time
import random
import os
import platform

# Cross-platform sound system setup
SYSTEM_OS = platform.system()

def play_game_over_sound():
    if SYSTEM_OS == "Windows":
        import winsound
        winsound.Beep(400, 200)
        winsound.Beep(300, 200)
        winsound.Beep(200, 400)
    elif SYSTEM_OS == "Darwin":  # macOS
        os.system("osascript -e 'beep 2'") 
    elif SYSTEM_OS == "Linux":
        print("\a\a\a", end="", flush=True)

# Game Configuration
DELAY = 0.1
SCORE = 0
HIGH_SCORE = 0

# Set up the screen
screen = turtle.Screen()
screen.title("Realistic Snake Game with a Tail")
screen.bgcolor("#1E281A")  # Dark mossy green background
screen.setup(width=600, height=600)
screen.tracer(0)

# ----------------- CUSTOM GRAPHICS -----------------

# 1. Register Realistic Apple Shape
apple_shape = turtle.Shape("compound")
apple_body = ((-10,10), (-14,6), (-14,-4), (-8,-10), (0,-6), (8,-10), (14,-4), (14,6), (10,10), (0,6))
apple_shape.addcomponent(apple_body, "#D32F2F", "#B71C1C")
apple_stem = ((0,6), (2,12), (4,12), (1,6))
apple_shape.addcomponent(apple_stem, "#5D4037")
apple_leaf = ((2,12), (8,15), (10,12), (4,10))
apple_shape.addcomponent(apple_leaf, "#2E7D32")
screen.register_shape("apple", apple_shape)

# 2. Register Snake Head Shape
head_shape = turtle.Shape("compound")
head_base = ((-10,12), (-12,4), (-12,-10), (-8,-12), (8,-12), (12,-10), (12,4), (10,12))
head_shape.addcomponent(head_base, "#2E7D32", "#1B5E20")
left_eye = ((-6,4), (-4,6), (-2,4), (-4,2))
head_shape.addcomponent(left_eye, "white")
left_pupil = ((-5,4), (-4,5), (-3,4), (-4,3))
head_shape.addcomponent(left_pupil, "black")
right_eye = ((2,4), (4,6), (6,4), (4,2))
head_shape.addcomponent(right_eye, "white")
right_pupil = ((3,4), (4,5), (5,4), (4,3))
head_shape.addcomponent(right_pupil, "black")
screen.register_shape("snake_head", head_shape)

# 3. Register Snake Body Shape (Scales)
body_shape = turtle.Shape("compound")
outer_ring = ((-9,9), (-10,0), (-9,-9), (0,-10), (9,-9), (10,0), (9,9), (0,10))
body_shape.addcomponent(outer_ring, "#388E3C", "#2E7D32")
inner_ring = ((-5,5), (-6,0), (-5,-5), (0,-6), (5,-5), (6,0), (5,5), (0,6))
body_shape.addcomponent(inner_ring, "#4CAF50")
screen.register_shape("snake_body", body_shape)

# 4. Register Pointed Snake Tail Shape 🐍
tail_shape = turtle.Shape("compound")
# Base of the tail connecting to body, narrowing to a sharp trailing tip at the back (-15)
tail_base = ((-8,10), (8,10), (6,2), (3,-6), (0,-16), (-3,-6), (-6,2))
tail_shape.addcomponent(tail_base, "#2E7D32", "#1B5E20")
tail_tip = ((-4,6), (4,6), (2,0), (0,-10), (-2,0))
tail_shape.addcomponent(tail_tip, "#388E3C")
screen.register_shape("snake_tail", tail_shape)

# ---------------------------------------------------

# Create Snake Head
head = turtle.Turtle()
head.speed(0)
head.shape("snake_head")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Create Apple
food = turtle.Turtle()
food.speed(0)
food.shape("apple")
food.penup()
food.goto(0, 100)

segments = []

# Score HUD
pen = turtle.Turtle()
pen.speed(0)
pen.color("#F5F5F5")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0  High Score: 0", align="center", font=("Arial", 20, "bold"))

# Movement Controls
def go_up():
    if head.direction != "down":
        head.direction = "up"
        head.setheading(90)

def go_down():
    if head.direction != "up":
        head.direction = "down"
        head.setheading(270)

def go_left():
    if head.direction != "right":
        head.direction = "left"
        head.setheading(180)

def go_right():
    if head.direction != "left":
        head.direction = "right"
        head.setheading(0)

def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    elif head.direction == "down":
        head.sety(head.ycor() - 20)
    elif head.direction == "left":
        head.setx(head.xcor() - 20)
    elif head.direction == "right":
        head.setx(head.xcor() + 20)

# Keyboard bindings
screen.listen()
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")

def reset_game():
    global SCORE
    play_game_over_sound()
    time.sleep(0.5)
    head.goto(0, 0)
    head.direction = "stop"
    head.setheading(0)
    
    for segment in segments:
        segment.goto(1000, 1000)
    segments.clear()
    
    SCORE = 0
    pen.clear()
    pen.write(f"Score: {SCORE}  High Score: {HIGH_SCORE}", align="center", font=("Arial", 20, "bold"))

# Main Loop
while True:
    screen.update()

    # Border Collisions
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        reset_game()

    # Eating the Apple
    if head.distance(food) < 20:
        food.goto(random.randint(-14, 14) * 20, random.randint(-14, 14) * 20)

        # Create a new segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("snake_body")
        new_segment.penup()
        segments.append(new_segment)

        SCORE += 1
        if SCORE > HIGH_SCORE:
            HIGH_SCORE = SCORE
        
        pen.clear()
        pen.write(f"Score: {SCORE}  High Score: {HIGH_SCORE}", align="center", font=("Arial", 20, "bold"))

    # Move body segments smoothly in reverse
    for index in range(len(segments) - 1, 0, -1):
        segments[index].goto(segments[index - 1].xcor(), segments[index - 1].ycor())
        segments[index].setheading(segments[index - 1].heading())

    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())
        segments[0].setheading(head.heading())

    # Dynamic Tail Management:
    # Forces the very last item in the list to look like a pointed tail, while keeping mid-body segments scaled.
    for i, segment in enumerate(segments):
        if i == len(segments) - 1:
            segment.shape("snake_tail")
        else:
            segment.shape("snake_body")

    move()

    # Self Collisions
    for segment in segments:
        if segment.distance(head) < 20:
            reset_game()

    time.sleep(DELAY)
