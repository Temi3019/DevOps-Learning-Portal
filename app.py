import os
from flask import Flask

app = Flask(__name__)

WELCOME_MESSAGE = os.getenv(
    "WELCOME_MESSAGE",
    "Welcome to DevOps Learning Portal!"
)


@app.route("/")
def home():
    return f"""
    <h1>{WELCOME_MESSAGE}</h1>
    <p>We are learning Continuous Integration and Deployment.</p>
    <p>Our application is running successfully.</p>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)