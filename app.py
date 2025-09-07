from flask import Flask, request, jsonify
import datetime

app = Flask(__name__)

# Basit memory database (liste)
messages = []

@app.route('/send_message', methods=['POST'])
def send_message():
    data = request.json
    if not data or "user" not in data or "text" not in data:
        return jsonify({"error": "Missing fields"}), 400

    message = {
        "user": data["user"],
        "text": data["text"],
        "timestamp": datetime.datetime.utcnow().isoformat()
    }
    messages.append(message)
    return jsonify({"status": "ok", "message": message}), 200


@app.route('/get_messages', methods=['GET'])
def get_messages():
    return jsonify(messages), 200


@app.route('/')
def home():
    return "Backend Çalışıyor!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
