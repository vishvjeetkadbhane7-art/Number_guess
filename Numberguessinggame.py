import tkinter as tk
import random
import time

# ---------------- VARIABLES ----------------
number = 0
attempts = 0
max_attempts = 0
start_time = 0
dark_mode = False

# ---------------- GAME LOGIC ----------------
def start_game():
    global number, attempts, max_attempts, start_time
    attempts = 0
    start_time = time.time()

    level = level_var.get()
    if level == "Easy":
        max_attempts = 7
        number = random.randint(1, 10)
    elif level == "Medium":
        max_attempts = 5
        number = random.randint(1, 20)
    else:
        max_attempts = 3
        number = random.randint(1, 50)

    result_label.config(text=f"Game Started!\nAttempts Left: {max_attempts}")
    guess_entry.delete(0, tk.END)
    guess_entry.focus()

def check_guess(event=None):
    global attempts

    guess = guess_entry.get()
    if not guess.isdigit():
        result_label.config(text="Please enter a valid number")
        return

    guess = int(guess)
    attempts += 1
    remaining = max_attempts - attempts

    if guess == number:
        time_taken = round(time.time() - start_time, 2)
        result_label.config(text=f"🎉 Correct!\nTime Taken: {time_taken}s")
    elif attempts < max_attempts:
        if guess < number:
            result_label.config(text=f"Too Low!\nAttempts Left: {remaining}")
        else:
            result_label.config(text=f"Too High!\nAttempts Left: {remaining}")
    else:
        result_label.config(text=f"❌ Game Over!\nCorrect Number: {number}")

def reset_game():
    guess_entry.delete(0, tk.END)
    result_label.config(text="Click 'Start Game' to play")

# ---------------- UI ENHANCEMENTS ----------------
def toggle_theme():
    global dark_mode
    dark_mode = not dark_mode

    bg = "#1e1e1e" if dark_mode else "#f5f7fa"
    fg = "white" if dark_mode else "black"

    root.config(bg=bg)
    for widget in root.winfo_children():
        try:
            widget.config(bg=bg, fg=fg)
        except:
            pass

    guess_entry.config(bg="white", fg="black")

def hover(btn, color):
    btn.bind("<Enter>", lambda e: btn.config(bg=color))
    btn.bind("<Leave>", lambda e: btn.config(bg=btn.default_bg))

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("360x420")
root.resizable(False, False)
root.configure(bg="#f5f7fa")

title = tk.Label(
    root,
    text="Number Guessing Game",
    font=("Arial", 16, "bold"),
    bg="#f5f7fa"
)
title.pack(pady=15)

tk.Label(root, text="Difficulty", bg="#f5f7fa").pack()
level_var = tk.StringVar(value="Easy")
tk.OptionMenu(root, level_var, "Easy", "Medium", "Hard").pack(pady=5)

guess_entry = tk.Entry(root, font=("Arial", 14), justify="center")
guess_entry.pack(pady=15)
guess_entry.bind("<Return>", check_guess)

start_btn = tk.Button(root, text="Start Game", width=22, bg="#4CAF50", fg="white", command=start_game)
start_btn.default_bg = "#4CAF50"
start_btn.pack(pady=5)

guess_btn = tk.Button(root, text="Check Guess", width=22, bg="#2196F3", fg="white", command=check_guess)
guess_btn.default_bg = "#2196F3"
guess_btn.pack(pady=5)

reset_btn = tk.Button(root, text="Play Again", width=22, bg="#FF9800", fg="white", command=reset_game)
reset_btn.default_bg = "#FF9800"
reset_btn.pack(pady=5)

theme_btn = tk.Button(root, text="Toggle Dark / Light Mode", width=22, command=toggle_theme)
theme_btn.pack(pady=10)

hover(start_btn, "#45a049")
hover(guess_btn, "#1e88e5")
hover(reset_btn, "#fb8c00")

result_label = tk.Label(
    root,
    text="Click 'Start Game' to play",
    font=("Arial", 11),
    bg="#f5f7fa",
    justify="center"
)
result_label.pack(pady=15)

root.mainloop()
