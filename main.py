 
import tkinter as tk
from tkinter import messagebox
import random

# Initialize scores
hum_score = 0
comp_scor = 0

def play_round(human_choice):
    global hum_score, comp_scor

    # Computer makes a choice
    comp_choice = random.randint(1, 3) # 1: Rock, 2: Paper, 3: Scissors

    # Determine the winner
    if human_choice == comp_choice:
        result_text.set("It's a Draw!")
    elif (human_choice == 1 and comp_choice == 3) or \
         (human_choice == 2 and comp_choice == 1) or \
         (human_choice == 3 and comp_choice == 2):
        result_text.set("Human Won!")
        hum_score += 1
    else:
        result_text.set("Computer Won!")
        comp_scor += 1

    # Update scores in the UI
    human_score_label.config(text=f"Human: {hum_score}")
    comp_score_label.config(text=f"Computer: {comp_scor}")

    # Check for game over condition
    if hum_score == 5:
        messagebox.showinfo("Game Over", "Congratulations! Human Won the game!")
        reset_game()
    elif comp_scor == 5:
        messagebox.showinfo("Game Over", "Too bad! Computer Won the game!")
        reset_game()

def reset_game():
    global hum_score, comp_scor
    hum_score = 0
    comp_scor = 0
    human_score_label.config(text=f"Human: {hum_score}")
    comp_score_label.config(text=f"Computer: {comp_scor}")
    result_text.set("Choose your move!")

# --- UI Setup ---
root = tk.Tk()
root.title("Rock, Paper, Scissors")
root.geometry("400x300") # Set window size
root.resizable(False, False) # Prevent resizing

# Score labels
human_score_label = tk.Label(root, text=f"Human: {hum_score}", font=("Arial", 14))
human_score_label.pack(pady=10)

comp_score_label = tk.Label(root, text=f"Computer: {comp_scor}", font=("Arial", 14))
comp_score_label.pack(pady=5)

# Result display
result_text = tk.StringVar()
result_text.set("Choose your move!")
result_label = tk.Label(root, textvariable=result_text, font=("Arial", 16, "bold"), fg="blue")
result_label.pack(pady=20)

# Buttons for choices
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

rock_button = tk.Button(button_frame, text="Rock", command=lambda: play_round(1), width=10, height=2, bg="#FFDDC1", fg="black", font=("Arial", 12, "bold"))
rock_button.grid(row=0, column=0, padx=10)

paper_button = tk.Button(button_frame, text="Paper", command=lambda: play_round(2), width=10, height=2, bg="#B0E0E6", fg="black", font=("Arial", 12, "bold"))
paper_button.grid(row=0, column=1, padx=10)

scissors_button = tk.Button(button_frame, text="Scissors", command=lambda: play_round(3), width=10, height=2, bg="#98FB98", fg="black", font=("Arial", 12, "bold"))
scissors_button.grid(row=0, column=2, padx=10)

# Run the Tkinter event loop
root.mainloop()
    

