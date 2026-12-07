"""CS50AI Project 0 — Search — Tic-Tac-Toe

Perfect Tic-Tac-Toe player using minimax with alpha-beta pruning.
State is a 3x3 list of "X", "O", or None. X moves first.

Functions follow the CS50 spec: initial_state, player, actions, result,
winner, terminal, utility, minimax.
"""

X = "X"
O = "O"
EMPTY = None


def initial_state():
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    x_count = sum(cell == X for row in board for cell in row)
    o_count = sum(cell == O for row in board for cell in row)
    return X if x_count == o_count else O


def actions(board):
    return {(i, j) for i in range(3) for j in range(3) if board[i][j] == EMPTY}


def result(board, action):
    i, j = action
    if board[i][j] != EMPTY:
        raise ValueError("Invalid action: cell already occupied")
    new_board = [row[:] for row in board]
    new_board[i][j] = player(board)
    return new_board


def winner(board):
    lines = []
    lines += board                                   # rows
    lines += [[board[0][j], board[1][j], board[2][j]] for j in range(3)]  # cols
    lines += [[board[0][0], board[1][1], board[2][2]]]  # diag
    lines += [[board[0][2], board[1][1], board[2][0]]]  # anti-diag
    for line in lines:
        if line[0] is not None and line[0] == line[1] == line[2]:
            return line[0]
    return None


def terminal(board):
    return winner(board) is not None or not actions(board)


def utility(board):
    w = winner(board)
    if w == X:
        return 1
    if w == O:
        return -1
    return 0


def minimax(board):
    """Return the optimal action for the current player."""
    if terminal(board):
        return None
    if player(board) == X:
        value, move = max_value(board)
    else:
        value, move = min_value(board)
    return move


def max_value(board, alpha=-2, beta=2):
    if terminal(board):
        return utility(board), None
    v = -2
    best = None
    for action in actions(board):
        child_v, _ = min_value(result(board, action), alpha, beta)
        if child_v > v:
            v, best = child_v, action
        alpha = max(alpha, v)
        if beta <= alpha:
            break
    return v, best


def min_value(board, alpha=-2, beta=2):
    if terminal(board):
        return utility(board), None
    v = 2
    best = None
    for action in actions(board):
        child_v, _ = max_value(result(board, action), alpha, beta)
        if child_v < v:
            v, best = child_v, action
        beta = min(beta, v)
        if beta <= alpha:
            break
    return v, best


def print_board(board):
    for row in board:
        print(" | ".join(c if c else "." for c in row))
        print("-" * 9)
