import tkinter as tk
from tkinter import messagebox
from minimax import best_move, check_winner, is_board_full

board = [' ' for _ in range(9)]
buttons = []
level = 'extreme'

root = tk.Tk()
root.title("Tic-Tac-Toe AI (Minimax)")
root.configure(bg="#eceff1")
root.resizable(False, False)

BTN_BG = "#f5f5f5"
BTN_ACTIVE = "#dcedc8"
X_COLOR = "#1976d2"
O_COLOR = "#e53935"
WIN_COLOR = "#43a047"
STATUS_COLOR = "#212121"

status_label = tk.Label(root, text="Your turn (X)", font=('Arial', 16, 'bold'),
                        bg="#eceff1", fg=STATUS_COLOR, pady=10)
status_label.grid(row=0, column=0, columnspan=3)

def highlight_winner(player):
    win_conditions = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for combo in win_conditions:
        if all(board[i] == player for i in combo):
            for i in combo:
                buttons[i].configure(bg=WIN_COLOR, fg="white")

def player_move(idx):
    if board[idx] == ' ':
        board[idx] = 'X'
        buttons[idx].config(text='X', fg=X_COLOR, state='disabled')
        if check_winner(board, 'X'):
            highlight_winner('X')
            status_label.config(text="🎉 You Win!", fg=X_COLOR)
            disable_buttons()
            return
        if is_board_full(board):
            status_label.config(text="It's a Tie!", fg=STATUS_COLOR)
            return
        status_label.config(text="AI's turn...", fg=O_COLOR)
        root.after(500, ai_turn)

def ai_turn():
    best_move(board, level)
    update_buttons()
    if check_winner(board, 'O'):
        highlight_winner('O')
        status_label.config(text="💀 AI Wins!", fg=O_COLOR)
        disable_buttons()
        return
    if is_board_full(board):
        status_label.config(text="It's a Tie!", fg=STATUS_COLOR)
        return
    status_label.config(text="Your turn (X)", fg=X_COLOR)

def update_buttons():
    for i in range(9):
        if board[i] == 'X':
            buttons[i].config(text='X', fg=X_COLOR, state='disabled')
        elif board[i] == 'O':
            buttons[i].config(text='O', fg=O_COLOR, state='disabled')

def disable_buttons():
    for b in buttons:
        b.config(state='disabled')

def reset_board():
    global board
    board = [' ' for _ in range(9)]
    for b in buttons:
        b.config(text=' ', state='normal', bg=BTN_BG)
    status_label.config(text="Your turn (X)", fg=X_COLOR)

def change_level(selected_level):
    global level
    level = selected_level
    reset_board()
    status_label.config(text=f"New Game – Level: {level.capitalize()}", fg=STATUS_COLOR)

frame = tk.Frame(root, bg="#eceff1", padx=10, pady=10)
frame.grid(row=1, column=0, columnspan=3)

for i in range(9):
    b = tk.Button(frame, text=' ', font=('Arial', 32, 'bold'),
                  width=3, height=1, bg=BTN_BG, activebackground=BTN_ACTIVE,
                  relief="ridge", bd=3, command=lambda i=i: player_move(i))
    b.grid(row=i//3, column=i%3, padx=5, pady=5)
    buttons.append(b)

control_frame = tk.Frame(root, bg="#eceff1", pady=5)
control_frame.grid(row=2, column=0, columnspan=3)

tk.Label(control_frame, text="Difficulty:",
         bg="#eceff1", font=('Arial', 12, 'bold')).grid(row=0, column=0, padx=5)

for idx, lvl in enumerate(['beginner', 'medium', 'hard', 'extreme']):
    tk.Button(control_frame, text=lvl.capitalize(),
              font=('Arial', 10, 'bold'), width=10, bg="#cfd8dc", relief="ridge",
              command=lambda l=lvl: change_level(l)).grid(row=0, column=idx+1, padx=3)

tk.Button(control_frame, text="🔁 New Game", font=('Arial', 11, 'bold'),
          width=12, bg="#81c784", activebackground="#66bb6a",
          command=reset_board).grid(row=1, column=0, columnspan=5, pady=8)

root.mainloop()
