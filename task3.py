import tkinter as tk
import random

def play(choice):
    options = ["rock", "paper", "scissors"]
    computer_choice = random.choice(options)

    if choice == computer_choice:
        ans = "Tie!"
    elif (choice == "rock" and computer_choice == "scissors") or \
         (choice == "paper" and computer_choice == "rock") or \
         (choice == "scissors" and computer_choice == "paper"):
        ans = "You Win!"
    else:
        ans = "You Lose!"

    result.config(
        text=f"You: {choice}\n\nComputer: {computer_choice}\n\n{ans}"
    )



root = tk.Tk()
root.title("Rock-Paper-Scissors Game")
root.geometry("320x300")

title_label = tk.Label(root, text="Rock-Paper-Scissors Game")
title_label.pack(pady=10)


btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

rock_btn = tk.Button(btn_frame, text="Rock", width=10,command=lambda: play("rock"))
rock_btn.grid(row=0, column=0, padx=5)

paper_btn = tk.Button(btn_frame, text="Paper", width=10,command=lambda: play("paper"))
paper_btn.grid(row=0, column=1, padx=5)

scissors_btn = tk.Button(btn_frame, text="Scissors", width=10,command=lambda: play("scissors"))
scissors_btn.grid(row=0, column=2, padx=5)


result= tk.Label(root, text="", font=("Arial", 15))
result.pack(pady=20)

root.mainloop()
