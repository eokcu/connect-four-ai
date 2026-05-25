import math
import numpy as np
from game import COLUMN_COUNT, ROW_COUNT, PLAYER_PIECE, AI_PIECE, EMPTY

DEPTH = 5
WINDOW_LENGTH = 4
node_count = 0

def reset_node_count():
    global node_count
    node_count = 0

def get_node_count():
    return node_count

def get_best_column(scores_dict, best_score):
    """Tie-break: En iyi skorlar arasında merkeze en yakın olanı seçer."""
    if not scores_dict: return None
    best_cols = [col for col, score in scores_dict.items() if score == best_score]
    if not best_cols: best_cols = list(scores_dict.keys())
    return min(best_cols, key=lambda x: abs(x - (COLUMN_COUNT // 2)))

def evaluate_window(window, piece):
    score = 0
    opp_piece = PLAYER_PIECE if piece == AI_PIECE else AI_PIECE
    if window.count(piece) == 4: score += 100000
    elif window.count(piece) == 3 and window.count(EMPTY) == 1: score += 100
    elif window.count(piece) == 2 and window.count(EMPTY) == 2: score += 10
    if window.count(opp_piece) == 3 and window.count(EMPTY) == 1: score -= 120
    return score

def score_position(board, piece):
    score = 0
    center_array = [int(i) for i in list(board[:, COLUMN_COUNT//2])]
    score += center_array.count(piece) * 6
    for r in range(ROW_COUNT):
        row_array = [int(i) for i in list(board[r,:])]
        for c in range(COLUMN_COUNT-3):
            score += evaluate_window(row_array[c:c+4], piece)
    for c in range(COLUMN_COUNT):
        col_array = [int(i) for i in list(board[:,c])]
        for r in range(ROW_COUNT-3):
            score += evaluate_window(col_array[r:r+4], piece)
    for r in range(ROW_COUNT-3):
        for c in range(COLUMN_COUNT-3):
            window = [board[r+i][c+i] for i in range(4)]
            score += evaluate_window(window, piece)
    for r in range(3, ROW_COUNT):
        for c in range(COLUMN_COUNT-3):
            window = [board[r-i][c+i] for i in range(4)]
            score += evaluate_window(window, piece)
    return score

def get_valid_locations(board):
    return [c for c in range(COLUMN_COUNT) if board[ROW_COUNT-1][c] == 0]

def get_next_open_row(board, col):
    for r in range(ROW_COUNT):
        if board[r][col] == 0: return r

def is_terminal(board):
    from game import ConnectFour
    temp = ConnectFour()
    temp.board = board
    return temp.is_terminal_node()

def order_moves(board, valid_locations, piece, maximizing):
    scores = []
    for col in valid_locations:
        row = get_next_open_row(board, col)
        board[row][col] = piece
        score = score_position(board, AI_PIECE)
        board[row][col] = EMPTY
        scores.append((col, score))
    scores.sort(key=lambda x: x[1], reverse=maximizing)
    return [col for col, score in scores]

# Minimax algoritması
def minimax(board, depth, maximizing):
    global node_count
    node_count += 1
    valid_locations = get_valid_locations(board)
    terminal = is_terminal(board)
    if depth == 0 or terminal:
        return (None, score_position(board, AI_PIECE))

    scores_dict = {}
    if maximizing:
        value = -math.inf
        for col in valid_locations:
            row = get_next_open_row(board, col)
            board[row][col] = AI_PIECE
            new_score = minimax(board, depth-1, False)[1]
            board[row][col] = EMPTY
            scores_dict[col] = new_score
            value = max(value, new_score)
        return get_best_column(scores_dict, value), value
    else:
        value = math.inf
        for col in valid_locations:
            row = get_next_open_row(board, col)
            board[row][col] = PLAYER_PIECE
            new_score = minimax(board, depth-1, True)[1]
            board[row][col] = EMPTY
            scores_dict[col] = new_score
            value = min(value, new_score)
        return get_best_column(scores_dict, value), value

# Alpha-Beta Pruning algoritması, move ordering ile opsiyonel olarak
def alphabeta(board, depth, alpha, beta, maximizing, use_move_ordering=False):
    global node_count
    node_count += 1
    valid_locations = get_valid_locations(board)
    terminal = is_terminal(board)
    if depth == 0 or terminal:
        return (None, score_position(board, AI_PIECE))

    scores_dict = {}
    moves = order_moves(board, valid_locations, AI_PIECE if maximizing else PLAYER_PIECE, maximizing) if use_move_ordering else valid_locations

    if maximizing:
        value = -math.inf
        for col in moves:
            row = get_next_open_row(board, col)
            board[row][col] = AI_PIECE
            new_score = alphabeta(board, depth-1, alpha, beta, False, use_move_ordering)[1]
            board[row][col] = EMPTY
            scores_dict[col] = new_score
            value = max(value, new_score)
            alpha = max(alpha, value)
            if alpha >= beta: break
        return get_best_column(scores_dict, value), value
    else:
        value = math.inf
        for col in moves:
            row = get_next_open_row(board, col)
            board[row][col] = PLAYER_PIECE
            new_score = alphabeta(board, depth-1, alpha, beta, True, use_move_ordering)[1]
            board[row][col] = EMPTY
            scores_dict[col] = new_score
            value = min(value, new_score)
            beta = min(beta, value)
            if alpha >= beta: break
        return get_best_column(scores_dict, value), value