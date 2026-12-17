@echo off
cd /d "%~dp0"
set PY=python
if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" set PY="%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
echo === Installing packages ===
%PY% -m pip install --user pandas scikit-learn matplotlib joblib fastapi uvicorn
echo === Step 1: download data ===
%PY% get_data.py
echo === Step 2-4: train, accuracy, chart, new data ===
%PY% train.py
echo === Step 5: API server ===
start "" powershell -WindowStyle Hidden -Command "Start-Sleep 8; Start-Process 'http://127.0.0.1:8000/predict?pclass=1&sex=female&age=25&fare=100'; Start-Sleep 2; Start-Process 'http://127.0.0.1:8000/predict?pclass=3&sex=male&age=30&fare=8'; Start-Sleep 2; Start-Process 'http://127.0.0.1:8000/history'"
%PY% -m uvicorn server:app
pause
