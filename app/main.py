# temporary main app for ElReX (https://github.com/karlhaensel/elrex)

# IMPORTS
import webbrowser

from flask import Flask


# PREPARATIONS
# initialise app and temporary index
app = Flask(__name__)


@app.route("/")  # standard route http://127.0.0.1:5000/
def index():
    return "Hello! This will soon be ElReX!"


# MAIN
if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:5000/")
    app.run(debug=True)  # debug=True only during development
