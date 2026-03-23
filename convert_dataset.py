import pandas as pd

# Load dataset
df = pd.read_csv("data/lichess.csv")

# Clean
df = df.dropna()

# Convert features
df["game_length"] = df["turns"]

df["win_rate"] = df["winner"].map({
    "white": 1,
    "black": 0,
    "draw": 0.5
})

# Use average rating (better)
df["elo"] = (df["white_rating"] + df["black_rating"]) / 2

# Final dataset
final_df = df[["game_length", "win_rate", "elo"]]

# Save
final_df.to_csv("data/dataset.csv", index=False)

print("✅ dataset.csv created!")