# Questions & Learnings

Document your questions, solutions, and key learnings as you progress through your AI engineering journey.

---

## How to Use This Document

1. **Ask Questions**: Write down anything you don't understand
2. **Research**: Try to find answers (Google, Stack Overflow, documentation)
3. **Document Solutions**: Record what you learned
4. **Review**: Come back to review your learnings weekly

This document will be incredibly valuable for:
- Interview preparation
- Blog post ideas
- Understanding your growth
- Helping others with similar questions

---

## Week 1: Python Fundamentals

### Questions

#### Q1: [Question Title]
**Date**: 
**Status**: ⬜ Open | ⬜ Researching | ⬜ Resolved

**Question**: 

**Context**: 

**What I've Tried**: 

**Solution/Answer**: 

**Resources**: 
- 

**Key Takeaway**: 

---

### Key Learnings

**NumPy Broadcasting**:
- 

**Pandas Performance**:
- 

**Visualization Best Practices**:
- 

---

## Week 2-3: Sentiment Analysis API

### Questions

#### Q: How to handle class imbalance in sentiment data?
**Status**: ⬜ Resolved

**Question**: My dataset has 70% positive, 20% negative, and 10% neutral. How should I handle this?

**Solution**: 
- Use stratified train-test split
- Try class weights in model: `class_weight='balanced'`
- Consider SMOTE for oversampling minority class
- Use appropriate metrics (F1, precision-recall instead of just accuracy)

**Resources**:
- https://scikit-learn.org/stable/modules/generated/sklearn.utils.class_weight.compute_class_weight.html

---

#### Q: TF-IDF vs Word2Vec vs BERT?
**Status**: ⬜ Resolved

**Question**: When should I use each approach?

**Answer**:
- **TF-IDF**: Great for baseline, fast, interpretable. Use for Project 1.
- **Word2Vec**: Captures semantic meaning, good for similarity tasks
- **BERT**: State-of-the-art but slower and more complex. Use for Project 3.

**Key Takeaway**: Start simple (TF-IDF), then increase complexity if needed.

---

### Key Learnings

**FastAPI Best Practices**:
- Always use Pydantic for request/response validation
- Implement proper error handling with HTTPException
- Use dependency injection for shared resources (like model loading)
- Add CORS middleware for frontend integration

**Model Deployment Lessons**:
- Pickle models carefully (versions matter!)
- Always include preprocessing in inference pipeline
- Log everything for debugging
- Test with edge cases (empty strings, special characters)

---

## Week 4-5: Log Anomaly Detection

### Questions

#### Q: 
**Date**: 
**Status**: ⬜ Open

**Question**: 

**Solution**: 

---

### Key Learnings

**Unsupervised Learning**:
- 

**Time Series Features**:
- 

---

## Week 6-7: RAG Documentation Assistant

### Questions

#### Q: 
**Date**: 
**Status**: ⬜ Open

**Question**: 

**Solution**: 

---

### Key Learnings

**Vector Databases**:
- 

**LLM Prompting**:
- 

**RAG Architecture**:
- 

---

## Week 8-9: ML Monitoring Dashboard

### Questions

#### Q: 
**Date**: 
**Status**: ⬜ Open

**Question**: 

**Solution**: 

---

### Key Learnings

**MLOps Practices**:
- 

**Model Monitoring**:
- 

**A/B Testing**:
- 

---

## General ML/AI Concepts

### Fundamental Concepts to Master

**Supervised Learning**:
- Classification vs Regression
- Training, validation, test splits
- Overfitting vs underfitting
- Regularization techniques

**Model Evaluation**:
- Accuracy, Precision, Recall, F1
- Confusion matrix interpretation
- ROC curves and AUC
- When to use which metric

**Feature Engineering**:
- Normalization vs standardization
- One-hot encoding vs label encoding
- Feature selection techniques
- Creating interaction features

**Optimization**:
- Gradient descent variants
- Learning rate scheduling
- Batch size effects
- Early stopping

---

## Python & Engineering

### Code Quality
- PEP 8 style guide
- Type hints for better code
- Writing good docstrings
- Unit testing best practices

### Performance
- Vectorization with NumPy
- Pandas optimization tips
- Memory management
- Profiling code

### Git & Collaboration
- Meaningful commit messages
- Branching strategies
- Code review practices
- Documentation standards

---

## Interview Preparation

### Technical Concepts to Review

**ML Algorithms**:
- [ ] Linear Regression
- [ ] Logistic Regression
- [ ] Decision Trees
- [ ] Random Forests
- [ ] Neural Networks
- [ ] Clustering (K-means)
- [ ] Dimensionality Reduction (PCA)

**Deep Learning**:
- [ ] Backpropagation
- [ ] Activation functions
- [ ] Optimization algorithms
- [ ] Regularization techniques
- [ ] CNN architecture
- [ ] RNN/LSTM
- [ ] Transformers

**MLOps**:
- [ ] Model versioning
- [ ] A/B testing
- [ ] Model monitoring
- [ ] Feature stores
- [ ] CI/CD for ML

### Common Interview Questions

**Q: Explain bias-variance tradeoff**
**A**: 
- High bias: Model too simple, underfitting
- High variance: Model too complex, overfitting
- Goal: Find sweet spot between the two
- Techniques: Cross-validation, regularization, ensemble methods

**Q: How do you handle imbalanced datasets?**
**A**: 
1. Use appropriate metrics (F1, precision-recall)
2. Class weighting in loss function
3. Resampling (SMOTE, undersampling)
4. Ensemble methods
5. Anomaly detection approach

**Q: Difference between L1 and L2 regularization?**
**A**: 
- L1 (Lasso): Absolute values, creates sparse models (feature selection)
- L2 (Ridge): Squared values, shrinks coefficients but doesn't zero them
- Elastic Net: Combination of both

---

## Resources That Helped

### Most Useful
- 

### Communities
- 

### Blogs to Follow
- 

### YouTube Channels
- 

---

## Mistakes Made & Lessons Learned

### Week 1
**Mistake**: 

**Lesson**: 

### Week 2-3
**Mistake**: 

**Lesson**: 

---

## Ideas for Future Projects

- 
- 
- 

---

## Quick Reference

### Python One-Liners

```python
# Split data
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Normalize data
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Save model
import pickle
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

# Load model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)
```

### Common Errors & Solutions

**Error**: `ModuleNotFoundError: No module named 'sklearn'`
**Solution**: Make sure virtual environment is activated and scikit-learn is installed

**Error**: `ValueError: could not convert string to float`
**Solution**: Data needs preprocessing, check for non-numeric values

**Error**: `IndexError: list index out of range`
**Solution**: Check array dimensions and indexing logic

---

## Progress Reflection

### What I'm Proud Of
- 

### What I Need to Improve
- 

### Next Focus Areas
- 

---

**Last Updated**: [Date]

Keep this document updated! Future you will thank present you. 📝
