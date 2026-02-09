# Phase 2: Machine Learning Basics

**Duration:** Week 3-5  
**Goal:** Master classical machine learning algorithms and build first production project

## Learning Objectives

- [ ] Understand supervised and unsupervised learning
- [ ] Implement classification and regression models
- [ ] Master feature engineering and selection
- [ ] Learn model evaluation and validation techniques
- [ ] Build and deploy a complete ML API

## Topics Covered

### Week 3: Supervised Learning - Regression
1. **Linear Regression**
   - Simple and multiple linear regression
   - Cost functions and gradient descent
   - Regularization (Ridge, Lasso)
   - Polynomial features

2. **Model Evaluation**
   - Train/test split
   - Cross-validation
   - Metrics: MSE, RMSE, MAE, R²

### Week 4: Supervised Learning - Classification
1. **Classification Algorithms**
   - Logistic Regression
   - Decision Trees
   - Random Forests
   - Support Vector Machines (SVM)
   - k-Nearest Neighbors (k-NN)

2. **Evaluation Metrics**
   - Accuracy, Precision, Recall, F1-Score
   - Confusion Matrix
   - ROC-AUC curve
   - Cross-validation strategies

3. **Feature Engineering**
   - Encoding categorical variables
   - Feature scaling and normalization
   - Handling missing values
   - Feature selection techniques

### Week 5: Unsupervised Learning & Project
1. **Clustering & Dimensionality Reduction**
   - K-Means clustering
   - Hierarchical clustering
   - PCA (Principal Component Analysis)
   - t-SNE for visualization

2. **Project 1: Sentiment Analysis API**
   - Build complete ML pipeline
   - Model training and evaluation
   - REST API with FastAPI
   - Docker containerization
   - Basic testing

## Project 1: Sentiment Analysis API

### Overview
Build a production-ready REST API that analyzes sentiment from customer reviews or feedback.

### Tech Stack
- **ML:** scikit-learn, pandas, numpy
- **API:** FastAPI, Pydantic
- **Deployment:** Docker
- **Testing:** pytest

### Architecture
```
sentiment-api/
├── data/
│   ├── raw/
│   └── processed/
├── models/
│   └── sentiment_model.pkl
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── training.py
│   ├── inference.py
│   └── api.py
├── tests/
│   ├── test_preprocessing.py
│   ├── test_model.py
│   └── test_api.py
├── notebooks/
│   └── exploration.ipynb
├── Dockerfile
├── requirements.txt
└── README.md
```

### Requirements
1. **Data Collection:** Use IMDB reviews or Twitter sentiment dataset
2. **Preprocessing:** Clean text, tokenization, TF-IDF vectorization
3. **Model:** Train multiple classifiers (Logistic Regression, Random Forest, SVM)
4. **API Endpoints:**
   - `POST /predict` - Predict sentiment for single text
   - `POST /predict-batch` - Predict sentiment for multiple texts
   - `GET /health` - Health check
   - `GET /model-info` - Model metadata

5. **Features:**
   - Input validation with Pydantic
   - Proper error handling
   - Logging
   - Unit tests
   - Docker containerization

### Deliverables
- [ ] Trained model with >85% accuracy
- [ ] Working REST API
- [ ] Unit tests with >80% coverage
- [ ] Dockerfile and docker-compose
- [ ] Documentation (README, API docs)

## Exercises

### Exercise 1: Titanic Survival Prediction
- Load Titanic dataset
- Perform EDA
- Feature engineering
- Train multiple classifiers
- Compare model performance

### Exercise 2: House Price Prediction
- Regression problem
- Feature selection
- Regularization techniques
- Hyperparameter tuning

### Exercise 3: Customer Segmentation
- Use K-means clustering
- Determine optimal number of clusters
- Visualize segments
- Interpret business insights

## Resources

### Courses
- [Scikit-learn Tutorial](https://scikit-learn.org/stable/tutorial/index.html)
- [Andrew Ng's ML Course](https://www.coursera.org/learn/machine-learning)
- [Fast.ai Intro to ML](https://course.fast.ai/)

### Books
- "Hands-On Machine Learning" by Aurélien Géron (Chapters 1-9)
- "Python Machine Learning" by Sebastian Raschka

### Practice
- Kaggle: Titanic, House Prices competitions
- UCI ML Repository datasets

## Key Concepts

### Bias-Variance Tradeoff
- Underfitting vs Overfitting
- Model complexity
- Regularization techniques

### Feature Engineering
- Domain knowledge application
- Creating interaction features
- Handling categorical variables
- Feature scaling importance

### Model Selection
- Cross-validation strategies
- Grid search vs Random search
- Ensemble methods

## Success Criteria

By the end of this phase, you should be able to:
- ✅ Build and evaluate ML models using scikit-learn
- ✅ Perform feature engineering and selection
- ✅ Deploy ML models via REST API
- ✅ Write unit tests for ML code
- ✅ Containerize ML applications

## Next Steps

Move to **Phase 3: Deep Learning** where you'll learn neural networks and PyTorch.
