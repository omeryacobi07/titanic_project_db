import joblib
import pandas as pd

# load the saved model from the file
model = joblib.load("model.pkl")

# new passengers that are not in titanic.csv
# Pclass: 1/2/3, Sex: 0 = male, 1 = female, Age, Fare
new_people = pd.DataFrame([
    [1, 1, 25, 100],   # woman, first class
    [3, 0, 30, 8],     # man, third class
    [2, 0, 6, 20],     # boy, second class
    [3, 1, 40, 15],    # woman, third class
    [1, 0, 60, 80],    # old man, first class
], columns=["Pclass", "Sex", "Age", "Fare"])

predictions = model.predict(new_people)

for person, p in zip(new_people.values.tolist(), predictions):
    print(person, "->", "Survived" if p == 1 else "Died")
