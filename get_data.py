import pandas as pd

# download the Titanic passengers data from the internet and save it
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)
df.to_csv("titanic.csv", index=False)

print("saved", len(df), "passengers to titanic.csv")
