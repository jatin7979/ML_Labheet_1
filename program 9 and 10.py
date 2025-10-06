9. Configure Jupyter Notebook to show plots inline using %matplotlib inline.

%matplotlib inline
import matplotlib.pyplot as plt
plt.plot([1, 2, 3], [4, 5, 6])

10. Write a Python script to verify successful import of NumPy, Pandas, Matplotlib, and Scikit-
learn.

try:
    import numpy
    import pandas
    import matplotlib
    import sklearn
    print("All libraries imported successfully!")
except ImportError as e:
    print("Import failed:", e)

