# To-Do List (Flask)

## Run in VS Code
1. File > Open Folder... and choose this `todo_flask` folder.
2. Open the terminal (Ctrl + `) and run:

   Windows:
       python -m venv venv
       venv\Scripts\activate
       pip install -r requirements.txt
       python app.py

   macOS / Linux:
       python3 -m venv venv
       source venv/bin/activate
       pip install -r requirements.txt
       python3 app.py

3. Open http://127.0.0.1:5000 in your browser.

Tasks are saved in todo_tasks.json (created automatically).

## Structure
- app.py            Python backend (Flask)
- templates/        HTML (index.html)
- static/           CSS (style.css)
- requirements.txt  Dependencies
