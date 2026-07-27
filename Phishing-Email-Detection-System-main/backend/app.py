from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

# ✅ INIT APP FIRST (this was your error earlier)
app = Flask(__name__)
CORS(app)

# ✅ LOAD MODEL
try:
    model = pickle.load(open('model.pkl', 'rb'))
    tfidf = pickle.load(open('tfidf.pkl', 'rb'))
    print("✅ Model and TF-IDF loaded successfully")
except FileNotFoundError as e:
    raise RuntimeError("model.pkl or tfidf.pkl not found.") from e

# OPTIONAL CLEANING (not used for now)
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'<.*?>', '', text)
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'\S+@\S+', '', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = re.sub(r'\d+', '', text)
    words = text.split()
    words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words and len(w) > 2]
    return ' '.join(words)

@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Phishing Email Detector API is running!"})

# ✅ FIXED PREDICT FUNCTION
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json(force=True)

    if not data or 'email' not in data:
        return jsonify({"error": "Please send JSON with an 'email' key"}), 400

    raw_email = data['email'].strip()

    if not raw_email:
        return jsonify({"error": "Email text is empty"}), 400

    # 🔥 IMPORTANT: no cleaning (to avoid mismatch)
    cleaned = clean_text(raw_email)

    vectorized = tfidf.transform([cleaned])

    prediction = model.predict(vectorized)[0]

    # ✅ DEBUG OUTPUT
    try:
        prob = model.predict_proba(vectorized)[0]
        print("Prediction:", prediction)
        print("Probabilities:", prob)
    except:
        prob = [0, 0]
        print("Prediction:", prediction)

    return jsonify({
        "prediction": int(prediction),
        "label": "Phishing" if prediction == 1 else "Legitimate",
        "confidence": float(max(prob)) * 100
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)