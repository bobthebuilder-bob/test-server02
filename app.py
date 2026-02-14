from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
        <head><title>Min iPad-Server</title></head>
        <body>
            <h1>Framgång!</h1>
            <p>Den här sidan genereras av <strong>Python</strong> direkt på GitHub.</p>
        </body>
    </html>
    """

if __name__ == '__main__':
    # Vi kör på port 5000, vilket är standard för Flask
    app.run(host='0.0.0.0', port=5000)
