import joblib
import pandas as pd
from pathlib import Path

# Main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Trained model path
MODEL_PATH = (
    BASE_DIR
    / "invoice_flagging"
    / "models"
    / "predict_flag_invoice.pkl"
)


def load_model(model_path=MODEL_PATH):
    """
    Load trained invoice flagging model.
    """

    if not Path(model_path).is_file():
        raise FileNotFoundError(
            f"Model not found: {model_path}"
        )

    model = joblib.load(model_path)

    return model


def predict_invoice_flag(input_data):
    """
    Predict invoice manual approval flag.
    """

    # Load trained model
    model = load_model()

    # Convert input data into DataFrame
    if not isinstance(input_data, dict):
        raise TypeError("input_data must be a dictionary")

    # Handle both scalar values and lists
    normalized_data = {}

    for key, value in input_data.items():
        if isinstance(value, (list, tuple)):
            if len(value) != 1:
                raise ValueError(
                    f"{key} must contain exactly one value"
                )
            normalized_data[key] = value[0]
        else:
            normalized_data[key] = value

    input_df = pd.DataFrame([normalized_data])

    # Predict invoice flag
    predictions = model.predict(input_df)

    # Add prediction to DataFrame
    input_df["Predicted_Flag"] = predictions

    return input_df