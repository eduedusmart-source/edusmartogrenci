from flask import Flask, request, jsonify
import datetime
import base64
import os

app = Flask(__name__)

# Basit memory database (liste)
messages = []

# Resimleri kaydetmek için klasör
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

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

    # Eğer image alanı varsa kaydet
    if "image" in data and data["image"]:
        try:
            # base64 decode et
            image_data = base64.b64decode(data["image"])
            filename = f"{datetime.datetime.utcnow().timestamp()}.jpg"
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            
            # dosyaya yaz
            with open(filepath, "wb") as f:
                f.write(image_data)

            message["image_path"] = filepath
        except Exception as e:
            return jsonify({"error": f"Image decode error: {str(e)}"}), 400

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




