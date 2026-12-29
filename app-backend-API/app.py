from flask import Flask, request, jsonify
from flask_cors import CORS
app = Flask(__name__)
CORS(app)
users = {}

@app.route('/')
def home():
    return "Backend Running!"

@app.route('/register', methods=['POST'])
def register():
    d = request.json
    users[d['email']] = d['password']
    return jsonify({"msg": "Registered!"})
    
@app.route('/login', methods=['POST'])
def login():
    d = request.json
    if users.get(d['email']) == d['password']:
        return jsonify({"success": True})
    return jsonify({"success": False, "msg": "Wrong Email or Password!"})
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)