import pandas as pd
from stockfish import Stockfish

# 🔴 UPDATE PATH
STOCKFISH_PATH = r"C:\Users\Preet\Downloads\stockfish-windows-x86-64-avx2\stockfish\stockfish-windows-x86-64-avx2.exe"

stockfish = Stockfish(path=STOCKFISH_PATH)
stockfish.set_depth(8)

df = pd.read_csv("data/lichess.csv")  # your file

df = df.head(500)  # ⚡ limit for speed

def calculate_cpl_and_blunders(moves_str):
    moves = moves_str.split()
    board_moves = []

    total_loss = 0
    blunders = 0

    for move in moves:
        try:
            stockfish.set_position(board_moves)
            best = stockfish.get_best_move()

            stockfish.set_position(board_moves + [move])
            eval_after = stockfish.get_evaluation()["value"]

            stockfish.set_position(board_moves + [best])
            eval_best = stockfish.get_evaluation()["value"]

            loss = abs(eval_best - eval_after)
            total_loss += loss

            if loss > 200:
                blunders += 1

            board_moves.append(move)

        except:
            continue

    if len(moves) == 0:
        return 0, 0

    return total_loss / len(moves), blunders


data = []

for i, row in df.iterrows():
    try:
        moves = row["moves"]
        game_length = row["turns"]

        winner = row["winner"]
        win_rate = 1 if winner == "white" else 0 if winner == "black" else 0.5

        elo = (row["white_rating"] + row["black_rating"]) / 2

        avg_cpl, blunders = calculate_cpl_and_blunders(moves)

        data.append([game_length, win_rate, avg_cpl, blunders, elo])

        print(f"Processed {i}")

    except:
        continue

final_df = pd.DataFrame(
    data,
    columns=["game_length", "win_rate", "avg_cpl", "blunders", "elo"]
)

final_df.to_csv("data/dataset.csv", index=False)

print("✅ Advanced dataset created!")