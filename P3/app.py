from flask import Flask, render_template, request, jsonify
import requests
import json

app = Flask(__name__)

# 🔹 Replace with your valid MakerSuite Gemini key
API_KEY = "AIzaSyCV1zYiPAIoJ0XbYbIZEMLeZLPCS_niquI"
MODEL = "gemini-2.0-flash-lite"  # cheapest and perfect for testing

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_response', methods=['POST'])
def get_response():
    user_message = request.json.get("message", "").strip()
    if not user_message:
        return jsonify({"reply": "Say something 😄"})

    try:
        # 🔸 Set token & safety limits
        url = f"https://generativelanguage.googleapis.com/v1/models/{MODEL}:generateContent?key={API_KEY}"
        headers = {"Content-Type": "application/json"}
        data = {
            "contents": [{"parts": [{"text": user_message}]}],
            "generationConfig": {
                "temperature": 0.7,       # controls creativity
                "maxOutputTokens": 150,   # ⚡ limits cost per reply
                "topK": 40,
                "topP": 0.8
            }
        }

        response = requests.post(url, headers=headers, data=json.dumps(data))
        result = response.json()

        bot_reply = (
            result.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "Hmm... no reply 😅")
        )

    except Exception as e:
        bot_reply = f"Error: {str(e)}"

    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
