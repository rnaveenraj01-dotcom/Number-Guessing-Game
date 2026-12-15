NUMBER GUESSING GAME - HOW TO RUN THE PROJECT

Follow these steps to run the project on your computer.

REQUIREMENTS
1. Install Python 3.
2. Install Visual Studio Code.
3. Open the project folder (guessthenumber) in Visual Studio Code.

STEP 1: OPEN THE TERMINAL
In Visual Studio Code, select Terminal > New Terminal.

STEP 2: CREATE A VIRTUAL ENVIRONMENT
Run this command:

python -m venv venv

STEP 3: ACTIVATE THE VIRTUAL ENVIRONMENT

For Windows PowerShell or Command Prompt, run:

venv\Scripts\activate

When activation is successful, (venv) will appear at the beginning of the terminal prompt.

STEP 4: INSTALL FLASK
Run this command:

python -m pip install Flask

STEP 5: START THE PROJECT
Make sure the terminal is in the main project folder (the folder containing app.py).
Run:

python app.py

STEP 6: OPEN THE GAME
When the server starts, open a web browser and visit:

http://127.0.0.1:5000

The Number Guessing Game will open in your browser.

TO STOP THE PROJECT
Go back to the VS Code terminal and press:

Ctrl + C

NEXT TIME YOU RUN THE PROJECT
Open the project folder in VS Code, open a new terminal, activate the virtual environment, and run the application:

venv\Scripts\activate
python app.py

If Flask has not been installed in that virtual environment, install it using:

python -m pip install Flask
