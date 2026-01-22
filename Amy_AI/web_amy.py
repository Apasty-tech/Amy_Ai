from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello Boss Apasty!</h1><p>Amy is coming to the web soon.</p>"

if __name__ == "__main__":
    app.run(debug=True)