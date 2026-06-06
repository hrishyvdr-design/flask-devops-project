from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>DevOps CI/CD Pipeline Success! 🚀</h1><p>Managed by GitHub Actions & Docker.</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
