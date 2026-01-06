@echo off
echo Setting up environment...
if exist .env (
    for /f "tokens=*" %%a in (.env) do set %%a
) else (
    echo Warning: .env file not found. Please create it with your GEMINI_API_KEY
    echo Copy .env.example to .env and add your API key
    pause
    exit /b 1
)

echo Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Failed to install dependencies
    pause
    exit /b 1
)

echo Starting Streamlit app...
streamlit run app.py
pause
