from flask import Flask, jsonify
import random

app = Flask(__name__)

@app.route('/')
def home():
    return "Servidor funcionando"

@app.route('/datos')
def datos():
    data = {
        "temperatura": round(random.uniform(-50, 30), 2),
        "presion": round(random.uniform(100, 1000), 2)
    }
    return jsonify(data)

app.run(debug=True)