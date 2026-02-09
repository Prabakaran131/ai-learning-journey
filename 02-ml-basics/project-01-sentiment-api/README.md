# Project 1: Customer Feedback Sentiment Analysis API

## 🎯 Project Overview

Build a production-ready REST API that analyzes customer feedback sentiment. This project bridges your backend engineering experience with machine learning fundamentals.

**Timeline:** 1-2 weeks  
**Difficulty:** Beginner-Intermediate  
**Skills:** Python, scikit-learn, FastAPI, Docker, ML fundamentals

## 🎓 Learning Objectives

- Understand text preprocessing and feature extraction
- Train and evaluate classification models
- Build RESTful APIs with FastAPI
- Containerize ML applications with Docker
- Implement basic model versioning
- Write tests for ML code

## 📋 Requirements

### Functional Requirements
1. Accept text input via REST API
2. Return sentiment (positive/negative/neutral) with confidence score
3. Support batch predictions
4. Log predictions for monitoring
5. Provide model metrics endpoint
6. Handle errors gracefully

### Non-Functional Requirements
1. Response time < 200ms for single predictions
2. Handle 100+ requests per second
3. 90%+ accuracy on test set
4. Comprehensive API documentation
5. Unit test coverage > 80%

## 🏗️ Project Structure

```
project-01-sentiment-api/
├── data/
│   ├── raw/                    # Original datasets
│   ├── processed/              # Cleaned datasets
│   └── README.md
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_model_training.ipynb
│   └── 04_model_evaluation.ipynb
├── src/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── main.py            # FastAPI application
│   │   ├── models.py          # Pydantic models
│   │   └── routes.py          # API endpoints
│   ├── ml/
│   │   ├── __init__.py
│   │   ├── preprocessing.py   # Text preprocessing
│   │   ├── features.py        # Feature extraction
│   │   ├── model.py           # Model training/inference
│   │   └── evaluation.py      # Metrics and evaluation
│   └── utils/
│       ├── __init__.py
│       ├── config.py          # Configuration
│       └── logger.py          # Logging setup
├── tests/
│   ├── __init__.py
│   ├── test_preprocessing.py
│   ├── test_model.py
│   └── test_api.py
├── models/
│   └── saved/                 # Saved model artifacts
├── logs/                      # Application logs
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── setup.py
├── .env.example
└── README.md
```

## 🚀 Implementation Roadmap

### Phase 1: Data Collection & Exploration (Days 1-2)

**Tasks:**
1. Choose a dataset (recommendations below)
2. Explore data distribution and characteristics
3. Identify data quality issues
4. Create baseline statistics

**Deliverables:**
- `01_data_exploration.ipynb` with visualizations
- Data quality report

**Datasets to use:**
- IMDB Movie Reviews (50k reviews)
- Amazon Product Reviews
- Twitter Sentiment140
- Or use Kaggle's "Sentiment Analysis" datasets

**Code Snippet:**
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load and explore data
df = pd.read_csv('data/raw/reviews.csv')

# Basic statistics
print(df.info())
print(df['sentiment'].value_counts())

# Visualize distribution
sns.countplot(data=df, x='sentiment')
plt.title('Sentiment Distribution')
plt.show()

# Text length analysis
df['text_length'] = df['review'].str.len()
df['text_length'].hist(bins=50)
plt.show()
```

### Phase 2: Preprocessing & Feature Engineering (Days 3-4)

**Tasks:**
1. Text cleaning (lowercase, remove special chars, etc.)
2. Tokenization
3. Remove stopwords
4. Lemmatization/Stemming
5. Feature extraction (TF-IDF, Bag of Words)
6. Train-test split

**Key Concepts:**
- **TF-IDF:** Term Frequency-Inverse Document Frequency
- **Tokenization:** Breaking text into words
- **Lemmatization:** Converting words to base form

**Code Example:**
```python
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer

class TextPreprocessor:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
    
    def clean_text(self, text):
        # Lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text)
        
        # Remove special characters
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def preprocess(self, text):
        # Clean
        text = self.clean_text(text)
        
        # Tokenize
        tokens = text.split()
        
        # Remove stopwords and lemmatize
        tokens = [
            self.lemmatizer.lemmatize(word) 
            for word in tokens 
            if word not in self.stop_words
        ]
        
        return ' '.join(tokens)
```

### Phase 3: Model Training & Evaluation (Days 5-6)

**Tasks:**
1. Train multiple baseline models
2. Compare performance
3. Hyperparameter tuning
4. Cross-validation
5. Error analysis

**Models to try:**
1. Logistic Regression (start here - simple & effective)
2. Naive Bayes
3. Random Forest
4. Support Vector Machine (SVM)
5. Gradient Boosting (XGBoost)

**Evaluation Metrics:**
- Accuracy
- Precision, Recall, F1-score
- Confusion Matrix
- ROC-AUC

**Code Example:**
```python
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
import joblib

class SentimentModel:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 2),
            min_df=2
        )
        self.model = LogisticRegression(
            C=1.0,
            max_iter=1000,
            random_state=42
        )
    
    def train(self, X_train, y_train):
        # Transform text to features
        X_train_vec = self.vectorizer.fit_transform(X_train)
        
        # Train model
        self.model.fit(X_train_vec, y_train)
        
        # Cross-validation
        cv_scores = cross_val_score(
            self.model, 
            X_train_vec, 
            y_train, 
            cv=5, 
            scoring='f1_macro'
        )
        print(f"CV F1 Score: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")
    
    def evaluate(self, X_test, y_test):
        X_test_vec = self.vectorizer.transform(X_test)
        y_pred = self.model.predict(X_test_vec)
        
        print(classification_report(y_test, y_pred))
        print("\nConfusion Matrix:")
        print(confusion_matrix(y_test, y_pred))
    
    def predict(self, texts):
        X_vec = self.vectorizer.transform(texts)
        predictions = self.model.predict(X_vec)
        probabilities = self.model.predict_proba(X_vec)
        
        return predictions, probabilities
    
    def save(self, path):
        joblib.dump({
            'vectorizer': self.vectorizer,
            'model': self.model
        }, path)
    
    @classmethod
    def load(cls, path):
        obj = cls()
        saved = joblib.load(path)
        obj.vectorizer = saved['vectorizer']
        obj.model = saved['model']
        return obj
```

### Phase 4: API Development (Days 7-8)

**Tasks:**
1. Set up FastAPI project structure
2. Create request/response models
3. Implement prediction endpoint
4. Add batch prediction endpoint
5. Add health check and metrics endpoints
6. Write API documentation
7. Implement logging

**API Endpoints:**

```
POST /api/v1/predict
GET  /api/v1/health
GET  /api/v1/metrics
POST /api/v1/predict/batch
```

**Code Example:**
```python
# src/api/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import sys
sys.path.append('..')
from ml.model import SentimentModel
import uvicorn

app = FastAPI(
    title="Sentiment Analysis API",
    description="API for analyzing text sentiment",
    version="1.0.0"
)

# Load model at startup
model = None

@app.on_event("startup")
async def load_model():
    global model
    model = SentimentModel.load("models/saved/sentiment_model.pkl")

# Request/Response models
class PredictionRequest(BaseModel):
    text: str

class PredictionResponse(BaseModel):
    text: str
    sentiment: str
    confidence: float

class BatchPredictionRequest(BaseModel):
    texts: List[str]

# Endpoints
@app.post("/api/v1/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    """
    Predict sentiment for a single text
    
    - **text**: Input text to analyze
    
    Returns sentiment (positive/negative/neutral) with confidence score
    """
    try:
        predictions, probabilities = model.predict([request.text])
        sentiment = predictions[0]
        confidence = float(probabilities[0].max())
        
        return PredictionResponse(
            text=request.text,
            sentiment=sentiment,
            confidence=confidence
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/predict/batch")
async def predict_batch(request: BatchPredictionRequest):
    """Predict sentiment for multiple texts"""
    try:
        predictions, probabilities = model.predict(request.texts)
        
        results = []
        for text, pred, prob in zip(request.texts, predictions, probabilities):
            results.append({
                "text": text,
                "sentiment": pred,
                "confidence": float(prob.max())
            })
        
        return {"predictions": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "model_loaded": model is not None}

@app.get("/api/v1/metrics")
async def get_metrics():
    """Get model performance metrics"""
    # In production, load from database or metrics store
    return {
        "accuracy": 0.87,
        "precision": 0.86,
        "recall": 0.87,
        "f1_score": 0.86
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### Phase 5: Testing (Day 9)

**Tasks:**
1. Write unit tests for preprocessing
2. Write unit tests for model
3. Write integration tests for API
4. Test error handling
5. Performance testing

**Code Example:**
```python
# tests/test_api.py
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_predict_positive():
    response = client.post(
        "/api/v1/predict",
        json={"text": "This movie is absolutely fantastic! I loved it!"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["sentiment"] == "positive"
    assert data["confidence"] > 0.5

def test_predict_negative():
    response = client.post(
        "/api/v1/predict",
        json={"text": "Terrible movie, waste of time."}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["sentiment"] == "negative"

def test_batch_prediction():
    response = client.post(
        "/api/v1/predict/batch",
        json={"texts": [
            "Great product!",
            "Awful experience",
            "It's okay, nothing special"
        ]}
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data["predictions"]) == 3
```

### Phase 6: Containerization (Day 10)

**Tasks:**
1. Create Dockerfile
2. Create docker-compose.yml
3. Build and test container
4. Document deployment

**Dockerfile:**
```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download NLTK data
RUN python -m nltk.downloader stopwords wordnet punkt

# Copy application code
COPY src/ ./src/
COPY models/ ./models/

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**docker-compose.yml:**
```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - MODEL_PATH=/app/models/saved/sentiment_model.pkl
    volumes:
      - ./logs:/app/logs
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/api/v1/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

## 🧪 Testing Your API

Once deployed, test with curl:

```bash
# Single prediction
curl -X POST http://localhost:8000/api/v1/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "This product exceeded my expectations!"}'

# Batch prediction
curl -X POST http://localhost:8000/api/v1/predict/batch \
  -H "Content-Type: application/json" \
  -d '{"texts": ["Great service!", "Disappointed", "Average"]}'

# Health check
curl http://localhost:8000/api/v1/health

# View API documentation
open http://localhost:8000/docs
```

## 📊 Success Criteria

✅ Model achieves >85% accuracy on test set  
✅ API responds in <200ms  
✅ All tests pass (>80% coverage)  
✅ Docker container builds successfully  
✅ API documentation is complete  
✅ Error handling works correctly  
✅ Logs are properly formatted

## 🎯 Extensions & Improvements

Once you complete the basic version:

1. **Add more sentiment classes:** Very positive, positive, neutral, negative, very negative
2. **Implement model versioning:** Track different model versions
3. **Add caching:** Cache predictions for common inputs
4. **Implement rate limiting:** Prevent API abuse
5. **Add authentication:** JWT tokens for API access
6. **Create a simple UI:** Streamlit dashboard
7. **Deploy to cloud:** AWS Lambda, Google Cloud Run, or Azure Functions
8. **Add monitoring:** Prometheus metrics, Grafana dashboards
9. **Implement A/B testing:** Compare different models in production
10. **Add explainability:** LIME or SHAP for model interpretability

## 📚 Learning Resources

**Text Preprocessing:**
- [NLTK Documentation](https://www.nltk.org/)
- [Text Preprocessing in Python](https://towardsdatascience.com/text-preprocessing-in-python)

**Machine Learning:**
- [scikit-learn Text Classification Tutorial](https://scikit-learn.org/stable/tutorial/text_analytics/working_with_text_data.html)

**FastAPI:**
- [FastAPI Official Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Building APIs with FastAPI](https://realpython.com/fastapi-python-web-apis/)

**Docker:**
- [Docker for Python Developers](https://docs.docker.com/language/python/)

## 🐛 Common Pitfalls & Solutions

1. **Overfitting:** Use cross-validation, regularization
2. **Imbalanced classes:** Use class weights, SMOTE, or stratified sampling
3. **Memory issues with large datasets:** Use batch processing
4. **Slow predictions:** Optimize feature extraction, use simpler models
5. **Model not serializing:** Use joblib instead of pickle for large objects

## 📝 Project Checklist

- [ ] Dataset downloaded and explored
- [ ] Preprocessing pipeline implemented
- [ ] Multiple models trained and compared
- [ ] Best model selected and saved
- [ ] FastAPI application created
- [ ] All endpoints implemented
- [ ] Unit tests written and passing
- [ ] Dockerfile created
- [ ] docker-compose.yml configured
- [ ] API tested locally
- [ ] Documentation complete
- [ ] README updated with results
- [ ] Code pushed to GitHub

## 🎓 What You'll Learn

By completing this project, you will:
- ✅ Understand end-to-end ML workflow
- ✅ Master text preprocessing techniques
- ✅ Train and evaluate classification models
- ✅ Build production-ready APIs
- ✅ Write tests for ML code
- ✅ Deploy ML models with Docker
- ✅ Structure ML projects properly

## 📞 Getting Help

If you get stuck:
1. Check the learning resources above
2. Search Stack Overflow
3. Review scikit-learn and FastAPI documentation
4. Ask in ML Discord/Slack communities
5. Create an issue in this repo

---

**Next Project:** [Log Anomaly Detection →](../project-02-log-anomaly/)

Good luck! 🚀
