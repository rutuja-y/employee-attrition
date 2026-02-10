# Employee Attrition Prediction System

## Overview

This project predicts whether an employee is likely to leave the organization using Machine Learning.

## Features

- Upload dataset to train model
- Upload dataset to test model
- Single employee prediction
- Attrition probability
- HR action suggestions
- FastAPI backend
- Streamlit dashboard

## Dataset

IBM HR Analytics Employee Attrition Dataset (Kaggle)

## Model

Random Forest with:

- OneHot Encoding
- Feature Scaling
- Pipeline Architecture

Accuracy: ~90%

## Project Structure

backend/
frontend/
models/
dataset/

## Run Backend

uvicorn backend.main:app --reload

## Run Frontend

streamlit run frontend/app.py
