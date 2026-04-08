from flask import Flask, request, jsonify

app = Flask(__name__)

assets = []

@app.route('/')
def home():
    return "Asset System - Version V3"

@app.route('/add', methods=['POST'])
def add_asset():
    data = request.json
    # Validation: name and type required
    if not data.get("name") or not data.get("type"):
        return {"message": "Error: Asset name and type required"}, 400
    assets.append(data)
    return {"message": "Asset Added Successfully"}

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