#!/usr/bin/env python3
"""
Setup Verification Script
Checks that your environment is properly configured for AI/ML learning
"""

import sys
from importlib import import_module

def check_python_version():
    """Check if Python version is 3.10 or higher"""
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 10:
        print("✅ Python version is compatible")
        return True
    else:
        print("❌ Python 3.10 or higher is required")
        return False

def check_package(package_name, import_name=None, version_attr='__version__'):
    """Check if a package is installed and optionally show version"""
    if import_name is None:
        import_name = package_name
    
    try:
        module = import_module(import_name)
        version = getattr(module, version_attr, 'unknown')
        print(f"✅ {package_name:20s} {version}")
        return True
    except ImportError:
        print(f"❌ {package_name:20s} NOT INSTALLED")
        return False

def main():
    print("="*60)
    print("AI Learning Journey - Setup Verification")
    print("="*60)
    print()
    
    # Check Python version
    python_ok = check_python_version()
    print()
    
    # Core packages
    print("Checking core packages:")
    print("-"*60)
    
    core_packages = [
        ('numpy', 'numpy'),
        ('pandas', 'pandas'),
        ('matplotlib', 'matplotlib'),
        ('seaborn', 'seaborn'),
        ('scipy', 'scipy'),
    ]
    
    core_ok = all(check_package(pkg, imp) for pkg, imp in core_packages)
    print()
    
    # ML packages
    print("Checking machine learning packages:")
    print("-"*60)
    
    ml_packages = [
        ('scikit-learn', 'sklearn'),
        ('jupyter', 'jupyter'),
        ('notebook', 'notebook'),
    ]
    
    ml_ok = all(check_package(pkg, imp) for pkg, imp in ml_packages)
    print()
    
    # Optional packages (don't fail if missing)
    print("Checking optional packages (install when needed):")
    print("-"*60)
    
    optional_packages = [
        ('pytorch', 'torch'),
        ('transformers', 'transformers'),
        ('fastapi', 'fastapi'),
        ('mlflow', 'mlflow'),
    ]
    
    for pkg, imp in optional_packages:
        check_package(pkg, imp)
    print()
    
    # Summary
    print("="*60)
    print("Summary:")
    print("="*60)
    
    if python_ok and core_ok and ml_ok:
        print("✅ Your environment is ready!")
        print("\nNext steps:")
        print("1. cd 01-python-fundamentals")
        print("2. jupyter notebook")
        print("3. Open 00_getting_started.ipynb")
        print("\nHappy learning! 🚀")
        return 0
    else:
        print("⚠️  Some packages are missing")
        print("\nTo install missing packages:")
        print("pip install numpy pandas matplotlib seaborn scipy scikit-learn jupyter")
        print("\nOr install from requirements.txt:")
        print("pip install -r requirements.txt")
        return 1

if __name__ == '__main__':
    sys.exit(main())
