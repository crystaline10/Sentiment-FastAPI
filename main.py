import joblib
# import numpy as np
import pandas as pd
import random
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
# from typing import List

app = FastAPI(
    title="Sentiment Analysis API",
)

try:
    model = joblib.load('sentiment_model.pkl')
    print("Model loaded successfully.")
except FileNotFoundError:
    print("Error: Model file 'sentiment_model.pkl' not found.")
    print("Please run the 'train.py' script first to generate the model file.")
    model = None


# import the database for the example
# importing it once means it won't import every time it is called
try: 
    df = pd.read_csv('IMDB_data.csv')
    print('Dataset loaded successfully.')
except FileNotFoundError:
    print('Error: IMDB_data.csv not found.')
    df = None


class Review(BaseModel):
    text: str

@app.get('/')
def read_root():
    return{'message': 'Welcome! Enjoy this Sentiment Anlysis App'}

@app.get("/health")
def health():
    """
    Health Endpoint
    This endpoint is used to verify that the API server is rexunning and responsive.
    
    """
    return {"status": "ok", "message": "API is running"}



@app.post("/predict")
def predict(review: Review):
    """
    Prediction Endpoint
    Takes a movie review and returns a sentiment. 
    """
    if model is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model is not loaded. Cannot make predictions."
        )

    prediction = model.predict([review.text])[0]
    
    return {"sentiment": prediction}



@app.post("/predict_proba")
def predict_proba(review:Review):
    """
    Prediction with Probability Endpoint
    Takes a review and returns the sentiment along with the
    probabilities for each class (0 and 1).
    """

    if model is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model is not loaded. Cannot make predictions."
        )

    
    prediction = model.predict([review.text])[0]
    probability = round(model.predict_proba([review.text]).max(), 4)
    
    
    return {
        "sentiment": prediction,
        "probability": float(probability)
}


@app.get('/example')
def example():
    '''
    Selects random review from IMDB dataset. 
    '''

    if df is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Dataset is not loaded."
        )
    
    review = random.choice(df["review"].tolist())

    return{'review': review}