import tkinter as tk
import random


board = [""] * 9
user = "X"
comp = "O"
user_score = 0
comp_score = 0
tie_score = 0

def update_score_label():
    score_label.config(text=f"You: {user_score}   Computer: {comp_score}   Tie: {tie_score}")

def restart():
    global board
    board = [""] * 9
    result_label.config(text="")
    status_label.config(text="Your turn (X)")
    for btn in buttons:
        btn.config(text="", state=tk.NORMAL)

def get_winner():
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a,b,c in wins:
        if board[a] != "" and board[a] == board[b] == board[c]:
            return board[a]
    return None

def game_over():
    winner = get_winner()
    global user_score, comp_score, tie_score

    if winner:
        if winner == user:
            user_score += 1
            result_label.config(text="You win!")
        else:
            comp_score += 1
            result_label.config(text="Computer wins!")
        update_score_label()
        disable_all()
        return True

    if "" not in board:
        tie_score += 1
        result_label.config(text="Tie - No Winner!")
        update_score_label()
        return True

    return False

def disable_all():
    for b in buttons:
        b.config(state=tk.DISABLED)

def computer_play():
    free = [i for i in range(9) if board[i] == ""]
    if not free:
        return

    move = random.choice(free)
    board[move] = comp
    buttons[move].config(text=comp, state=tk.DISABLED)

    if not game_over():
        status_label.config(text="Your turn (X)")

def cell_click(idx):
    if board[idx] != "" or result_label["text"] != "":
        return

    board[idx] = user
    buttons[idx].config(text=user, state=tk.DISABLED)

    if game_over():
        return

    status_label.config(text="Computer thinking...")
    root.after(400, computer_play)



root = tk.Tk()
root.title("Tic Tac Toe - Simple (No OOP)")

score_label = tk.Label(root, text="You: 0   Computer: 0   Tie: 0", font=("Arial", 12))
score_label.pack(pady=10)

status_label = tk.Label(root, text="Your turn (X)", font=("Arial", 12))
status_label.pack(pady=5)

frame = tk.Frame(root)
frame.pack()

buttons = []
for i in range(9):
    btn = tk.Button(frame, text="", font=("Arial", 22), width=5, height=2,
                    command=lambda idx=i: cell_click(idx))
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(btn)

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)

restart_btn = tk.Button(root, text="Restart", font=("Arial", 12), command=restart)
restart_btn.pack(pady=5)

root.mainloop()

