@echo off
echo ========================================
echo YHH IT Solutions RAG Chatbot
echo ========================================
echo.
echo Activating virtual environment...
call myenv\Scripts\activate.bat

if errorlevel 1 (
    echo.
    echo ERROR: Virtual environment not found!
    echo Please run: python -m venv myenv
    echo Then run: myenv\Scripts\activate
    echo Then run: pip install -r requirements.txt
    pause
    exit /b 1
)

echo.
echo Starting chatbot...
echo.
python simple_chat.py

if errorlevel 1 (
    echo.
    echo ERROR: Chatbot failed to start!
    echo Make sure you installed dependencies: pip install -r requirements.txt
    pause
    exit /b 1
)

pause
