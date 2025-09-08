from flask import Flask, request, jsonify
import datetime
import json

app = Flask(__name__)

messages = []


@app.route('/send_message', methods=['POST'])
def send_message():
    data = None
    raw_data = request.data.decode("utf-8", errors="ignore")

    # JSON dene
    try:
        data = json.loads(raw_data)
    except Exception:
        data = None

    # Form-data dene
    if not data and request.form:
        data = request.form.to_dict()

    if not data:
        return jsonify({
            "error": "Veri parse edilemedi",
            "raw": raw_data,
            "headers": dict(request.headers)
        }), 415

    # Alanları al
    user = data.get("user", "")
    text = data.get("text", "")
    image = data.get("image", "")

    if not user or not text:
        return jsonify({"error": "user ve text alanı zorunlu"}), 400

    message = {
        "user": user,
        "text": text,
        "image_length": len(image) if image else 0,
        "timestamp": datetime.datetime.utcnow().isoformat()
    }
    messages.append(message)

    return jsonify({"status": "ok", "message": message}), 200


@app.route('/get_messages', methods=['GET'])
def get_messages():
    return jsonify(messages), 200


@app.route('/debug_message', methods=['POST'])
def debug_message():
    return jsonify({
        "headers": dict(request.headers),
        "raw": request.data.decode("utf-8", errors="ignore"),
        "form": request.form.to_dict()
    }), 200


@app.route('/')
def home():
    return "Backend Çalışıyor!"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
