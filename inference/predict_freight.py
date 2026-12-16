import joblib
import pandas as pd
from pathlib import Path

# Get main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Correct model path
MODEL_PATH = (
    BASE_DIR
    / "freight_cost_prediction"
    / "models"
    / "predict_freight_model.pkl"
)


def load_model(model_path=MODEL_PATH):
    """
    Load trained freight cost prediction model.
    """

    if not Path(model_path).is_file():
        raise FileNotFoundError(
            f"Model not found: {model_path}"
        )

    model = joblib.load(model_path)

    return model


def predict_freight_cost(input_data):
    """
    Predict freight cost for new vendor invoices.
    """

    # Load trained model
    model = load_model()

    # Convert input data into DataFrame
    input_df = pd.DataFrame(input_data)

    # Predict freight cost
    input_df["Predicted_Freight"] = (
        model.predict(input_df).round()
    )

    return input_df


if __name__ == "__main__":

    # Sample invoice data
    sample_data = {
        "Dollars": [18500, 9000, 3000, 200]
    }

    # Make prediction
    prediction = predict_freight_cost(sample_data)

    # Display results
    print("\nFreight Cost Predictions:")
    print(prediction)