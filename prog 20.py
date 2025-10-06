20. Read Dataset from Online Source

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
df_url = pd.read_csv(url)
print(df_url.head())
