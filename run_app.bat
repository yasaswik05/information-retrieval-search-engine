@echo off
cd /d "%~dp0"

echo Starting Information Retrieval Search Engine...

if not exist ".venv\Scripts\python.exe" (
    echo Creating Python virtual environment...
    python -m venv .venv
    if errorlevel 1 goto error
)

echo Installing required libraries...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto error

echo Downloading NLTK resources...
".venv\Scripts\python.exe" -m nltk.downloader stopwords wordnet omw-1.4
if errorlevel 1 goto error

echo Starting Streamlit...
".venv\Scripts\python.exe" -m streamlit run app.py
goto end

:error
echo.
echo Setup failed. Please check the error above.
pause

:end