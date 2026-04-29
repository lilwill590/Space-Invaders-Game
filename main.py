from tkinter import *

window = Tk()
window.title("Space Invaders")
window.geometry("600x450")
window.config(background = "black")

score = 0
score_label = Label(window, text=f"Score: {score}", font=("Arial", 20), background="black", foreground="white")
score_label.pack()

canvas = Canvas(window, width=600, height=450, background="black", highlightthickness=0)
canvas.pack()

player_speed = 10
bullet_speed = -15
enemy_speed = 2
enemy_direction = 1

bullets = []
enemies = []

player = canvas.create_rectangle(275, 360, 325, 380, fill="blue")


def move_player(event):
    x = 0
    if event.keysym == "Left" and canvas.coords(player)[0] > 0:
        x = -player_speed
    elif event.keysym == "Right" and canvas.coords(player)[2] < 600:
        x = player_speed

    canvas.move(player, x, 0)


window.bind("<Left>", move_player)
window.bind("<Right>", move_player)


def fire_bullets():
    bullet = canvas.create_rectangle(canvas.coords(player)[0] + 22, 350, canvas.coords(player)[2] - 22, 340, fill="yellow")
    bullets.append(bullet)


def create_enemies():
    for i in range(5):
        for j in range(8):
            enemy = canvas.create_rectangle(50 + j * 60, 50 + i * 30, 80 + j * 60, 80 + i * 30, fill="red")
            enemies.append(enemy)


def move_bullets():
    for bullet in bullets:
        canvas.move(bullet, 0, bullet_speed)
        if canvas.coords(bullet)[1] < 0:
            canvas.delete(bullet)
            bullets.remove(bullet)


def move_enemies():
    global enemy_direction
    edge_reached = False

    for enemy in enemies:
        canvas.move(enemy, enemy_speed * enemy_direction, 0)
        x1, y1, x2, y2 = canvas.coords(enemy)
        if x2 >= 600 or x1 <= 0:
            edge_reached = True

    if edge_reached:
        enemy_direction *= -1
        for enemy in enemies:
            canvas.move(enemy, 0, 20)


def check_collisions():
    global score
    for bullet in bullets:
        bullet_coords = canvas.coords(bullet)
        for enemy in enemies:
            enemy_coords = canvas.coords(enemy)
            if bullet_coords[2] > enemy_coords[0] and bullet_coords[0] < enemy_coords[2] and bullet_coords[3] > enemy_coords[1] and bullet_coords[1] < enemy_coords[3]:
                canvas.delete(bullet)
                canvas.delete(enemy)
                bullets.remove(bullet)
                enemies.remove(enemy)
                score += 10
                score_label.config(text=f"Score: {score}")
                break


def game_loop():
    move_bullets()
    move_enemies()
    check_collisions()

    for enemy in enemies:
        if canvas.coords(enemy)[3] >= 360:
            canvas.create_text(300, 200, text="Game Over", fill="white", font=("Arial", 24))
            return

    window.after(50, game_loop)


create_enemies()

window.bind("<space>", lambda event: fire_bullets())

game_loop()
window.mainloop()
