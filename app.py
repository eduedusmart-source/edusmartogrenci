from flask import Flask, request, jsonify
import datetime
import json

app = Flask(__name__)

messages = []

@app.route('/send_message', methods=['POST'])
def send_message():
    data = None

    # 1. Önce body'yi string olarak oku (header'a bakma!)
    raw_data = request.data.decode("utf-8", errors="ignore")

    # 2. JSON dene
    try:
        data = json.loads(raw_data)
    except Exception:
        data = None

    # 3. JSON olmadıysa form-data dene
    if not data and request.form:
        data = request.form.to_dict()

    # 4. Hâlâ yoksa hata ver
    if not data:
        return jsonify({
            "error": "Veri parse edilemedi",
            "raw": raw_data,                # debug için
            "headers": dict(request.headers) # debug için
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


@app.route('/')
def home():
    return "Backend Çalışıyor!"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
