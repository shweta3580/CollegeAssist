from flask import Flask, request, jsonify
from flask_cors import CORS

from chatbot.chatbot import get_response


app = Flask(__name__)

CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "CollegeAssist API is running!"
    })


@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({
            "error": "Message is required"
        }), 400

    user_message = data["message"]

    response = get_response(user_message)

    return jsonify({
        "message": user_message,
        "response": response
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)