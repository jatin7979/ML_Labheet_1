18. Save DataFrame to CSV and Read Back

df.to_csv("saved_data.csv", index=False)
df_loaded = pd.read_csv("saved_data.csv")
print(df_loaded.head())
