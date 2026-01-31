from flask import Flask, render_template,jsonify

app = Flask(__name__)

students = [
    {"name": "Alice","age":20},
    {"name": "Bob", "age":22},
    {"name": "Charlie","age": 21}
]

@app.route("/")
def home():
    return render_template("home.html", students=students)

@app.route("/api/student")
def get_students():
    return jsonify(students)

if __name__ == "__main__":
    app.run(debug=True)