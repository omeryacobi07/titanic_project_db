import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay

# read the data
df = pd.read_csv("titanic.csv")
df["Sex"] = df["Sex"].map({"male": 0, "female": 1})
df["Age"] = df["Age"].fillna(df["Age"].median())

X = df[["Pclass", "Sex", "Age", "Fare"]]
y = df["Survived"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

# train the model
model = DecisionTreeClassifier(max_depth=4, random_state=1)
model.fit(X_train, y_train)

# accuracy = correct predictions / all predictions
pred = model.predict(X_test)
correct = (pred == y_test).sum()
acc = accuracy_score(y_test, pred)
print("correct:", correct, "out of", len(y_test))
print("accuracy:", round(acc * 100, 1), "%")

# chart
cm = confusion_matrix(y_test, pred)
ConfusionMatrixDisplay(cm, display_labels=["Died", "Survived"]).plot(cmap="Blues")
plt.title("Accuracy = " + str(correct) + "/" + str(len(y_test)) + " = " + str(round(acc * 100, 1)) + "%")
plt.savefig("chart.png")
plt.show()

joblib.dump(model, "model.pkl")

# test on new passengers that are not in the file
new_people = pd.DataFrame([
    [1, 1, 25, 100],   # first class, woman, 25
    [3, 0, 30, 8],     # third class, man, 30
    [2, 0, 6, 20],     # second class, boy, 6
], columns=["Pclass", "Sex", "Age", "Fare"])

for person, p in zip(new_people.values.tolist(), model.predict(new_people)):
    print(person, "->", "Survived" if p == 1 else "Died")
