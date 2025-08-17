import math


def initialise_board(board_size: int) -> list[list[str]]:
    game_board: list[list[str]] = [[None for i in range(board_size)] for i in range(board_size)]    
    count: int = 1
    for row in range(board_size):
        for col in range(board_size):
            if 4 <= board_size < 10:
                game_board[row][col] = str(f'{count:02}')
            elif board_size == 3:
                game_board[row][col] = str(count)
            count += 1
    
    return game_board


def display_board(game_board: list[list[str]], board_size: int, is_big_board: bool) -> None:
    print("\n")
    for row in range(board_size):
        for col in range(board_size):
            print(game_board[row][col].center(3 + int(is_big_board)), end = "")
            if col != board_size - 1:
                print("|", end = "")
        if row != board_size - 1:
            print("\n" + "-" * (((4 + int(is_big_board)) * board_size) - 1))
            

def place_symbol(game_board: list[list[str]], coord: list[int], current_player: int, players: list[str]) -> bool:
    if game_board[coord[0]][coord[1]] not in players:
        game_board[coord[0]][coord[1]] = players[current_player]
        return True
    return False


def digit_to_coord(num: int, board_size: int) -> list[int]:
    return [math.ceil(float(num/board_size))-1, (num-1) % board_size]


def evaluate_diag_left(game_board: list[list[str]], board_size: int) -> bool:
    for i in range(board_size - 1):
        if game_board[i][i] != game_board[i+1][i+1]:
            return False
    return True


def evaluate_diag_right(game_board: list[list[str]], board_size: int) -> bool:
    for i in range(board_size-1):
        if game_board[i][board_size-i-1] != game_board[i+1][board_size-i-2]:
            return False
    return True


def evaluate_vertical(game_board: list[list[str]], board_size: int) -> bool: 
    for col in range(board_size):
        is_winner: bool = True
        for row in range(board_size-1):
            if game_board[row][col] != game_board[row+1][col]:
                is_winner = False
        if is_winner:
            return is_winner
    return is_winner


def evaluate_horizontal(game_board: list[list[str]], board_size: int) -> bool: 
    for row in range(board_size):
        is_winner: bool = True
        for col in range(board_size-1):
            if game_board[row][col] != game_board[row][col+1]:
                is_winner = False
        if is_winner:
            return is_winner
    return is_winner

    
# Return the winning player. If there's a win, return current .
def evaluate_board(game_board: list[list[str]], board_size: int, current_player: int, players: list[str]) -> str:
    # Win detection
    if evaluate_diag_left(game_board, board_size) or \
       evaluate_diag_right(game_board, board_size) or \
       evaluate_vertical(game_board, board_size) or \
       evaluate_horizontal(game_board, board_size):
        return players[current_player]
    return None


def get_user_input(input_prompt: str, limit: int = None) -> str:
  while True:
    user_input: str = input(input_prompt)
    if limit:
      if user_input.isnumeric() and 0 < int(user_input) <= limit:
        return user_input
      else:
        print("Invalid input")
        continue
    return user_input


def game_loop(players: list[str]) -> None:
    winner: str = None
    current_player
    while not winner:
        print("It's " + players[current_player] + "'s turn.")

        current_player = (current_player + 1) % 2


def main() -> None:
    board_size: int = 4
    is_big_board = 4 <= board_size < 10 # Used for padding when using bigger boards with double digit cell numbers
    game_board: list[list[str]] = initialise_board(board_size)
    winner: str = None
    players: list[str] = ["X", "O"]
    current_player: int = 1

    display_board(game_board, board_size, is_big_board)

    place_symbol(game_board, digit_to_coord(4, board_size), current_player, players)
    place_symbol(game_board, digit_to_coord(8, board_size), current_player, players)
    place_symbol(game_board, digit_to_coord(12, board_size), current_player, players)
    place_symbol(game_board, digit_to_coord(16, board_size), current_player, players)

    display_board(game_board, board_size, is_big_board)

    print(f'\nWinner: {evaluate_board(game_board, board_size, current_player, players)}')

    # place_symbol(game_board, digit_to_coord(5, board_size), 1, players)

    # display_board(game_board, board_size, is_big_board)

    # print(digit_to_coord(1, 3))
    # print(digit_to_coord(2, 3))
    # print(digit_to_coord(7, 3))


if __name__ == "__main__":
    main()