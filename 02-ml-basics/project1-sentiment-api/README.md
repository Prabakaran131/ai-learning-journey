# Project 1: Customer Sentiment Analysis API

**Duration**: 2 weeks (Week 3-4)
**Difficulty**: Beginner
**Skills**: Python, scikit-learn, FastAPI, Docker, ML fundamentals

## 🎯 Project Overview

Build a production-ready REST API that analyzes customer feedback sentiment. This project bridges your backend expertise with machine learning fundamentals.

### What You'll Build
- Machine learning model to classify text sentiment (positive/negative/neutral)
- RESTful API with FastAPI
- Data preprocessing pipeline
- Model training and evaluation workflow
- Docker containerization
- Basic monitoring and logging

### Why This Project?
- **Practical**: Sentiment analysis is widely used in production
- **Backend-friendly**: Leverages your API development skills
- **ML Foundation**: Covers core supervised learning concepts
- **Deployable**: Produces a real API you can showcase

---

## 📋 Project Requirements

### Functional Requirements

1. **API Endpoints**:
   - `POST /predict` - Analyze sentiment of single text
   - `POST /predict/batch` - Analyze multiple texts
   - `GET /health` - Health check
   - `GET /metrics` - Model performance metrics

2. **Sentiment Classes**:
   - Positive
   - Negative
   - Neutral

3. **Response Format**:
   ```json
   {
     "text": "I love this product!",
     "sentiment": "positive",
     "confidence": 0.95,
     "timestamp": "2026-02-09T10:30:00Z"
   }
   ```

### Technical Requirements

- Python 3.10+
- FastAPI for API framework
- scikit-learn for ML
- Pydantic for data validation
- Docker for containerization
- Pytest for testing
- Logging for monitoring

---

## 🏗️ Project Structure

```
project1-sentiment-api/
├── data/
│   ├── raw/                    # Original datasets
│   ├── processed/              # Cleaned data
│   └── splits/                 # Train/val/test splits
├── models/
│   ├── sentiment_model.pkl     # Trained model
│   └── vectorizer.pkl          # Text vectorizer
├── src/
│   ├── __init__.py
│   ├── data/
│   │   ├── __init__.py
│   │   ├── loader.py          # Data loading
│   │   └── preprocessor.py    # Text preprocessing
│   ├── models/
│   │   ├── __init__.py
│   │   ├── trainer.py         # Model training
│   │   └── predictor.py       # Inference
│   ├── api/
│   │   ├── __init__.py
│   │   ├── main.py           # FastAPI app
│   │   ├── routes.py         # API endpoints
│   │   └── schemas.py        # Pydantic models
│   └── utils/
│       ├── __init__.py
│       ├── logger.py         # Logging setup
│       └── metrics.py        # Evaluation metrics
├── tests/
│   ├── test_preprocessor.py
│   ├── test_model.py
│   └── test_api.py
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_model_training.ipynb
│   └── 03_evaluation.ipynb
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .env.example
```

---

## 📚 Learning Path

### Week 1: Data & Model Development

#### Day 1-2: Data Collection & Exploration
**Goals**:
- Understand sentiment analysis datasets
- Explore data distributions
- Identify preprocessing needs

**Tasks**:
1. Download sentiment140 dataset or Twitter sentiment data
2. Create `notebooks/01_data_exploration.ipynb`
3. Perform exploratory data analysis (EDA)

**Code Example**:
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('data/raw/sentiment140.csv', 
                 encoding='latin-1',
                 names=['target', 'id', 'date', 'flag', 'user', 'text'])

# Basic exploration
print(f"Dataset shape: {df.shape}")
print(f"Sentiment distribution:\n{df['target'].value_counts()}")

# Visualize distribution
sns.countplot(data=df, x='target')
plt.title('Sentiment Distribution')
plt.show()

# Text length analysis
df['text_length'] = df['text'].str.len()
df.groupby('target')['text_length'].describe()
```

#### Day 3-4: Text Preprocessing
**Goals**:
- Clean and normalize text data
- Implement preprocessing pipeline
- Handle special characters, URLs, mentions

**Tasks**:
1. Create `src/data/preprocessor.py`
2. Implement cleaning functions
3. Test preprocessing pipeline

**Code Example** (`src/data/preprocessor.py`):
```python
"""Text preprocessing for sentiment analysis."""

import re
import string
from typing import List
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

class TextPreprocessor:
    """Preprocess text data for sentiment analysis."""
    
    def __init__(self, remove_stopwords: bool = True):
        self.remove_stopwords = remove_stopwords
        
        # Download required NLTK data
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt')
            nltk.download('stopwords')
        
        self.stop_words = set(stopwords.words('english'))
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text."""
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        
        # Remove user mentions
        text = re.sub(r'@\w+', '', text)
        
        # Remove hashtags
        text = re.sub(r'#\w+', '', text)
        
        # Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def remove_stopwords_from_text(self, text: str) -> str:
        """Remove common stopwords."""
        tokens = word_tokenize(text)
        filtered = [word for word in tokens if word not in self.stop_words]
        return ' '.join(filtered)
    
    def preprocess(self, text: str) -> str:
        """Apply full preprocessing pipeline."""
        text = self.clean_text(text)
        
        if self.remove_stopwords:
            text = self.remove_stopwords_from_text(text)
        
        return text
    
    def preprocess_batch(self, texts: List[str]) -> List[str]:
        """Preprocess multiple texts."""
        return [self.preprocess(text) for text in texts]


# Usage example
if __name__ == "__main__":
    preprocessor = TextPreprocessor()
    
    sample_text = "I love this product! @user Check it out at http://example.com #awesome"
    cleaned = preprocessor.preprocess(sample_text)
    print(f"Original: {sample_text}")
    print(f"Cleaned: {cleaned}")
```

#### Day 5-6: Model Training
**Goals**:
- Implement ML model for sentiment classification
- Train and evaluate model
- Save model for deployment

**Tasks**:
1. Create `src/models/trainer.py`
2. Implement training pipeline
3. Experiment with different algorithms
4. Create `notebooks/02_model_training.ipynb`

**Code Example** (`src/models/trainer.py`):
```python
"""Model training for sentiment analysis."""

import pickle
from typing import Tuple, Dict
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from sklearn.model_selection import train_test_split

class SentimentModelTrainer:
    """Train sentiment analysis models."""
    
    def __init__(self, model_type: str = 'logistic_regression'):
        self.model_type = model_type
        self.vectorizer = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 2),  # Use unigrams and bigrams
            min_df=2
        )
        self.model = self._get_model(model_type)
        
    def _get_model(self, model_type: str):
        """Get ML model based on type."""
        models = {
            'logistic_regression': LogisticRegression(
                max_iter=1000,
                random_state=42
            ),
            'naive_bayes': MultinomialNB(),
            'random_forest': RandomForestClassifier(
                n_estimators=100,
                random_state=42
            )
        }
        return models.get(model_type, models['logistic_regression'])
    
    def train(self, X_train: list, y_train: np.ndarray) -> None:
        """Train the model."""
        print(f"Training {self.model_type} model...")
        
        # Transform text to TF-IDF features
        X_train_tfidf = self.vectorizer.fit_transform(X_train)
        
        # Train model
        self.model.fit(X_train_tfidf, y_train)
        
        print("Training complete!")
    
    def evaluate(self, X_test: list, y_test: np.ndarray) -> Dict[str, float]:
        """Evaluate model performance."""
        X_test_tfidf = self.vectorizer.transform(X_test)
        y_pred = self.model.predict(X_test_tfidf)
        
        accuracy = accuracy_score(y_test, y_pred)
        precision, recall, f1, _ = precision_recall_fscore_support(
            y_test, y_pred, average='weighted'
        )
        
        metrics = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1
        }
        
        return metrics
    
    def save_model(self, model_path: str, vectorizer_path: str) -> None:
        """Save trained model and vectorizer."""
        with open(model_path, 'wb') as f:
            pickle.dump(self.model, f)
        
        with open(vectorizer_path, 'wb') as f:
            pickle.dump(self.vectorizer, f)
        
        print(f"Model saved to {model_path}")
        print(f"Vectorizer saved to {vectorizer_path}")


# Training script
if __name__ == "__main__":
    import pandas as pd
    from src.data.preprocessor import TextPreprocessor
    
    # Load data
    df = pd.read_csv('data/processed/cleaned_data.csv')
    
    # Preprocess
    preprocessor = TextPreprocessor()
    df['clean_text'] = preprocessor.preprocess_batch(df['text'].tolist())
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        df['clean_text'].tolist(),
        df['sentiment'].values,
        test_size=0.2,
        random_state=42,
        stratify=df['sentiment']
    )
    
    # Train model
    trainer = SentimentModelTrainer(model_type='logistic_regression')
    trainer.train(X_train, y_train)
    
    # Evaluate
    metrics = trainer.evaluate(X_test, y_test)
    print("\nModel Performance:")
    for metric, value in metrics.items():
        print(f"{metric}: {value:.4f}")
    
    # Save model
    trainer.save_model(
        'models/sentiment_model.pkl',
        'models/vectorizer.pkl'
    )
```

#### Day 7: Model Evaluation
**Goals**:
- Comprehensive model evaluation
- Confusion matrix analysis
- Error analysis

**Tasks**:
1. Create `notebooks/03_evaluation.ipynb`
2. Generate evaluation metrics
3. Visualize results
4. Document findings

---

### Week 2: API Development & Deployment

#### Day 8-9: FastAPI Development
**Goals**:
- Build REST API with FastAPI
- Implement request/response models
- Add input validation

**Tasks**:
1. Create `src/api/` module
2. Implement endpoints
3. Add request validation

**Code Example** (`src/api/main.py`):
```python
"""FastAPI application for sentiment analysis."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import logging

from src.models.predictor import SentimentPredictor
from src.utils.logger import setup_logger

# Setup logging
logger = setup_logger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Sentiment Analysis API",
    description="API for analyzing text sentiment",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize predictor
predictor = SentimentPredictor(
    model_path='models/sentiment_model.pkl',
    vectorizer_path='models/vectorizer.pkl'
)


# Pydantic models
class TextInput(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)


class BatchTextInput(BaseModel):
    texts: List[str] = Field(..., min_items=1, max_items=100)


class SentimentResponse(BaseModel):
    text: str
    sentiment: str
    confidence: float
    timestamp: datetime


class BatchSentimentResponse(BaseModel):
    results: List[SentimentResponse]
    total: int


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Sentiment Analysis API",
        "version": "1.0.0",
        "endpoints": {
            "predict": "/predict",
            "batch_predict": "/predict/batch",
            "health": "/health",
            "metrics": "/metrics"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "model_loaded": predictor.is_loaded()
    }


@app.post("/predict", response_model=SentimentResponse)
async def predict_sentiment(input_data: TextInput):
    """Predict sentiment for a single text."""
    try:
        result = predictor.predict(input_data.text)
        
        return SentimentResponse(
            text=input_data.text,
            sentiment=result['sentiment'],
            confidence=result['confidence'],
            timestamp=datetime.now()
        )
    
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/predict/batch", response_model=BatchSentimentResponse)
async def predict_batch(input_data: BatchTextInput):
    """Predict sentiment for multiple texts."""
    try:
        results = predictor.predict_batch(input_data.texts)
        
        responses = [
            SentimentResponse(
                text=text,
                sentiment=result['sentiment'],
                confidence=result['confidence'],
                timestamp=datetime.now()
            )
            for text, result in zip(input_data.texts, results)
        ]
        
        return BatchSentimentResponse(
            results=responses,
            total=len(responses)
        )
    
    except Exception as e:
        logger.error(f"Batch prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/metrics")
async def get_metrics():
    """Get model performance metrics."""
    # In production, these would be loaded from a database or cache
    return {
        "model_type": "Logistic Regression",
        "accuracy": 0.85,
        "precision": 0.84,
        "recall": 0.86,
        "f1_score": 0.85,
        "last_trained": "2026-02-01T00:00:00Z"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

**Code Example** (`src/models/predictor.py`):
```python
"""Sentiment prediction inference."""

import pickle
from typing import Dict, List
import numpy as np

from src.data.preprocessor import TextPreprocessor

class SentimentPredictor:
    """Make predictions with trained sentiment model."""
    
    def __init__(self, model_path: str, vectorizer_path: str):
        self.model_path = model_path
        self.vectorizer_path = vectorizer_path
        self.preprocessor = TextPreprocessor()
        self._load_model()
    
    def _load_model(self) -> None:
        """Load model and vectorizer."""
        with open(self.model_path, 'rb') as f:
            self.model = pickle.load(f)
        
        with open(self.vectorizer_path, 'rb') as f:
            self.vectorizer = pickle.load(f)
    
    def is_loaded(self) -> bool:
        """Check if model is loaded."""
        return hasattr(self, 'model') and hasattr(self, 'vectorizer')
    
    def predict(self, text: str) -> Dict[str, any]:
        """Predict sentiment for single text."""
        # Preprocess
        clean_text = self.preprocessor.preprocess(text)
        
        # Vectorize
        text_vector = self.vectorizer.transform([clean_text])
        
        # Predict
        prediction = self.model.predict(text_vector)[0]
        probability = self.model.predict_proba(text_vector)[0]
        
        # Map to sentiment labels
        sentiment_map = {0: 'negative', 1: 'neutral', 2: 'positive'}
        sentiment = sentiment_map.get(prediction, 'unknown')
        
        return {
            'sentiment': sentiment,
            'confidence': float(np.max(probability))
        }
    
    def predict_batch(self, texts: List[str]) -> List[Dict[str, any]]:
        """Predict sentiment for multiple texts."""
        return [self.predict(text) for text in texts]
```

#### Day 10-11: Testing
**Goals**:
- Write comprehensive tests
- Test all components
- Ensure code coverage

**Tasks**:
1. Create unit tests
2. Create integration tests
3. Test API endpoints

**Code Example** (`tests/test_api.py`):
```python
"""Test API endpoints."""

from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_root():
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_health_check():
    """Test health endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_predict_positive():
    """Test prediction with positive text."""
    response = client.post(
        "/predict",
        json={"text": "I love this product!"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "sentiment" in data
    assert "confidence" in data
    assert data["sentiment"] in ["positive", "negative", "neutral"]

def test_predict_batch():
    """Test batch prediction."""
    response = client.post(
        "/predict/batch",
        json={
            "texts": [
                "I love this!",
                "This is terrible",
                "It's okay"
            ]
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 3
    assert len(data["results"]) == 3

def test_invalid_input():
    """Test with invalid input."""
    response = client.post(
        "/predict",
        json={"text": ""}
    )
    assert response.status_code == 422  # Validation error
```

#### Day 12-13: Docker & Deployment
**Goals**:
- Containerize application
- Create docker-compose setup
- Document deployment

**Code Example** (`Dockerfile`):
```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download NLTK data
RUN python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Code Example** (`docker-compose.yml`):
```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./models:/app/models
      - ./logs:/app/logs
    environment:
      - MODEL_PATH=/app/models/sentiment_model.pkl
      - VECTORIZER_PATH=/app/models/vectorizer.pkl
    restart: unless-stopped
```

#### Day 14: Documentation & Presentation
**Goals**:
- Complete project documentation
- Create presentation
- Deploy to cloud (optional)

**Tasks**:
1. Write comprehensive README
2. Document API with examples
3. Create demo video/screenshots
4. Write blog post about learnings

---

## 🎓 Key Learning Outcomes

After completing this project, you will understand:

### Machine Learning Concepts
- Text preprocessing and feature extraction
- TF-IDF vectorization
- Classification algorithms (Logistic Regression, Naive Bayes)
- Model training and evaluation
- Hyperparameter tuning
- Train/validation/test splits

### Engineering Practices
- API design with FastAPI
- Input validation with Pydantic
- Error handling and logging
- Testing strategies
- Docker containerization
- Project structure and organization

### MLOps Basics
- Model serialization and loading
- Inference optimization
- Monitoring and metrics
- Deployment considerations

---

## 📊 Evaluation Criteria

Your project will be evaluated on:

1. **Model Performance** (30%)
   - Accuracy > 80%
   - Balanced precision/recall
   - Proper evaluation methodology

2. **Code Quality** (30%)
   - Clean, readable code
   - Proper documentation
   - Following best practices
   - Test coverage > 70%

3. **API Design** (20%)
   - RESTful design
   - Proper error handling
   - Input validation
   - Good documentation

4. **Deployment** (20%)
   - Working Docker container
   - Easy to run locally
   - Configuration management
   - Logging and monitoring

---

## 🚀 Next Steps After Completion

1. **Enhancements**:
   - Add authentication
   - Implement rate limiting
   - Add caching
   - Use deep learning model (BERT)
   - Add more languages

2. **Deploy to Cloud**:
   - AWS EC2/ECS
   - Google Cloud Run
   - Heroku
   - Railway

3. **Portfolio**:
   - Add to GitHub with good README
   - Write blog post
   - Create demo video
   - Share on LinkedIn

4. **Prepare for Project 2**:
   - Anomaly detection
   - Time series analysis
   - Unsupervised learning

---

## 📚 Resources

### Tutorials
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- [Text Classification Tutorial](https://realpython.com/python-keras-text-classification/)

### Datasets
- [Sentiment140](http://help.sentiment140.com/for-students)
- [IMDB Reviews](https://ai.stanford.edu/~amaas/data/sentiment/)
- [Amazon Reviews](https://nijianmo.github.io/amazon/index.html)

### Papers
- "Bag of Tricks for Efficient Text Classification" (FastText)
- "Distributed Representations of Sentences and Documents"

---

## ❓ Common Issues & Solutions

### Issue: NLTK download fails
**Solution**: Download manually
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
```

### Issue: Model takes too long to train
**Solution**: Reduce dataset size for initial experiments
```python
df_sample = df.sample(n=10000, random_state=42)
```

### Issue: API runs out of memory
**Solution**: Implement batch size limits and streaming

---

## ✅ Completion Checklist

- [ ] Data collected and explored
- [ ] Preprocessing pipeline implemented
- [ ] Model trained and evaluated (accuracy > 80%)
- [ ] API endpoints implemented
- [ ] Tests written (coverage > 70%)
- [ ] Docker container working
- [ ] Documentation complete
- [ ] Project deployed/demo ready
- [ ] Code pushed to GitHub
- [ ] Blog post/presentation created

---

**Start Date**: _____________
**Target Completion**: _____________
**Actual Completion**: _____________

Good luck! This project will give you a solid foundation in both ML and production deployment. 🚀
