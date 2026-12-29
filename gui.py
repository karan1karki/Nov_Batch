'''
web development
flask -> lightweight
django -> heavyweight
'''
from flask import Flask, render_template

app = Flask(__name__)

dataset = [
    {"college_name": "ABC College", "students":450},
    {"college_name": "XYZ College", "students":1050},
    {"college_name": "FGH College", "students":250},
    {"college_name": "PQR College", "students":550},
]
@app.route("/")
def home():
    return render_template(
        'index.html',
        datas = dataset
    )
@app.route("/about")
def about():
    return render_template(
        'about.html'
    )
if __name__ == "__main__":
    app.run(debug=True)