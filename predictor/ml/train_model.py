"""
House Price Prediction - Model Training Script
Generates a synthetic dataset (if none exists), preprocesses it,
trains a Linear Regression model, and saves the trained model +
preprocessing encoders using joblib.

Run manually:
    python predictor/ml/train_model.py
"""

import os
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(BASE_DIR, 'dataset.csv')
MODEL_PATH = os.path.join(BASE_DIR, 'house_price_model.pkl')
SCALER_PATH = os.path.join(BASE_DIR, 'scaler.pkl')
ENCODERS_PATH = os.path.join(BASE_DIR, 'encoders.pkl')

LOCATIONS = ['Downtown', 'Suburb', 'Rural', 'City Center', 'Outskirts']
FURNISHING = ['Furnished', 'Semi-Furnished', 'Unfurnished']

LOCATION_MULTIPLIER = {
    'Downtown': 1.6,
    'City Center': 1.8,
    'Suburb': 1.1,
    'Outskirts': 0.9,
    'Rural': 0.7,
}
FURNISHING_ADDON = {
    'Furnished': 300000,
    'Semi-Furnished': 150000,
    'Unfurnished': 0,
}


def generate_dataset(n_samples=2000, seed=42):
    """Generates a synthetic but realistic house price dataset."""
    rng = np.random.default_rng(seed)

    area = rng.integers(400, 4500, n_samples).astype(float)
    bhk = rng.integers(1, 6, n_samples)
    bathrooms = np.clip(bhk - rng.integers(0, 2, n_samples), 1, None)
    floors = rng.integers(1, 4, n_samples)
    parking = rng.integers(0, 2, n_samples)
    house_age = rng.integers(0, 40, n_samples)
    location = rng.choice(LOCATIONS, n_samples)
    furnishing = rng.choice(FURNISHING, n_samples)

    base_price_per_sqft = 3500
    price = area * base_price_per_sqft
    price += bhk * 250000
    price += bathrooms * 100000
    price += floors * 50000
    price += parking * 150000
    price -= house_age * 8000
    price *= np.array([LOCATION_MULTIPLIER[loc] for loc in location])
    price += np.array([FURNISHING_ADDON[f] for f in furnishing])

    # add random noise
    noise = rng.normal(0, 150000, n_samples)
    price = np.clip(price + noise, 300000, None)

    df = pd.DataFrame({
        'area': area,
        'bhk': bhk,
        'bathrooms': bathrooms,
        'floors': floors,
        'parking': parking,
        'house_age': house_age,
        'location': location,
        'furnishing': furnishing,
        'price': price.round(2),
    })
    return df


def load_or_create_dataset():
    if os.path.exists(DATASET_PATH):
        df = pd.read_csv(DATASET_PATH)
    else:
        df = generate_dataset()
        df.to_csv(DATASET_PATH, index=False)
    return df


def preprocess(df):
    # Handle missing values
    df = df.dropna()

    # Encode categorical data
    encoders = {}
    for col in ['location', 'furnishing']:
        le = LabelEncoder()
        df[col + '_enc'] = le.fit_transform(df[col])
        encoders[col] = le

    feature_cols = ['area', 'bhk', 'bathrooms', 'floors', 'parking',
                     'house_age', 'location_enc', 'furnishing_enc']
    X = df[feature_cols]
    y = df['price']

    # Feature scaling
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y, scaler, encoders, feature_cols


def train_and_save():
    df = load_or_create_dataset()
    X, y, scaler, encoders, feature_cols = preprocess(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    joblib.dump(model, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)
    joblib.dump({'encoders': encoders, 'feature_cols': feature_cols}, ENCODERS_PATH)

    print(f"Model trained successfully.")
    print(f"MAE: {mae:,.2f}")
    print(f"R2 Score: {r2:.4f}")
    print(f"Model saved to: {MODEL_PATH}")
    return model, scaler, encoders


if __name__ == '__main__':
    train_and_save()
