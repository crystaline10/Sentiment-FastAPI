# Streamlit Appl of Sentiment Analysis

## Description

This project takes a sentiment analysis application and packages it into a standard, reproducible container using Docker. The analysis takes movie reviews and produces either a positive or negative rating based on model predictions.

The goal of this project is to use Docker containers and Makefiles to deploy and execute machine learning applications.

---

## Prerequisites

Before running this project, make sure you have the following installed:

* Docker Desktop
* Git
* Make support

  * Linux/macOS: Make is typically preinstalled.
  * Windows: Use Git Bash, WSL, or another environment that supports the `make` command.

---

## Project Files

* `app.py` – Streamlit application
* `train_model.py` – Script used to train the sentiment analysis model (for reference or reproducibility)
* `sentiment_model.pkl` – Trained machine learning model
* `requirements.txt` – Required Python project libraries
* `Dockerfile` – Instructions for building Docker image
* `Makefile` – Commands to build, run, and clean the Docker image

---

## How to Run

### 1. Clone the repository

```bash
git clone git@github.com:crystaline10/Streamlit_App-Sentiment_Analysis.git
cd Streamlit_App-Sentiment_Analysis

### 2. Build the Docker image

```bash
make build
```

This command builds the Docker image named `sentiment-app`.

### 3. Run the application

```bash
make run
```

This command starts the Docker container and launches the Streamlit application.

### 4. Open the application

Open your web browser and navigate to:

http://localhost:8501

Enter a movie review/title into the application to receive a positive or negative sentiment prediction.

---

## Cleaning Up

To remove the Docker image after you are finished, run:

```bash
make clean
```
