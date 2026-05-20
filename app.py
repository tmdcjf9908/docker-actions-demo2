from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Docker Actions Demo2 Deploy Success!</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
