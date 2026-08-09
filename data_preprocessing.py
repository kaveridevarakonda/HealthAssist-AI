import pandas as pd


def load_data(file_path="healthcare_data.csv"):
    """
    Load the healthcare dataset.
    """
    df = pd.read_csv(file_path)

    return df


def preprocess_data(df):
    """
    Clean and prepare the dataset
    for machine learning.
    """

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove missing values
    df = df.dropna()

    # Input features
    features = [
        "Age",
        "BloodPressure",
        "Cholesterol",
        "BMI"
    ]

    # Target column
    target = "Risk"

    X = df[features]
    y = df[target]

    return X, y