from tkinter import *
import random

GAME_WIDTH = 700
GAME_HEIGHT = 700
SPEED = 70
SPACE_SIZE = 50
BODY_PARTS = 3
SNAKE_COLOR = "#00FF00"
FOOD_COLOR = "#FF0000"
BACKGROUND_COLOR = "#000000"
OPPOSITE = {"up": "down", "down": "up", "left": "right", "right": "left"}

class Snake:
    def __init__(self):
        self.body_size = BODY_PARTS
        self.coordinates = []
        self.squares = []

        for i in range(0, BODY_PARTS):
            self.coordinates.append([0, 0])
        for x, y in self.coordinates:
            square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR)
            self.squares.append(square)

def free_cells(occupied):
    taken = {tuple(part) for part in occupied}
    return [(x, y)
            for x in range(0, GAME_WIDTH, SPACE_SIZE)
            for y in range(0, GAME_HEIGHT, SPACE_SIZE)
            if (x, y) not in taken]

class Food:
    def __init__(self, occupied):
        x, y = random.choice(free_cells(occupied))

        self.coordinates = [x, y]
        self.food = canvas.create_oval(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD_COLOR, tag="food")

def next_turn(snake, food):
    global moved_direction
    moved_direction = direction
    x, y = snake.coordinates[0]

    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    snake.coordinates.insert(0, (x, y))
    square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR)
    snake.squares.insert(0, square)

    if x == food.coordinates[0] and y == food.coordinates[1]:
        global score
        score += 1
        label.config(text=f"Score: {score}")
        canvas.delete("food")
        if not free_cells(snake.coordinates):
            game_over()
            return
        food = Food(snake.coordinates)  # Create new food
    else:
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    if check_collisions(snake):
        game_over()
    else:
        window.after(SPEED, next_turn, snake, food)

def change_direction(new_direction):
    global direction
    # Compare with the last move, not the last key press, so two quick keys cannot reverse the snake
    if new_direction != OPPOSITE[moved_direction]:
        direction = new_direction

def check_collisions(snake):
    x, y = snake.coordinates[0]
    if x < 0 or x >= GAME_WIDTH:
        return True
    elif y < 0 or y >= GAME_HEIGHT:
        return True
    for body_part in snake.coordinates[1:]:
        if x == body_part[0] and y == body_part[1]:
            return True
    return False

def game_over():
    canvas.delete(ALL)
    canvas.create_text(canvas.winfo_width() / 2, canvas.winfo_height() / 2, font=("consolas", 70), text="GAME OVER", fill="red")

score = 0
direction = "down"
moved_direction = direction

def main():
    global window, label, canvas
    window = Tk()
    window.title("Snake Game")
    window.resizable(False, False)

    label = Label(window, text="Score: {}".format(score), font=("Arial", 20))
    label.pack()

    canvas = Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT, width=GAME_WIDTH)
    canvas.pack()

    # Set the window size to match the game area
    window.geometry(f"{GAME_WIDTH}x{GAME_HEIGHT + 40}")

    window.bind("<Left>", lambda event: change_direction("left"))
    window.bind("<Right>", lambda event: change_direction("right"))
    window.bind("<Up>", lambda event: change_direction("up"))
    window.bind("<Down>", lambda event: change_direction("down"))

    snake = Snake()
    food = Food(snake.coordinates)

    next_turn(snake, food)

    window.mainloop()

if __name__ == "__main__":
    main()
