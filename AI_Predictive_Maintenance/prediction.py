
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestClassifier


# Generate synthetic training data for demo purposes
def generate_training_data():

    np.random.seed(42)

    data = []

    for i in range(1000):

        temperature = np.random.uniform(40, 100)
        vibration = np.random.uniform(1, 10)
        pressure = np.random.uniform(2, 10)
        rpm = np.random.randint(500, 3000)

        # Demo-only labels generated using simplified rules
        if temperature >= 85 or vibration >= 8:
            condition = "Critical"

        elif temperature >= 70 or vibration >= 6:
            condition = "Warning"

        else:
            condition = "Normal"

        data.append([
            temperature,
            vibration,
            pressure,
            rpm,
            condition
        ])

    df = pd.DataFrame(data, columns=[
        "Temperature",
        "Vibration",
        "Pressure",
        "RPM",
        "Condition"
    ])

    return df


# Train the demo machine learning model
def train_model():

    df = generate_training_data()

    X = df[[
        "Temperature",
        "Vibration",
        "Pressure",
        "RPM"
    ]]

    y = df["Condition"]

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    return model


# Predict machine condition
def predict_condition(
    temperature,
    vibration,
    pressure,
    rpm
):

    model = train_model()

    input_data = pd.DataFrame([[
        temperature,
        vibration,
        pressure,
        rpm
    ]], columns=[
        "Temperature",
        "Vibration",
        "Pressure",
        "RPM"
    ])

    prediction = model.predict(input_data)

    return prediction[0]
