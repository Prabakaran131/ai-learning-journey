"""
Python Fundamentals - Practice Exercises
Complete these exercises to reinforce your Python basics.
"""

# ============================================================================
# SECTION 1: Data Structures and List Comprehensions
# ============================================================================

def exercise_1_list_comprehension():
    """
    Create a list of squares for numbers 1-10 using list comprehension.
    Then filter only even squares.
    """
    # TODO: Implement
    squares = []  # Your list comprehension here
    even_squares = []  # Filter even squares
    return squares, even_squares


def exercise_2_dictionary_operations():
    """
    Given a list of tuples (name, score), create a dictionary and:
    1. Find the highest score
    2. Find all students with score > 80
    3. Calculate average score
    """
    students = [
        ("Alice", 92),
        ("Bob", 78),
        ("Charlie", 85),
        ("Diana", 95),
        ("Eve", 88)
    ]
    
    # TODO: Implement
    student_dict = {}
    highest_score = 0
    high_achievers = []
    average_score = 0
    
    return student_dict, highest_score, high_achievers, average_score


# ============================================================================
# SECTION 2: Functions and Lambda Expressions
# ============================================================================

def exercise_3_lambda_and_map():
    """
    Use lambda and map to:
    1. Convert temperatures from Celsius to Fahrenheit
    2. Filter temperatures above 80°F
    """
    celsius_temps = [0, 10, 20, 25, 30, 35, 40]
    
    # TODO: Implement using lambda and map/filter
    fahrenheit_temps = []
    hot_temps = []
    
    return fahrenheit_temps, hot_temps


def exercise_4_decorator():
    """
    Create a decorator that measures execution time of a function.
    """
    import time
    
    # TODO: Implement timer decorator
    def timer_decorator(func):
        def wrapper(*args, **kwargs):
            # Your code here
            pass
        return wrapper
    
    @timer_decorator
    def slow_function():
        time.sleep(1)
        return "Done"
    
    return slow_function


# ============================================================================
# SECTION 3: Object-Oriented Programming
# ============================================================================

class DataProcessor:
    """
    Create a class that processes numerical data.
    
    Attributes:
        data (list): List of numbers
    
    Methods:
        mean(): Calculate mean
        median(): Calculate median
        std(): Calculate standard deviation
        filter_outliers(threshold): Remove outliers beyond threshold std devs
    """
    
    def __init__(self, data):
        # TODO: Implement
        pass
    
    def mean(self):
        # TODO: Implement
        pass
    
    def median(self):
        # TODO: Implement
        pass
    
    def std(self):
        # TODO: Implement
        pass
    
    def filter_outliers(self, threshold=2):
        # TODO: Implement
        pass


# ============================================================================
# SECTION 4: File I/O
# ============================================================================

def exercise_5_file_operations():
    """
    1. Read a CSV file
    2. Parse the data
    3. Calculate statistics
    4. Write results to a new file
    """
    # TODO: Implement
    pass


# ============================================================================
# SECTION 5: Error Handling
# ============================================================================

def exercise_6_error_handling(numbers, divisor):
    """
    Safely divide all numbers by divisor.
    Handle potential errors:
    - ZeroDivisionError
    - TypeError
    - ValueError
    
    Return a list of results or error messages.
    """
    results = []
    
    # TODO: Implement with proper error handling
    
    return results


# ============================================================================
# BONUS: Real-world Problem
# ============================================================================

def exercise_7_log_parser(log_file_content):
    """
    Parse application logs and extract:
    1. Number of ERROR messages
    2. Most common error type
    3. Timestamp of first and last error
    
    Log format: "2024-02-09 10:30:45 [ERROR] NullPointerException: ..."
    """
    
    # TODO: Implement
    error_count = 0
    most_common_error = ""
    first_error_time = ""
    last_error_time = ""
    
    return {
        "error_count": error_count,
        "most_common_error": most_common_error,
        "first_error_time": first_error_time,
        "last_error_time": last_error_time
    }


# ============================================================================
# TESTS (Run these to check your solutions)
# ============================================================================

if __name__ == "__main__":
    print("Running Python Fundamentals Exercises...")
    print("=" * 60)
    
    # Test Exercise 1
    print("\nExercise 1: List Comprehensions")
    squares, even_squares = exercise_1_list_comprehension()
    print(f"Squares: {squares}")
    print(f"Even squares: {even_squares}")
    
    # Test Exercise 2
    print("\nExercise 2: Dictionary Operations")
    result = exercise_2_dictionary_operations()
    print(f"Results: {result}")
    
    # Test Exercise 3
    print("\nExercise 3: Lambda and Map")
    fahrenheit, hot = exercise_3_lambda_and_map()
    print(f"Fahrenheit temps: {fahrenheit}")
    print(f"Hot temps (>80°F): {hot}")
    
    # Test Exercise 6
    print("\nExercise 6: Error Handling")
    test_numbers = [10, 20, "30", 40]
    results = exercise_6_error_handling(test_numbers, 5)
    print(f"Division results: {results}")
    
    print("\n" + "=" * 60)
    print("Complete all TODOs and run tests again!")
