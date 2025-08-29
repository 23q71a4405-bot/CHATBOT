
from flask import Flask, render_template, request, jsonify
import requests
import time

app = Flask(__name__)

OPENROUTER_API_KEY = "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"
API_URL = "https://openrouter.ai/api/v1/chat/completions"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_msg = request.json.get("message", "")

    # Prepare API request payload
    payload = {
        "model": "openai/gpt-3.5-turbo",  # You can change model here
        "messages": [
            {"role": "system", "content": "You are a helpful and friendly AI assistant with a professional tone."},
            {"role": "user", "content": user_msg}
        ]
    }

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        # Add a small delay to make it feel more natural
        time.sleep(0.5)
        response = requests.post(API_URL, json=payload, headers=headers)
        response_json = response.json()

        # Extract response text
        bot_reply = response_json["choices"][0]["message"]["content"]
    except Exception as e:
        bot_reply = "Sorry, I encountered an issue while processing your request. Please try again."

    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)