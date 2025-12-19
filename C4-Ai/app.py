from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder=".")

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    msg = data.get("message", "").lower()

    if "who made you" in msg:
        reply = "I am made by C4_Here"
    elif "hello" in msg:
        reply = "Hello! I am C4 Ai."
    elif "image" in msg:
        reply = "Image generation will be added soon."
    else:
        reply = "C4 Ai is working. Ask me anything."

    return jsonify({"reply": reply})

@app.route("/image", methods=["POST"])
def image():
    return jsonify({"reply": "Image generator coming soon."})

@app.route("/video", methods=["GET"])
def video():
    return jsonify({"reply": "Video generator coming soon."})

@app.route("/c4-logo.png")
def logo():
    return send_from_directory(".", "c4-logo.png")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
