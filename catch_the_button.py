import tkinter as tk
import random

def move_button():
    if game_running:
        new_x = random.randint(50, 350)
        new_y = random.randint(50, 250)
        catch_button.place(x=new_x, y=new_y)

def catch():
    global score
    if game_running:
        score += 1
        score_label.config(text=f"Score: {score}")
        move_button()

def register_click(event):
    global misses
    if not game_running:
        return

    widget = event.widget
    if widget != catch_button:
        misses += 1

def countdown():
    global time_left, game_running
    if time_left > 0:
        time_left -= 1
        timer_label.config(text=f"Time: {time_left}")
        window.after(1000, countdown)
    else:
        game_running = False
        catch_button.place_forget()
        timer_label.config(text="Time: 0")

        total_clicks = score + misses
        accuracy = (score / total_clicks * 100) if total_clicks > 0 else 0

        result_label.config(
            text=f"Game Over!\n"
                 f"Hits: {score}\n"
                 f"Misses: {misses}\n"
                 f"Accuracy: {accuracy:.1f}%"
        )

        start_button.pack(pady=20)

def start_game():
    global score, misses, time_left, game_running
    score = 0
    misses = 0
    time_left = 20
    game_running = True

    score_label.config(text="Score: 0")
    timer_label.config(text="Time: 20")
    result_label.config(text="")

    start_button.pack_forget()

    catch_button.place(x=200, y=150)
    countdown()

window = tk.Tk()
window.title("Catch the Button!")
window.geometry("450x350")

score = 0
misses = 0
time_left = 20
game_running = False

window.bind("<Button-1>", register_click)

score_label = tk.Label(window, text="Score: 0", font=("Arial", 14))
score_label.pack()

timer_label = tk.Label(window, text="Time: 20", font=("Arial", 14))
timer_label.pack()

result_label = tk.Label(window, text="", font=("Arial", 16))
result_label.pack(pady=10)

catch_button = tk.Button(window, text="Catch Me!", font=("Arial", 12), command=catch)

start_button = tk.Button(window, text="Start Game", font=("Arial", 14), command=start_game)
start_button.pack(pady=20)

window.mainloop()