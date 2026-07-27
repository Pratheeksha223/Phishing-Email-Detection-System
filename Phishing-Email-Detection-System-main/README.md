> **Note**

> This repository contains an academic group project developed as part of our coursework. It is published here to showcase the project's implementation and my contribution to the work.

# Phishing Email Detection System

## Overview

A Machine Learning-powered web application that detects phishing emails by analyzing email content and classifying messages as either **Phishing** or **Legitimate**.

The system uses Natural Language Processing (NLP) techniques and a Multinomial Naive Bayes classifier trained on phishing and legitimate email datasets. Users can paste email content into the web interface and receive an instant prediction.

---

## Features

* Detects phishing emails in real time
* User-friendly React-based interface
* Flask REST API backend
* TF-IDF text vectorization
* Multinomial Naive Bayes classification model
* Text preprocessing using NLP techniques
* Confidence score prediction
* Fast and lightweight deployment

---

## Tech Stack

### Frontend

* React.js
* HTML
* CSS
* JavaScript

### Backend

* Flask
* Flask-CORS

### Machine Learning

* Scikit-Learn
* Multinomial Naive Bayes
* TF-IDF Vectorizer

### NLP

* NLTK
* Stopwords Removal
* Lemmatization

---

## Project Architecture

User Input → React Frontend → Flask API → Text Preprocessing → TF-IDF Vectorization → Naive Bayes Model → Prediction Result

---

## Dataset

The model was trained using phishing and legitimate email datasets obtained from Kaggle.

The datasets were combined, cleaned, balanced, vectorized, and used to train the classification model.

---

## Data Preprocessing

The following preprocessing steps were applied:

* Convert text to lowercase
* Remove HTML tags
* Remove URLs
* Remove email addresses
* Remove punctuation
* Remove numbers
* Remove stopwords
* Lemmatization using WordNet

---

## Machine Learning Pipeline

### Feature Extraction

TF-IDF Vectorizer

* Maximum Features: 5000

### Classification Model

Multinomial Naive Bayes

### Train-Test Split

* Training Data: 80%
* Testing Data: 20%

### Class Balancing

Upsampling was performed to handle class imbalance between phishing and legitimate emails.

---

## Folder Structure

```text
PHISHING-PROJECT
│
├── backend
│   ├── app.py
│   ├── model.pkl
│   ├── tfidf.pkl
│   └── requirements.txt
│
├── frontend
│   └── phishing-ui
│       ├── public
│       ├── src
│       ├── package.json
│       └── package-lock.json
│
├── notebook
│
└── README.md
```

## Installation

### Clone Repository

```bash
git clone https://github.com/Rohinireddie/Phishing-Email-Detection-System.git
cd Phishing-Email-Detection-System
```

### Backend Setup

```bash
cd backend

pip install -r requirements.txt

python app.py
```

Backend runs on:

```text
http://localhost:5000
```

### Frontend Setup

```bash
cd frontend/phishing-ui

npm install

npm start
```

Frontend runs on:

```text
http://localhost:3000
```

---

## API Endpoint

### Predict Email

```http
POST /predict
```

Request:

```json
{
  "email": "Paste email content here"
}
```

Response:

```json
{
  "prediction": 1,
  "label": "Phishing",
  "confidence": 95.2
}
```

---

## Example

Input:

```text
Dear Customer,

Your account is at risk.
Click the link below immediately to verify your account.

http://amazon-security-check.com

Enter your password and OTP to continue.
```

Output:

```text
PHISHING DETECTED
```

---

## Future Improvements

* Deploy using Docker
* Email attachment analysis
* URL reputation checking
* Deep Learning models (LSTM/BERT)
* User authentication
* Cloud deployment
* Enhanced confidence visualization

---

## Learning Outcomes

This project helped strengthen skills in:

* Machine Learning
* Natural Language Processing
* Flask API Development
* React Frontend Development
* Git and GitHub
* Model Deployment Workflow

---

## Author

## Team

This project was developed as part of an academic group project.

### Team Members

- Rohini Reddy
- Pratheekshan
- Charan Kumar Reddy
- Sai Uday Kiran

Each member contributed to different aspects of the project, including machine learning model development, frontend development, backend development, testing, and documentation.
