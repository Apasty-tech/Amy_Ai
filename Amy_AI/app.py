from flask import Flask, render_template, request, jsonify
from openai import OpenAI
import datetime

app = Flask(__name__)

# --- OLLAMA SETUP ---
client = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_data = request.json.get("message")
    now = datetime.datetime.now()
    timestamp = now.strftime("%H:%M:%S")

    try:
        # We give Amy her identity and the time in the system prompt
        response = client.chat.completions.create(
            model="llama3.2",
            messages=[
                {"role": "system", "content": f"Your name is Amy. You are a loyal AI assistant for Boss Apasty. The current time is {timestamp}. Use 2025 data."},
                {"role": "user", "content": user_data}
            ],
            temperature=0.3
        )
        answer = response.choices[0].message.content
        return jsonify({"reply": answer})
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"reply": "Error: I can't connect to my brain. Is Ollama running?"})

if __name__ == "__main__":
    app.run(port=5000, debug=True)