# Makefile for Sentiment Analysis API


install:
	pip install -r requirements.txt

run:
	uvicorn main:app --reload

docker-build:
	docker build -t sentiment-api .

docker-run:
	docker run -p 8000:8000 sentiment-api
