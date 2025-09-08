from flask import Flask, request, jsonify
import datetime
import json

app = Flask(__name__)

# Basit hafıza içi "database"
messages = []

@app.route('/send_message', methods=['POST'])
def send_message():
    data = None

    # 1. JSON formatını dene
    if request.is_json:
        data = request.get_json(silent=True)

    # 2. Form-data veya x-www-form-urlencoded formatını dene
    if not data and request.form:
        data = request.form.to_dict()

    # 3. Raw body içeriğini dene (App Inventor bazen header yanlış gönderiyor)
    if not data and request.data:
        try:
            data = json.loads(request.data.decode("utf-8"))
        except Exception:
            pass

    if not data:
        return jsonify({"error": "Veri alınamadı"}), 400

    # Alanları kontrol et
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
