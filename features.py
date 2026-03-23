import chess.pgn
import io
from stockfish import Stockfish

STOCKFISH_PATH = r"C:\Users\Preet\Downloads\stockfish-windows-x86-64-avx2\stockfish\stockfish-windows-x86-64-avx2.exe"

stockfish = Stockfish(path=STOCKFISH_PATH)
stockfish.set_depth(8)


def get_eval_value():
    eval_data = stockfish.get_evaluation()
    if eval_data["type"] == "cp":
        return eval_data["value"]
    else:
        return 10000 if eval_data["value"] > 0 else -10000


def calculate_cpl_and_blunders(moves):
    board_moves = []
    total_loss = 0
    blunders = 0

    for move in moves:
        try:
            stockfish.set_position(board_moves)
            best_move = stockfish.get_best_move()

            stockfish.set_position(board_moves + [move])
            eval_after = get_eval_value()

            stockfish.set_position(board_moves + [best_move])
            eval_best = get_eval_value()

            loss = abs(eval_best - eval_after)
            total_loss += loss

            if loss > 100:
                blunders += 1

            board_moves.append(move)

        except:
            continue

    if len(moves) == 0:
        return 0, 0

    return total_loss / len(moves), blunders


def process_games(games, player_color):
    total_moves = []
    wins = 0
    all_cpl = []
    total_blunders = 0

    for game in games:
        moves = []

        for i, move in enumerate(game.mainline_moves()):
            if player_color == "White" and i % 2 == 0:
                moves.append(move.uci())
            elif player_color == "Black" and i % 2 == 1:
                moves.append(move.uci())

        total_moves.append(len(moves))

        result = game.headers.get("Result", "0-1")

        if player_color == "White" and result == "1-0":
            wins += 1
        elif player_color == "Black" and result == "0-1":
            wins += 1

        avg_cpl, blunders = calculate_cpl_and_blunders(moves)
        all_cpl.append(avg_cpl)
        total_blunders += blunders

    if len(games) == 0:
        return [0, 0, 0, 0]

    avg_game_length = sum(total_moves) / len(games)
    win_rate = wins / len(games)
    avg_cpl = sum(all_cpl) / len(all_cpl)

    return [avg_game_length, win_rate, avg_cpl, total_blunders]


def extract_features_from_pgn(file_path, player_color):
    games = []
    with open(file_path) as f:
        while True:
            game = chess.pgn.read_game(f)
            if game is None:
                break
            games.append(game)

    return process_games(games, player_color)


def extract_features_from_pgn_text(pgn_text, player_color):
    games = []
    pgn_io = io.StringIO(pgn_text)

    while True:
        game = chess.pgn.read_game(pgn_io)
        if game is None:
            break
        games.append(game)

    return process_games(games, player_color)