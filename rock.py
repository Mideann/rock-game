import tkinter as tk
import random

# Choices
CHOICES = ["Rock", "Paper", "Scissors"]

def get_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (
        (user == "Rock" and computer == "Scissors") or
        (user == "Paper" and computer == "Rock") or
        (user == "Scissors" and computer == "Paper")
    ):
        return "You win!"
    else:
        return "Computer wins!"

def play(user_choice, result_label, comp_label):
    computer_choice = random.choice(CHOICES)
    comp_label.config(text=f"Computer chose: {computer_choice}")
    result = get_winner(user_choice, computer_choice)
    result_label.config(text=result)

def main():
    root = tk.Tk()
    root.title("Rock Paper Scissors Game")
    root.geometry("350x250")

    tk.Label(root, text="Choose Rock, Paper, or Scissors:", font=("Arial", 14)).pack(pady=10)

    result_label = tk.Label(root, text="", font=("Arial", 14))
    result_label.pack(pady=10)
    comp_label = tk.Label(root, text="", font=("Arial", 12))
    comp_label.pack(pady=5)

    btn_frame = tk.Frame(root)
    btn_frame.pack(pady=10)

    for choice in CHOICES:
        btn = tk.Button(
            btn_frame, text=choice, width=10, font=("Arial", 12),
            command=lambda c=choice: play(c, result_label, comp_label)
        )
        btn.pack(side=tk.LEFT, padx=5)

    root.mainloop()

if __name__ == "__main__":
    main()
