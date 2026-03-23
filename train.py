import os
import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

MODEL_PATH = "model/elo_model.pkl"


def train_and_save_model():
    df = pd.read_csv("data/dataset.csv")
    df = df.dropna()

    # Updated features
    X = df[["game_length", "win_rate", "avg_cpl", "blunders"]]
    y = df["elo"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    model = RandomForestRegressor(n_estimators=100)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print("R² Score:", r2_score(y_test, y_pred))

    os.makedirs("model", exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)

    print("✅ Model saved!")


if __name__ == "__main__":
    train_and_save_model()