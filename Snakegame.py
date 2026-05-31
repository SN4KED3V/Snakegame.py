import turtle
import random
import time
import winsound  # built-in on Windows for death sound

# --- Constants ---
CELL  = 20
COLS  = 20
ROWS  = 16
W     = COLS * CELL
H     = ROWS * CELL
DELAY = 0.13

UP    = (0,  1)
DOWN  = (0, -1)
LEFT  = (-1, 0)
RIGHT = (1,  0)

# --- Death sound (Windows built-in, no install needed) ---
def play_death_sound():
    try:
        for freq, dur in [(520, 150), (360, 150), (200, 250)]:
            winsound.Beep(freq, dur)
    except Exception:
        pass  # non-Windows: silently skip

# --- Game state ---
snake     = []
direction = RIGHT
pending   = RIGHT
food_pos  = None
score     = 0
best      = 0
state     = "idle"   # idle | playing | dead

# --- Turtle drawers ---
screen = turtle.Screen()
screen.title("Snake - Nokia Edition")
screen.bgcolor("#8fa85a")
screen.setup(width=W + 40, height=H + 80)
screen.tracer(0)

drawer = turtle.Turtle()
drawer.hideturtle()
drawer.penup()
drawer.speed(0)

score_writer = turtle.Turtle()
score_writer.hideturtle()
score_writer.penup()
score_writer.speed(0)
score_writer.color("#1e3a0e")

def to_px(col, row):
    """Convert grid col/row to screen x/y (turtle coords, center=0,0)."""
    x = col * CELL - W // 2 + CELL // 2
    y = row * CELL - H // 2 + CELL // 2
    return x, y

def draw_square(col, row, color, size=None):
    s = size or CELL - 2
    x, y = to_px(col, row)
    drawer.goto(x - s // 2, y - s // 2)
    drawer.fillcolor(color)
    drawer.begin_fill()
    for _ in range(4):
        drawer.forward(s)
        drawer.left(90)
    drawer.end_fill()

def draw_screen():
    drawer.clear()
    score_writer.clear()

    # Border
    drawer.pencolor("#1e3a0e")
    drawer.pensize(3)
    drawer.goto(-W // 2, -H // 2)
    drawer.pendown()
    for _ in range(2):
        drawer.forward(W)
        drawer.left(90)
        drawer.forward(H)
        drawer.left(90)
    drawer.penup()

    if state == "playing" or state == "dead":
        # Food (simple blink via modulo on time)
        if int(time.time() * 2) % 2 == 0:
            draw_square(food_pos[0], food_pos[1], "#1e3a0e")

        # Snake
        for i, (c, r) in enumerate(snake):
            color = "#0f1e08" if i == 0 else "#1e3a0e"
            draw_square(c, r, color)

    # Score
    score_writer.goto(-W // 2 + 6, H // 2 + 8)
    score_writer.write(f"SCORE: {score}   BEST: {best}",
                       font=("Courier", 11, "bold"))

    # Overlays
    if state == "idle":
        drawer.goto(0, 20)
        drawer.color("#0f1e08")
        drawer.write("SNAKE", align="center", font=("Courier", 28, "bold"))
        drawer.goto(0, -10)
        drawer.write("Press ENTER to start", align="center", font=("Courier", 12, "normal"))

    if state == "dead":
        drawer.goto(0, 20)
        drawer.color("#0f1e08")
        drawer.write("GAME OVER", align="center", font=("Courier", 22, "bold"))
        drawer.goto(0, -10)
        drawer.write(f"Score: {score}", align="center", font=("Courier", 13, "normal"))
        drawer.goto(0, -34)
        drawer.write("Press ENTER to restart", align="center", font=("Courier", 11, "normal"))

    screen.update()

# --- Game logic ---
def spawn_food():
    while True:
        pos = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
        if pos not in snake:
            return pos

def new_game():
    global snake, direction, pending, food_pos, score, state
    snake     = [(COLS // 2, ROWS // 2), (COLS // 2 - 1, ROWS // 2)]
    direction = RIGHT
    pending   = RIGHT
    food_pos  = spawn_food()
    score     = 0
    state     = "playing"

def start_game():
    global best
    best = max(best, score)
    new_game()

# --- Input ---
def set_up():    global pending; pending = UP    if direction != DOWN  else direction
def set_down():  global pending; pending = DOWN  if direction != UP    else direction
def set_left():  global pending; pending = LEFT  if direction != RIGHT else direction
def set_right(): global pending; pending = RIGHT if direction != LEFT  else direction

def on_enter():
    if state in ("idle", "dead"):
        start_game()

screen.listen()
screen.onkeypress(set_up,    "Up")
screen.onkeypress(set_down,  "Down")
screen.onkeypress(set_left,  "Left")
screen.onkeypress(set_right, "Right")
screen.onkeypress(on_enter,  "Return")

# --- Main loop ---
draw_screen()

while True:
    time.sleep(DELAY)

    if state == "playing":
        direction = pending
        head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

        # Collision
        if (head[0] < 0 or head[0] >= COLS or
            head[1] < 0 or head[1] >= ROWS or
            head in snake):
            state = "dead"
            best  = max(best, score)
            draw_screen()
            play_death_sound()
            continue

        # Eat or move
        if head == food_pos:
            snake = [head] + snake
            score += 1
            food_pos = spawn_food()
        else:
            snake = [head] + snake[:-1]

    draw_screen()
    screen.update()
