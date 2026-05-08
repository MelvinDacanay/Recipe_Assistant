# Recipe Assistant 🍳

A full-stack machine learning application that predicts recipe types and provides ingredient suggestions. 
This project demonstrates an end-to-end data pipeline: from web scraping raw culinary data to serving model predictions via a modern web interface.

## 🚀 Features

*   **ML Classification:** Uses a trained NLP model to classify recipes based on ingredient input.
*   **Ingredient Autocomplete:** A dynamic search feature that suggests standardized ingredient names from a curated database.
*   **Automated Data Collection:** A built-in web scraper using **Playwright** that extracts recipe data and formatting it into structured CSVs.
*   **Full-Stack Integration:** A React frontend communicating with a FastAPI backend via asynchronous REST endpoints.

## 🛠️ Tech Stack

**Frontend**
*   **React:** Functional components and state management via Hooks.
*   **CSS-in-JS:** Custom responsive UI with focused UX design.

**Backend**
*   **FastAPI:** High-performance Python framework for serving ML inferences.
*   **Playwright:** Headless browser automation for data scraping.
*   **Joblib:** For efficient model serialization and loading.

**Machine Learning**
*   **Scikit-Learn:** TF-IDF Vectorization and Label Encoding for Natural Language Processing.
*   **Pandas/NumPy:** Data cleaning and preprocessing pipelines.

## 📂 Project Overview

*   `App.js`: The React-based user interface.
*   `main.py`: The FastAPI application handling routing and CORS.
*   `finished_model.py`: Core logic for the `Predictor` class and similarity search.
*   `scraper.py`: Playwright script for extracting recipe data from food portals.
*   `model.pkl`: The serialized Scikit-Learn model trained on recipe data.

## ⚙️ Installation

### 1. Backend Setup
# Install required Python packages
pip install fastapi uvicorn playwright scikit-learn pandas joblib

# Install Playwright browser drivers
playwright install chromium

# Run the API
uvicorn main:app --reload

### 1. Frontend Setup
# Install dependencies
npm install

# Start the application
npm start