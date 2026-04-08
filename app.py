from flask import Flask, request, jsonify

app = Flask(__name__)

assets = []

@app.route('/')
def home():
    return "Asset System - Version V2"

@app.route('/add', methods=['POST'])
def add_asset():
    data = request.json
    assets.append(data)
    return {"message": "Asset Added"}

@app.route('/view')
def view_assets():
    return jsonify(assets)

@app.route('/delete/<int:id>', methods=['DELETE'])
def delete(id):
    if id < len(assets):
        assets.pop(id)
        return {"message": "Deleted Successfully"}
    return {"message": "Asset Not Found"}

app.run(debug=True)