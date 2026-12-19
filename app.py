from pathlib import Path
import pandas as pd
from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, classification_report
from sklearn.pipeline import Pipeline
import joblib

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "reviews.csv"
MODEL_PATH = BASE_DIR / "sentiment_model.joblib"

app = Flask(__name__)
model = None
metrics = {}
training_error = None

def train_model():
    global model, metrics, training_error
    try:
        df = pd.read_csv(DATA_PATH)
        df = df.dropna(subset=["review", "sentiment"])
        df["review"] = df["review"].astype(str).str.strip()
        df["sentiment"] = df["sentiment"].astype(str).str.lower().str.strip()
        df = df[df["sentiment"].isin(["positive", "negative"])]
        df = df[df["review"].str.len() > 2]
        if len(df) < 10 or df["sentiment"].nunique() < 2:
            raise ValueError("The dataset needs at least 10 valid reviews and both positive and negative labels.")
        X_train, X_test, y_train, y_test = train_test_split(
            df["review"], df["sentiment"], test_size=0.25, random_state=42, stratify=df["sentiment"]
        )
        pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=12000)),
            ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))
        ])
        pipeline.fit(X_train, y_train)
        predictions = pipeline.predict(X_test)
        model = pipeline
        metrics = {
            "accuracy": round(float(accuracy_score(y_test, predictions)) * 100, 2),
            "f1": round(float(f1_score(y_test, predictions, pos_label="positive", zero_division=0)) * 100, 2),
            "total": int(len(df)),
            "train": int(len(X_train)),
            "test": int(len(X_test)),
            "matrix": confusion_matrix(y_test, predictions, labels=["negative", "positive"]).tolist(),
            "report": classification_report(y_test, predictions, labels=["negative", "positive"], output_dict=True, zero_division=0)
        }
        joblib.dump(pipeline, MODEL_PATH)
        training_error = None
    except Exception as exc:
        model = None
        training_error = str(exc)

@app.route("/")
def home():
    return render_template("index.html", metrics=metrics, training_error=training_error)

@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": training_error or "Model is not ready. Check the dataset."}), 500
    data = request.get_json(silent=True) or {}
    review = str(data.get("review", "")).strip()
    if len(review) < 3:
        return jsonify({"error": "Please enter a review with at least 3 characters."}), 400
    prediction = model.predict([review])[0]
    probabilities = model.predict_proba([review])[0]
    classes = list(model.classes_)
    confidence = round(float(max(probabilities)) * 100, 1)
    return jsonify({
        "sentiment": prediction,
        "confidence": confidence,
        "positive": round(float(probabilities[classes.index("positive")]) * 100, 1),
        "negative": round(float(probabilities[classes.index("negative")]) * 100, 1)
    })

@app.route("/api/metrics")
def api_metrics():
    return jsonify(metrics)

if __name__ == "__main__":
    train_model()
    print("\\nAmazon Product Review Sentiment Analysis")
    print("Open http://127.0.0.1:5000 in your browser")
    app.run(debug=True)
