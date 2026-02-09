# Quick Start Guide - Get Started Today!

Complete these steps to begin your AI engineering journey RIGHT NOW.

## 🚀 30-Minute Setup

### Step 1: Check Python Installation
```bash
python --version

# Should show 3.9 or higher
```

### Step 2: Create Your Workspace
```bash
# Navigate to your preferred location
cd ~
mkdir ai-learning-journey
cd ai-learning-journey

# Initialize git
git init
```

### Step 3: Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Your terminal should now show (venv)
```

### Step 4: Install Essential Packages
```bash
# Create minimal requirements file for Week 1
cat > requirements-week1.txt << EOF
numpy>=1.24.0
pandas>=2.0.0
matplotlib>=3.7.0
jupyter>=1.0.0
EOF

pip install -r requirements-week1.txt
```

### Step 5: Verify Installation
```bash
python -c "import numpy, pandas, matplotlib; print('✅ Setup successful!')"

```

### Step 6: Launch Jupyter
```bash
jupyter notebook
# Browser should open automatically
```

## 📚 Day 1 Challenge (2-3 hours)

### Create Your First Notebook

In Jupyter, create a new notebook called `day1-numpy-basics.ipynb` and complete this:

```python
import numpy as np
import matplotlib.pyplot as plt

# Challenge 1: Array Operations
print("=== Challenge 1: Array Operations ===")
data = np.array([23, 45, 12, 78, 34, 56, 89, 23, 67])

# TODO: Calculate and print:
# - Mean
# - Median
# - Standard deviation
# - Values above mean

# Challenge 2: Matrix Operations
print("\n=== Challenge 2: Matrix Operations ===")
matrix = np.random.randint(1, 100, size=(5, 5))

# TODO:
# - Print the matrix
# - Calculate row sums
# - Calculate column means
# - Find maximum value and its position

# Challenge 3: Real-world Scenario
print("\n=== Challenge 3: Sales Analysis ===")
# Daily sales data for a week
sales = np.array([1200, 1500, 980, 2100, 1800, 2500, 2200])
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

# TODO:
# - Calculate total weekly sales
# - Find best and worst sales days
# - Calculate 3-day moving average
# - Plot the sales trend

# Challenge 4: Data Generation
print("\n=== Challenge 4: Simulate Data ===")
# Generate 1000 random temperatures (°C) with mean=25, std=5
# TODO:
# - Generate the data
# - Calculate statistics
# - Plot histogram
# - Identify outliers (> 2 std from mean)
```

## 🎯 By End of Day 1, You Should:

- ✅ Have Python environment set up
- ✅ Understand NumPy array basics
- ✅ Be able to perform array operations
- ✅ Create simple visualizations
- ✅ Complete the 4 challenges above

## 📅 Week 1 Daily Plan

### Day 2: Pandas Basics
- DataFrames and Series
- Loading CSV files
- Data filtering and selection

### Day 3: Data Cleaning
- Handling missing values
- Removing duplicates
- Data type conversion

### Day 4: Data Visualization
- Matplotlib basics
- Seaborn introduction
- Creating meaningful plots

### Day 5: Mini Project
- Load real dataset
- Clean and explore data
- Create analysis report

## 💡 Pro Tips from a Backend Engineer

1. **Treat it like production code**: Use git commits, write clean code
2. **Test as you go**: Write simple assertions to verify your work
3. **Document everything**: Add comments explaining your thought process
4. **Connect to Java concepts**: 
   - NumPy arrays ≈ Java arrays but way more powerful
   - Pandas DataFrame ≈ List of Java objects
   - Vectorization ≈ Stream operations but faster

## 🆘 Quick Troubleshooting

**"Command not found: python"**
→ Try `python3` instead

**"pip: command not found"**
→ Use `python -m pip` instead of just `pip`

**"ModuleNotFoundError"**
→ Make sure your virtual environment is activated

**Jupyter won't start**
→ Run `pip install jupyter` again

## 🎓 Learning Resources for Week 1

- [NumPy Quickstart](https://numpy.org/doc/stable/user/quickstart.html)
- [Real Python: NumPy Tutorial](https://realpython.com/numpy-tutorial/)
- Practice: Do 2-3 easy problems on HackerRank Python track

## ✅ Commit Your Work

```bash
git add .
git commit -m "Day 1 complete: NumPy basics and challenges"
```

---

**Next**: After completing Day 1, open `01-python-fundamentals/README.md` for Day 2 plan.

**Questions?** Remember: The best way to learn is by doing. Don't worry about perfection - just start coding!

You've got this! 🚀
