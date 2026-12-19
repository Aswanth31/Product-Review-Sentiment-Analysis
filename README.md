# Amazon Product Review Sentiment Analysis

A beginner-friendly Flask website that classifies a product review as **positive** or **negative** using TF-IDF text features and Logistic Regression from Scikit-learn.

## Features
- Clean review text and train a machine-learning pipeline at startup.
- TF-IDF vectorization with unigram and bigram features.
- Logistic Regression classification.
- Positive/negative prediction with class probabilities.
- Accuracy and positive-class F1-score on a held-out test split.
- Responsive web interface with sample reviews.

## Requirements
- Python 3.10 or newer
- VS Code
- Internet connection only if pip needs to download packages or Google Fonts need to load

## Run in VS Code (Windows)

1. Extract the ZIP file.
2. Open the extracted `amazon_sentiment_website` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Create a virtual environment:

   ```powershell
   py -m venv venv
   ```

5. Activate it:

   ```powershell
   .\\venv\\Scripts\\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in the terminal, then activate again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\\venv\\Scripts\\Activate.ps1
   ```

6. Install dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

7. Start the website:

   ```powershell
   py app.py
   ```

8. Open this address in Chrome:

   `http://127.0.0.1:5000`

Keep the terminal running while using the website. Press `Ctrl + C` to stop it.

## Dataset format

The included `data/reviews.csv` is a small illustrative sample dataset, not an official Amazon dataset. It has two columns:

- `review`: the product review text
- `sentiment`: `positive` or `negative`

To use a larger dataset, replace the CSV while keeping those column names and both sentiment labels. The app trains from the CSV each time it starts.

## Important project note

The accuracy and F1-score shown are measured on the included sample dataset. They are for demonstrating the ML workflow, not evidence of real-world performance. For a meaningful project evaluation, use a larger, representative, correctly labelled dataset and avoid duplicate or near-duplicate reviews across train and test sets.
