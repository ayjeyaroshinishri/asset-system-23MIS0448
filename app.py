from flask import Flask, request, jsonify

app = Flask(__name__)

assets = []

@app.route('/')
def home():
    return  "Asset Management System - Version V1"

@app.route('/add', methods=['POST'])
def add_asset():
    data = request.json
    assets.append(data)
    return {"message": "Asset Added"}

@app.route('/view')
def view():
    return jsonify(assets)

@app.route('/delete/<int:id>', methods=['DELETE'])
def delete(id):
    if id < len(assets):
        assets.pop(id)
        return {"message": "Deleted"}
    return {"message": "Not Found"}

app.run(host="0.0.0.0", port=5000)