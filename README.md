# Sentiment Analysis API

## Description

This project is a FastAPI REST API that serves a machine learning sentiment analysis model trained on the IMDB movie review dataset. Users can submit a movie review to receive a predicted sentiment (positive or negative) and a confidence score for the prediction. The API also includes endpoints to check that the service is running and to retrieve a random review from the dataset for testing. The application is packaged with Docker to make it easy to run and deploy in different environments

---
## API Endpoints

### GET /health
Confirms that the API is running.

### POST /predict
Takes text input and returns the predicted sentiment.

### POST /predict_proba
Takes text input and returns both the predicted setiment along with it's confidence score.

### GET /example
Returns a random review from the original IMDB training dataset.
 
---

## Prerequisites

Before running this project, make sure you have the following installed:

* Docker Desktop
* Git
* Make support

  * Linux/macOS: Make is typically preinstalled.
  * Windows: Use Git Bash, WSL, or another environment that supports the `make` command.

---

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/crystaline10/Sentiment-FastAPI.git
cd Sentiment-FastAPI
```

### 2. Install project dependencies

Run the following command to install all required Python packages listed in the requirements file. 

```bash
make install
```

### 3. Start the FastAPI server

Launch the API locally with:

```bash
make run
```

The API should be available at: 

http://127.0.0.1:8000

### 4. View the API documentation

View the automatically generated documentation where you can test each endpoint directcly from your browser using: 

http://127.0.0.1:8000/docs

---
## Build the Docker image
Use the following command to build the Docker image:

```bash
docker build -t sentiment-api .
```

### Run the Docker container

Start the container and map port 8000 from the container to port 8000 on your computer:

```bash
docker run -p 8000:8000 sentiment-api
```

Once the container is running, the API can be accessed at:

http://127.0.0.1:8000

The interactive API documentation is also available at:

http://127.0.0.1:8000/docs

---

