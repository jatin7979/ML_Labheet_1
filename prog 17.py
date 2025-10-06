17. Load Diabetes Dataset (Scikit-learn)

from sklearn.datasets import load_diabetes
import pandas as pd

diabetes = load_diabetes()
df_diabetes = pd.DataFrame(data=diabetes.data, columns=diabetes.feature_names)

print(df_diabetes.head())
