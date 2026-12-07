from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to my first Python Web App!</h1><p>This is running on Flask.</p>"

@app.route("/about")
def about():
    return "<h2>About Page</h2><p>This is created using Python Flask backend.</p>"

if __name__ == "__main__":
    app.run(debug=True)
