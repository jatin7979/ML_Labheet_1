1. Install the Latest Version of Python
Go to: https://www.python.org/downloads/

Download and run the installer.

Ensure you check the box “Add Python to PATH” before installing.

2. Set Up a Virtual Environment

python -m venv ds_env
cd ds_env
pip install numpy pandas matplotlib scikit-learn jupyter

3. Install Jupyter Notebook & Run It

pip install notebook
jupyter notebook

print("Jupyter is working!")

4. Install Anaconda and Launch Jupyter

Download from: https://www.anaconda.com/products/distribution

Install it.

Open Anaconda Navigator, click Launch on Jupyter Notebook.

5. Create a Python File in PyCharm or VS Code

print("Hello, Data Science")

6. Create a Jupyter Notebook with 3 Markdown and 3 Code Cells

import numpy as np
print("NumPy imported")

import pandas as pd
print("Pandas imported")

import matplotlib.pyplot as plt
print("Matplotlib imported")
