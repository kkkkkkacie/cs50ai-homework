"""Play Tic-Tac-Toe against the perfect AI in the terminal."""
import tictactoe as ttt


def main():
    board = ttt.initial_state()
    human = ttt.X if input("Play as X (first)? [y/N] ").strip().lower().startswith("y") else ttt.O

    while not ttt.terminal(board):
        print()
        ttt.print_board(board)
        if ttt.player(board) == human:
            try:
                i, j = map(int, input("Your move (row col, 0-2): ").split())
                board = ttt.result(board, (i, j))
            except (ValueError, IndexError):
                print("Invalid input.")
                continue
        else:
            move = ttt.minimax(board)
            print(f"AI plays {move}")
            board = ttt.result(board, move)

    print()
    ttt.print_board(board)
    w = ttt.winner(board)
    if w is None:
        print("It's a draw.")
    elif w == human:
        print("You win!")
    else:
        print("AI wins!")


if __name__ == "__main__":
    main()
