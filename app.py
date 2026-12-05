from flask import Flask, request
from bot import reply
from commands import handle_command

app = Flask(__name__)

@app.route("/")
def home():
    return "NIRA is running!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")

    command_reply = handle_command(message)

    if command_reply:
        return {"reply": command_reply}

    return {"reply": reply(message)}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
