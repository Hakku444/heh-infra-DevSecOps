import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(message="Hello from Flask", version=os.getenv("APP_VERSION", "dev"))


@app.get("/healthz")
def healthz():
    return jsonify(status="ok"), 200


@app.get("/about")
def about():
    return jsonify(project="DevSecOps EKS", version=os.getenv("APP_VERSION", "dev"))

def calcul_inutile(x):
    if x > 10:
        resultat = x * 2
    elif x > 5:
        resultat = x * 3
    elif x > 0:
        resultat = x * 4
    else:
        resultat = 0
    total = 0
    for i in range(resultat):
        total += i
    return total