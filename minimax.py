import math
import random

def check_winner(board, player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8], 
        [0,3,6], [1,4,7], [2,5,8], 
        [0,4,8], [2,4,6]           
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False

def is_board_full(board):
    return ' ' not in board

def minimax(board, is_maximizing):
    if check_winner(board, 'O'):
        return 1
    elif check_winner(board, 'X'):
        return -1
    elif is_board_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax(board, False)
                board[i] = ' '
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax(board, True)
                board[i] = ' '
                best_score = min(score, best_score)
        return best_score

def best_move(board, level='extreme'):

    if level == 'beginner':
        empty = [i for i, x in enumerate(board) if x == ' ']
        move = random.choice(empty)
        board[move] = 'O'
        return


    if level == 'medium':
        if random.random() < 0.5:
            empty = [i for i, x in enumerate(board) if x == ' ']
            move = random.choice(empty)
            board[move] = 'O'
            return


    if level == 'hard':
        depth_limit = 3
        best_score = -math.inf
        move = None
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax_depth(board, False, 0, depth_limit)
                board[i] = ' '
                if score > best_score:
                    best_score = score
                    move = i
        if move is not None:
            board[move] = 'O'
        return


    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(board, False)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i
    if move is not None:
        board[move] = 'O'

def minimax_depth(board, is_maximizing, depth, depth_limit):
    if check_winner(board, 'O'):
        return 1
    elif check_winner(board, 'X'):
        return -1
    elif is_board_full(board) or depth >= depth_limit:
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                score = minimax_depth(board, False, depth+1, depth_limit)
                board[i] = ' '
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                score = minimax_depth(board, True, depth+1, depth_limit)
                board[i] = ' '
                best_score = min(score, best_score)
        return best_score
