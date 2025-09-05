# temporary main app for ElReX (https://github.com/karlhaensel/elrex)

# imports
from flask import Flask

# initialise app and temporary index
app = Flask(__name__)

@app.route("/")  # standard route http://127.0.0.1:5000/
def index():
    return "Hello! This will soon be ElReX!"

# MAIN
if __name__ == "__main__":
    app.run(debug=True)  # debug=True during development
