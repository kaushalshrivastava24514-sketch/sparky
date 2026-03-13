from flask import Flask,request,jsonify
from flask_cors import CORS
import requests
import json
import os

app=Flask(__name__)
CORS(app)

STATS_FILE="stats.json"

if not os.path.exists(STATS_FILE):
    with open(STATS_FILE,"w") as f:
        json.dump({"visits":0,"messages":0},f)

def read_stats():
    with open(STATS_FILE) as f:
        return json.load(f)

def write_stats(data):
    with open(STATS_FILE,"w") as f:
        json.dump(data,f)

@app.route("/chat",methods=["POST"])
def chat():

    data=request.json
    message=data["message"]

    stats=read_stats()
    stats["messages"]+=1
    write_stats(stats)

    response=requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model":"mistral",
            "prompt":f"You are Sparky AI built by Kaushal Shrivastava.\nUser:{message}\nAssistant:",
            "stream":False
        }
    )

    reply=response.json()["response"]

    return jsonify({"reply":reply})

@app.route("/stats")
def stats():
    return jsonify(read_stats())

if __name__=="__main__":
    app.run(port=5000)
