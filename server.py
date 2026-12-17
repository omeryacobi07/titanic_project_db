from fastapi import FastAPI
import joblib
import pandas as pd
import sqlite3
from datetime import datetime

app = FastAPI()
model = joblib.load("model.pkl")


@app.get("/")
def home():
    return {"message": "Titanic survival prediction API. Use /predict?pclass=1&sex=female&age=25&fare=100 or /history"}


# create the database and the table (only the first time)
conn = sqlite3.connect("predictions.db")
conn.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    time TEXT,
    pclass INTEGER,
    sex TEXT,
    age REAL,
    fare REAL,
    prediction TEXT
)
""")
conn.commit()
conn.close()


@app.get("/predict")
def predict(pclass: int, sex: str, age: float, fare: float):
    s = 1 if sex == "female" else 0
    person = pd.DataFrame([[pclass, s, age, fare]], columns=["Pclass", "Sex", "Age", "Fare"])
    result = "Survived" if model.predict(person)[0] == 1 else "Died"

    # save the request and the prediction in the database
    conn = sqlite3.connect("predictions.db")
    conn.execute(
        "INSERT INTO predictions (time, pclass, sex, age, fare, prediction) VALUES (?, ?, ?, ?, ?, ?)",
        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), pclass, sex, age, fare, result),
    )
    conn.commit()
    conn.close()

    return {"prediction": result}


@app.get("/history")
def history():
    # show all the requests that were saved in the database
    conn = sqlite3.connect("predictions.db")
    rows = conn.execute("SELECT * FROM predictions").fetchall()
    conn.close()
    return [
        {"id": r[0], "time": r[1], "pclass": r[2], "sex": r[3], "age": r[4], "fare": r[5], "prediction": r[6]}
        for r in rows
    ]
