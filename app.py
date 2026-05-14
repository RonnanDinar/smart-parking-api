from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# Data in-memory (sebagai pengganti database)
slots = [
    {"id": 1, "location": "Simpang Lima", "type": "Car", "status": "Available"},
    {"id": 2, "location": "Tugu Muda", "type": "Motorcycle", "status": "Occupied"}
]

@app.route('/', methods=['GET'])
def index():
    return jsonify({"message": "Welcome to Semarang Smart Parking API"}), 200

# Task 2c: Read Slot
@app.route('/slots/<int:slot_id>', methods=['GET'])
def get_slot(slot_id):
    slot = next((s for s in slots if s["id"] == slot_id), None)
    if slot:
        return jsonify(slot), 200
    abort(404, description="Parking slot not found")

# Task 2d: List Slots
@app.route('/slots', methods=['GET'])
def list_slots():
    return jsonify(slots), 200

# Task 2g: Create Slot
@app.route('/slots', methods=['POST'])
def create_slot():
    if not request.json or 'location' not in request.json:
        abort(400, description="Invalid data")
    new_slot = {
        "id": slots[-1]["id"] + 1 if slots else 1,
        "location": request.json['location'],
        "type": request.json.get('type', 'Car'),
        "status": request.json.get('status', 'Available')
    }
    slots.append(new_slot)
    return jsonify(new_slot), 201

# Task 2j: Update Slot
@app.route('/slots/<int:slot_id>', methods=['PUT'])
def update_slot(slot_id):
    slot = next((s for s in slots if s["id"] == slot_id), None)
    if not slot:
        abort(404, description="Parking slot not found")
    if not request.json:
        abort(400, description="Invalid data")
    
    slot['location'] = request.json.get('location', slot['location'])
    slot['type'] = request.json.get('type', slot['type'])
    slot['status'] = request.json.get('status', slot['status'])
    return jsonify(slot), 200

# Task 2k: Delete Slot
@app.route('/slots/<int:slot_id>', methods=['DELETE'])
def delete_slot(slot_id):
    global slots
    slots = [s for s in slots if s["id"] != slot_id]
    return '', 204

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)