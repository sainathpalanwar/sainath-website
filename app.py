
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head><title>Sainath's Website</title></head>
    <body style="background:#111827;color:white;
                 text-align:center;padding:100px;
                 font-family:Arial">
        <h1>Hello World!</h1>
        <h2 style="color:#60a5fa">
            Sainath Palanwar
        </h2>
        <p>My first Python website is LIVE!</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run()
