# Project 1: Sentiment Analysis API

**Status:** 🔴 Not Started  
**Estimated Time:** 2 weeks (Week 3-4 of learning path)  
**Difficulty:** Intermediate

## 🎯 Project Overview

Build a production-ready REST API that analyzes sentiment from text (customer reviews, feedback, social media posts). This project combines machine learning with backend engineering - perfect for a Java backend developer transitioning to AI.

## 🏗️ Architecture

```
sentiment-api/
├── data/
│   ├── raw/              # Original datasets
│   ├── processed/        # Cleaned and preprocessed data
│   └── README.md
├── models/
│   ├── sentiment_model.pkl
│   ├── vectorizer.pkl
│   └── model_metadata.json
├── src/
│   ├── __init__.py
│   ├── config.py         # Configuration settings
│   ├── preprocessing.py  # Text preprocessing functions
│   ├── training.py       # Model training script
│   ├── inference.py      # Prediction logic
│   └── api.py           # FastAPI application
├── tests/
│   ├── test_preprocessing.py
│   ├── test_model.py
│   └── test_api.py
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_model_training.ipynb
│   └── 03_model_evaluation.ipynb
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .env.example
```

## 📋 Requirements

### Functional Requirements
1. **Text Preprocessing**
   - Lowercase conversion
   - Remove special characters and URLs
   - Tokenization
   - Stop word removal (optional)
   - TF-IDF vectorization

2. **Model Training**
   - Train multiple classifiers:
     - Logistic Regression (baseline)
     - Random Forest
     - Support Vector Machine
   - Compare performance
   - Select best model
   - Save trained model and vectorizer

3. **API Endpoints**
   ```
   POST /api/v1/predict
   - Input: {"text": "This product is amazing!"}
   - Output: {"sentiment": "positive", "confidence": 0.92}

   POST /api/v1/predict-batch
   - Input: {"texts": ["Great!", "Terrible product"]}
   - Output: [{"sentiment": "positive", "confidence": 0.95}, ...]

   GET /api/v1/health
   - Output: {"status": "healthy", "model_loaded": true}

   GET /api/v1/model-info
   - Output: {"model_type": "LogisticRegression", "accuracy": 0.87, ...}
   ```

4. **Data Validation**
   - Input validation using Pydantic
   - Maximum text length check
   - Proper error messages

5. **Logging**
   - Request/response logging
   - Model prediction logging
   - Error logging

### Non-Functional Requirements
- Model accuracy: >85% on test set
- API response time: <100ms for single prediction
- Unit test coverage: >80%
- Proper documentation
- Containerized deployment

## 🗄️ Dataset Options

Choose one:
1. **IMDB Movie Reviews** (Recommended for beginners)
   - 50,000 reviews labeled as positive/negative
   - Download: https://www.kaggle.com/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews

2. **Twitter Sentiment Analysis**
   - https://www.kaggle.com/kazanova/sentiment140

3. **Amazon Product Reviews**
   - https://www.kaggle.com/bittlingmayer/amazonreviews

## 🛠️ Tech Stack

- **ML:** scikit-learn, pandas, numpy
- **API:** FastAPI, Pydantic, uvicorn
- **Testing:** pytest, pytest-cov
- **Deployment:** Docker, docker-compose
- **Logging:** Python logging module
- **Version Control:** Git

## 📝 Implementation Steps

### Phase 1: Data Exploration & Preprocessing (Days 1-2)

**Tasks:**
1. Download and load dataset
2. Exploratory Data Analysis (EDA):
   - Check data distribution
   - Analyze text lengths
   - Look for imbalanced classes
   - Find common words per sentiment
3. Create preprocessing pipeline
4. Split data (train: 70%, val: 15%, test: 15%)

**Deliverable:** `notebooks/01_data_exploration.ipynb`

### Phase 2: Model Training & Evaluation (Days 3-4)

**Tasks:**
1. Implement text preprocessing functions
2. Create TF-IDF vectorizer
3. Train baseline Logistic Regression model
4. Train Random Forest model
5. Train SVM model
6. Compare models using:
   - Accuracy
   - Precision, Recall, F1-score
   - Confusion Matrix
   - ROC-AUC curve
7. Perform hyperparameter tuning on best model
8. Save final model and vectorizer

**Deliverable:** `notebooks/02_model_training.ipynb`, trained model files

### Phase 3: API Development (Days 5-7)

**Tasks:**
1. Set up FastAPI project structure
2. Implement model loading
3. Create prediction endpoint
4. Add input validation
5. Implement batch prediction
6. Add health check endpoint
7. Add model info endpoint
8. Implement logging

**Deliverable:** Working API with all endpoints

### Phase 4: Testing (Days 8-9)

**Tasks:**
1. Write unit tests for preprocessing
2. Write unit tests for model inference
3. Write integration tests for API
4. Achieve >80% code coverage
5. Test edge cases

**Deliverable:** Complete test suite

### Phase 5: Deployment (Days 10-11)

**Tasks:**
1. Create Dockerfile
2. Create docker-compose.yml
3. Build and test Docker image
4. Document deployment process
5. Create environment variable template

**Deliverable:** Containerized application

### Phase 6: Documentation & Polish (Days 12-14)

**Tasks:**
1. Write comprehensive README
2. Add API documentation (OpenAPI/Swagger)
3. Create usage examples
4. Add performance benchmarks
5. Clean up code
6. Final testing

**Deliverable:** Production-ready project

## 🧪 Testing Strategy

### Unit Tests
```python
# tests/test_preprocessing.py
def test_clean_text():
    text = "This is GREAT!!! http://example.com"
    cleaned = clean_text(text)
    assert cleaned == "this is great"

def test_empty_text():
    with pytest.raises(ValueError):
        clean_text("")
```

### Integration Tests
```python
# tests/test_api.py
def test_predict_endpoint():
    response = client.post("/api/v1/predict", 
                           json={"text": "I love this!"})
    assert response.status_code == 200
    assert response.json()["sentiment"] in ["positive", "negative"]
```

## 📊 Success Metrics

- [ ] Model accuracy >85%
- [ ] API response time <100ms
- [ ] Test coverage >80%
- [ ] All endpoints working
- [ ] Docker build successful
- [ ] Documentation complete

## 🎓 Learning Outcomes

By completing this project, you will learn:
- Data preprocessing for NLP
- Training and evaluating ML models
- Building REST APIs with FastAPI
- Model serialization and deployment
- Writing tests for ML systems
- Containerizing ML applications
- Production ML best practices

## 🔗 Resources

### Tutorials
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Scikit-learn Text Feature Extraction](https://scikit-learn.org/stable/tutorial/text_analytics/working_with_text_data.html)
- [Docker for Python Developers](https://docs.docker.com/language/python/)

### Documentation
- [scikit-learn API](https://scikit-learn.org/stable/modules/classes.html)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Pydantic Validation](https://docs.pydantic.dev/)

## 💡 Tips for Backend Engineers

1. **Think in terms of services:** The API is just like any backend service you've built
2. **Apply your testing knowledge:** Same principles as Java unit tests
3. **Use design patterns:** Singleton for model loading, Factory for model selection
4. **Consider scalability:** Think about caching predictions, load balancing
5. **Monitor performance:** Add metrics just like you would for any backend service

## 🚀 Next Steps

After completing this project:
1. Deploy to cloud (AWS, GCP, or Azure)
2. Add authentication
3. Implement caching (Redis)
4. Add monitoring (Prometheus + Grafana)
5. Create a simple frontend
6. Try other ML models (BERT, etc.)

## 📝 Submission Checklist

- [ ] All code committed to GitHub
- [ ] README with setup instructions
- [ ] Tests passing with >80% coverage
- [ ] Docker image builds successfully
- [ ] API documentation (Swagger UI)
- [ ] Performance benchmarks documented
- [ ] Model metrics documented

---

**Ready to start?** Begin with Phase 1: Data Exploration!
