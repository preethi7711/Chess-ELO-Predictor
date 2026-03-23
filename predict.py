import pickle

MODEL_PATH = "model/elo_model.pkl"

_model = None


def load_model():
    global _model
    if _model is None:
        with open(MODEL_PATH, "rb") as f:
            _model = pickle.load(f)
    return _model


def predict_elo(features):
    model = load_model()
    return model.predict([features])[0]