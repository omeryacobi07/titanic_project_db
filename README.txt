Titanic Survival Prediction + Database

Install:
pip install pandas scikit-learn matplotlib joblib fastapi uvicorn

Run:
python get_data.py      (download data -> titanic.csv)
python train.py         (train model, accuracy, chart, test new data -> model.pkl, chart.png)
python test_model.py    (load saved model.pkl and test it on new passengers)
uvicorn server:app --reload

Every call to /predict is saved in the SQLite database predictions.db
(table: predictions - time, pclass, sex, age, fare, prediction)

Endpoints:
http://127.0.0.1:8000/
http://127.0.0.1:8000/predict?pclass=1&sex=female&age=25&fare=100
http://127.0.0.1:8000/predict?pclass=3&sex=male&age=30&fare=8

See all saved requests:
http://127.0.0.1:8000/history

Documentation: project_document.docx
